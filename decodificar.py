import numpy as np
from bitstring import BitArray
import sys
from skimage import io

def recuperar_bits_codificados(imagem, plano_bits):
    """Recupera os bits codificados na imagem"""
    # recupera todos os bits naquela posicao
    local_mudanca = 0
    for bit in plano_bits:
        local_mudanca = local_mudanca | (1 << bit)
        
    imagem_mudanca = imagem.reshape(-1) & local_mudanca
    
    bits_codificados = np.zeros(np.size(imagem), dtype='uint8')
    
    # para cada plano, coloca os bits nas posicoes correspondentes do vetor
    for i, bit in enumerate(plano_bits):
        bits_codificados = bits_codificados | (imagem_mudanca & (1 << bit))
        
    bits = np.zeros(np.size(imagem) * len(plano_bits), dtype='uint8')
    
    # desloca os bits para que sejam todos 1 e 0
    for i, bit in enumerate(plano_bits):
        bits[i::len(plano_bits)] = (bits_codificados & (1 << bit)) >> bit
        
    return bits


def recuperar_mensagem(imagem, plano_bits):
    """Recupera a mensagem codificada usando esteganografia"""
    if type(plano_bits) == int:
        plano_bits = [plano_bits]
        
    bits = recuperar_bits_codificados(imagem, plano_bits)

    bit_array = BitArray(bits)
    # Usaremos o marcador de fim de string '\0\0' para saber o fim da mensagem
    # O uso de for aqui é por que o retornado pelo .split é um objeto generator, mas
    # note que esse for só é executado na primeira iteração
    for bits_codificados in bit_array.split('0x0000'):
        bits_texto = bits_codificados
        break
    try:
        texto = bits_texto.tobytes().decode('utf-8')
    except UnicodeDecodeError:
        raise Exception('A mensagem está corrompida ou não foi salva nesse plano de bits')
    return texto


def main():
    # Verifica se os argumentos foram fornecidos corretamente
    if len(sys.argv) != 4:
        print("Uso: python decodificar.py imagem_saida.png plano_bits texto_saida.txt")
        return

    # Extrai os argumentos da linha de comando
    imagem_saida = sys.argv[1]
    plano_bits = [int(bit_plane) for bit_plane in sys.argv[2].split(',')]
    texto_saida = sys.argv[3]

    # Verifica se os planos de bits fornecidos são válidos
    for bit_plane in plano_bits:
        if bit_plane < 0 or bit_plane > 2:
            print("Erro: O plano de bits deve estar entre 0 e 2.")
            return
    
    imagem = io.imread(imagem_saida)

    # Extrai a mensagem da imagem
    print("Decodificando mensagem...")
    mensagem_extraida = recuperar_mensagem(imagem, plano_bits)

    # Salva a mensagem em um arquivo de texto
    with open(texto_saida, 'w') as file:
        file.write(mensagem_extraida)

    print(f"A mensagem da imagem {imagem_saida} foi decodificada com sucesso e salva em {texto_saida}")

if __name__ == "__main__":
    main()