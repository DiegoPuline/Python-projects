import socket
import random
import threading

fortunes = [
    "A sorte favorece os audazes.",
    "A persistência é o caminho do êxito.",
    "A vida é uma jornada, não um destino."
]

def handle_client(conn, addr):
    print(f"Conexão estabelecida com {addr}")
    while True:
        data = conn.recv(1024).decode().strip()
        if not data:
            break
        
        if data == "GET-FORTUNE":
            response = random.choice(fortunes)
        elif data.startswith("ADD-FORTUNE"):
            new_fortune = data[len("ADD-FORTUNE "):]
            fortunes.append(new_fortune)
            response = "Frase adicionada com sucesso."
        elif data.startswith("UPD-FORTUNE"):
            parts = data.split(" ", 2)
            if len(parts) == 3:
                pos = int(parts[1]) - 1
                new_fortune = parts[2]
                if 0 <= pos < len(fortunes):
                    fortunes[pos] = new_fortune
                    response = "Frase atualizada com sucesso."
                else:
                    response = "Posição inválida."
            else:
                response = "Formato inválido. Use: UPD-FORTUNE <pos> <nova frase>."
        elif data == "LST-FORTUNE":
            response = "\n".join([f"{i+1}. {f}" for i, f in enumerate(fortunes)])
        else:
            response = "Comando inválido."

        conn.send(response.encode())
    conn.close()
    print(f"Conexão encerrada com {addr}")

def start_server():
    host = "127.0.0.1"
    port = 12345

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(5)
    print(f"Servidor de Fortunes rodando em {host}:{port}")

    while True:
        conn, addr = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    start_server()