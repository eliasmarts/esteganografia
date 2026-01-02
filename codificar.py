import numpy as np
from bitstring import BitArray
from math import ceil
import sys
from skimage import io

def obter_mascara_texto(bits_array, imagem, plano_bits):
    """Obtem a mascara da mudança, isto é, os valores de bits no texto na posicao da imagem"""
    # garante que plano de bits seja uma lista
    if type(plano_bits) == int:
        plano_bits = [plano_bits]
    
    tamanho_plano = len(plano_bits)
    tamanho_bits = len(bits_array)
        
    mask = np.zeros(shape=(np.size(imagem)), dtype='uint8')

    # caso a quantidade de bits nao seja um multiplo do tamanho do plano, adiciona zeros
    # note que isso não afeta a codificação, pois os zeros irão depois do caractere 
    # de finalização '00000000' e apenas facilitam o funcionamento
    if (tamanho_bits % tamanho_plano > 0):
        zeros_needed = tamanho_plano - (tamanho_bits % tamanho_plano)
        bits_array = np.concatenate((bits_array, np.zeros(zeros_needed, dtype=int)))
        tamanho_bits = len(bits_array)
        
    # vamos codificar a mensagem nos planos de bits
    mensagem_codificada = np.zeros(int(tamanho_bits / tamanho_plano), dtype='uint8')
    
    # para cada plano de bits, coloca os bits na mensagem
    for i, bit in enumerate(plano_bits):
        mensagem_codificada = mensagem_codificada | (bits_array[i::tamanho_plano] << bit)
        
    # coloca na mascara a mensagem
    mask[:int(tamanho_bits / tamanho_plano)] = mensagem_codificada
    mask = mask.reshape(imagem.shape)
    return mask


def obter_mascara_mudanca(bits_array, imagem, plano_bits):
    """Obtem a mascara da mudança, isto é, contendo 1 nas posicoes que irão mudar"""
    # garante que plano de bits seja uma lista
    if type(plano_bits) == int:
        plano_bits = [plano_bits]
    
    tamanho_plano = len(plano_bits)
    tamanho_bits = len(bits_array)
    
    
    local_mudanca = 0
    # coloca 1 nos bits que serão locais de mudança
    for bit in plano_bits:
        local_mudanca = local_mudanca | (1 << bit)
        
    mudanca = np.zeros(shape=(np.size(imagem)), dtype='uint8')

    # a mudança será realizada no alcance dos bits do texto
    mudanca[:ceil(tamanho_bits / tamanho_plano)] = local_mudanca

    # coloca no formato da imagem
    mudanca = mudanca.reshape(imagem.shape)
    return mudanca


def obter_vetor_de_bits(texto):
    """Obtem um np array com a codificação em bits de um texto"""
    bits = BitArray(bytes=texto.encode())
    bits.append('0x0000')

    bits_array = np.array(bits, dtype='uint8')
    return bits_array


def inserir_mensagem(imagem, texto, plano_bits):
    """Insere a mensagem na imagem usando esteganografia nos planos de bits indicados"""
    if type(plano_bits) == int:
        plano_bits = [plano_bits]
        
    bits_array = obter_vetor_de_bits(texto)
    
    # validacao de tamanho
    total_bits = np.size(imagem) * len(plano_bits)
    if len(bits_array) > total_bits:
        raise Exception(f"""A mensagem ultrapassa o tamanho disponível para codificação. 
                        Tamanho max: {total_bits // 8} bytes. 
                        Tamanho da mensagem: {len(bits_array) // 8} bytes""")

    mascara_texto = obter_mascara_texto(bits_array, imagem, plano_bits)
    mascara_mudanca = obter_mascara_mudanca(bits_array, imagem, plano_bits)
    nova_imagem = (imagem & (~mascara_mudanca)) | (mascara_mudanca & mascara_texto)
    return nova_imagem

def main():
    # Verifica se os argumentos foram fornecidos corretamente
    if len(sys.argv) != 5:
        print("Uso: python codificar.py imagem-entrada.png texto-entrada.txt plano-bits imagem-saida.png")
        return

    # Extrai os argumentos da linha de comando
    imagem_entrada = sys.argv[1]
    texto_entrada = sys.argv[2]
    plano_bits = [int(bit_plane) for bit_plane in sys.argv[3].split(',')]
    imagem_saida = sys.argv[4]

    # Verifica se o plano de bits fornecido é válido
    for bit_plane in plano_bits:
        if bit_plane < 0 or bit_plane > 2:
            print("Erro: O plano de bits deve estar entre 0 e 2.")
            return
        
    # le a imagem
    imagem = io.imread(imagem_entrada)
    
    # Abre o arquivo de texto e lê a mensagem
    with open(texto_entrada, 'r', encoding='utf-8') as file:
        mensagem = file.read()
    
    print('Codificando mensagem...')
    imagem_codificada = inserir_mensagem(imagem, mensagem, plano_bits)
    
    # salvamos a imagem na saida
    io.imsave(imagem_saida, imagem_codificada)
    print(f"A mensagem de {texto_entrada} foi codificada com sucesso em {imagem_saida}")
    

if __name__ == "__main__":
    main()