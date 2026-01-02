import unittest
from codificar import inserir_mensagem
from decodificar import recuperar_mensagem
from skimage import io

class TestInserirRecuperarMensagem(unittest.TestCase):

    def test_inserir_recuperar_mensagem(self):
        # Lista de arquivos de teste
        arquivos_teste = [
            {"imagem": "imagens/baboon.png", "texto": "textos/texto.txt", "plano_bits": 0},
            {"imagem": "imagens/baboon.png", "texto": "textos/texto.txt", "plano_bits": 1},
            {"imagem": "imagens/baboon.png", "texto": "textos/texto.txt", "plano_bits": 2},
            {"imagem": "imagens/iris1.jpg", "texto": "textos/quincas_borba.txt", "plano_bits": [2, 1, 0]},
            {"imagem": "imagens/iris1.jpg", "texto": "textos/quincas_borba.txt", "plano_bits": [0, 2, 1]},
            {"imagem": "imagens/imagem_4k.jpg", "texto": "textos/quincas_borba.txt", "plano_bits": [1, 0]}
            # Adicione mais arquivos de teste conforme necessário
        ]

        for arquivo in arquivos_teste:
            imagem_entrada = io.imread(arquivo["imagem"])
            
            with open(arquivo["texto"], 'r') as file:
                texto_entrada = file.read()
                
            plano_bits = arquivo["plano_bits"]

            # Inserir mensagem na imagem
            imagem_modificada = inserir_mensagem(imagem_entrada, texto_entrada, plano_bits)

            # Recuperar mensagem da imagem modificada
            mensagem_recuperada = recuperar_mensagem(imagem_modificada, plano_bits)

            # Verificar se a mensagem recuperada é igual à mensagem original
            with open(arquivo["texto"], "r") as file:
                mensagem_original = file.read()
            self.assertEqual(mensagem_recuperada, mensagem_original)
            print(f"Passou no teste com {arquivo}")

if __name__ == '__main__':
    unittest.main()
