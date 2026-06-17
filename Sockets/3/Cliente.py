import socket

def main():
    host = '127.0.0.1'
    port = 12345

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente_socket:
        cliente_socket.connect((host, port))
        print("Conectado ao servidor de forca.")

        while True:
            data = cliente_socket.recv(1024).decode('utf-8')
            if not data:
                break
            print(data, end="")
            if "Digite uma letra:" in data:
                letra = input()
                cliente_socket.sendall(letra.encode('utf-8'))

if __name__ == "__main__":
    main()