import matplotlib.pyplot as plt
import numpy as np

def plotar_imagem_orig_e_codificada(imagem_orig, imagem_cod):
    fig, (ax1, ax2) = plt.subplots(1, 2)

    ax1.imshow(imagem_orig)
    ax1.set_title('Imagem original')
    ax2.imshow(imagem_cod)
    ax2.set_title('Imagem codificada')
    ax1.axis('off')
    ax2.axis('off')
    
    fig.tight_layout()
    
    return fig, (ax1, ax2)

def obter_plano_de_bits(imagem, plano, canal):
    """Obtem um plano de bits da imagem"""
    # operacao bitwise para obter o valor daquele bit
    mascara = 1 << plano
    imagem_plano = imagem & mascara
    imagem_plano = imagem_plano << (7 - plano)
    
    # retiramos a dimensão de cor com squezze para a imagem ser monocromática
    return np.squeeze(imagem_plano[:, :, canal])


def plotar_planos_bits(imagem, plano):
    fig, axs = plt.subplots(3, 1, figsize=(10, 6))
    for i in range(3):
        imagem_plano = obter_plano_de_bits(imagem, plano, i)
        axs[i].imshow(imagem_plano, cmap='gray')
        axs[i].axis('off')
        
    axs[0].set_title('Canal R (vermelho)')
    axs[1].set_title('Canal G (verde)')
    axs[2].set_title('Canal B (azul)')
    
    fig.tight_layout()
    
    return fig, axs