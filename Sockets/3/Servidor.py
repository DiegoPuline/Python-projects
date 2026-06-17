import socket
import random

def escolher_palavra():
    palavras = ["sockets", "diego", "isis", "pafuncio", "marcos", "threads", "schutz", "medianeira", "distribuidos", "trabalho", "bruno", "vozinha"]
    return random.choice(palavras)

def inicializar_palavra_oculta(palavra):
    return "_" * len(palavra)

def atualizar_palavra_oculta(palavra, palavra_oculta, letra):
    nova_palavra_oculta = ""
    for i in range(len(palavra)):
        if palavra[i] == letra:
            nova_palavra_oculta += letra
        else:
            nova_palavra_oculta += palavra_oculta[i]
    return nova_palavra_oculta

def desenhar_forca(tentativas_restantes):
    partes = [
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        --------
        """,
        """
           -----
           |   |
               |
               |
               |
               |
        --------
        """
    ]
    return partes[tentativas_restantes]

def main():
    host = '127.0.0.1'
    port = 12345

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor_socket:
        servidor_socket.bind((host, port))
        servidor_socket.listen(1)
        print(f"Servidor de forca escutando em {host}:{port}")

        while True:
            conn, addr = servidor_socket.accept()
            with conn:
                print(f"Conexão estabelecida com {addr}")
                palavra = escolher_palavra()
                palavra_oculta = inicializar_palavra_oculta(palavra)
                tentativas_restantes = 6
                letras_tentadas = set()

                conn.sendall(f"Bem-vindo ao jogo da forca! A palavra tem {len(palavra)} letras.\n".encode('utf-8'))

                while tentativas_restantes > 0:
                    conn.sendall(f"Palavra: {palavra_oculta}\n".encode('utf-8'))
                    conn.sendall(f"Tentativas restantes: {tentativas_restantes}\n".encode('utf-8'))
                    conn.sendall(f"Letras tentadas: {', '.join(letras_tentadas)}\n".encode('utf-8'))
                    conn.sendall(desenhar_forca(tentativas_restantes).encode('utf-8'))
                    conn.sendall("Digite uma letra: ".encode('utf-8'))

                    letra = conn.recv(1024).decode('utf-8').strip().lower()

                    if len(letra) != 1 or not letra.isalpha():
                        conn.sendall("Entrada inválida. Digite apenas uma letra.\n".encode('utf-8'))
                        continue

                    if letra in letras_tentadas:
                        conn.sendall("Você já tentou essa letra.\n".encode('utf-8'))
                        continue

                    letras_tentadas.add(letra)

                    if letra in palavra:
                        palavra_oculta = atualizar_palavra_oculta(palavra, palavra_oculta, letra)
                        if palavra_oculta == palavra:
                            conn.sendall(f"Parabéns! Você acertou a palavra: {palavra}\n".encode('utf-8'))
                            break
                    else:
                        tentativas_restantes -= 1
                        if tentativas_restantes == 0:
                            conn.sendall(f"Você perdeu! A palavra era: {palavra}\n".encode('utf-8'))
                            conn.sendall(desenhar_forca(tentativas_restantes).encode('utf-8'))
                            break

                conn.sendall("Fim do jogo.\n".encode('utf-8'))

if __name__ == "__main__":
    main()