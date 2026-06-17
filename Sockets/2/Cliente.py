import socket

def main():
    host = '127.0.0.1'
    port = 12345

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente_socket:
        cliente_socket.connect((host, port))
        print("Conectado ao servidor.")

        while True:
            entrada = input("Digite um número ou uma operação (+, -, *, /): ")
            cliente_socket.sendall(entrada.encode('utf-8'))
            if entrada.strip() in ['+', '-', '*', '/']:
                break

        resultado = cliente_socket.recv(1024).decode('utf-8')
        print(f"Resultado: {resultado}")

if __name__ == "__main__":
    main()