import socket
import threading

accounts = {
    '12345': 1000.00,
    '67890': 500.00
}

accounts_lock = threading.Lock()

def handle_client(client_socket):
    while True:
        try:
            request = client_socket.recv(1024).decode('utf-8')
            if not request:
                print("Conexão encerrada pelo cliente.")
                break

            parts = request.split()
            if len(parts) < 2:
                response = "Erro: Comando inválido. Formato esperado: <COMANDO> <CONTA> [VALOR]"
                client_socket.send(response.encode('utf-8'))
                continue

            command = parts[0].upper()
            account = parts[1]

            if command == 'SALDO':
                with accounts_lock:
                    if account in accounts:
                        balance = accounts[account]
                        response = f"Saldo da conta {account}: R${balance:.2f}"
                    else:
                        response = "Erro: Conta não encontrada."
            elif command == 'DEPOSITO':
                if len(parts) < 3:
                    response = "Erro: Comando DEPOSITO requer um valor. Formato: DEPOSITO <CONTA> <VALOR>"
                else:
                    try:
                        amount = float(parts[2])
                        if amount <= 0:
                            response = "Erro: Valor de depósito deve ser positivo."
                        else:
                            with accounts_lock:
                                if account in accounts:
                                    accounts[account] += amount
                                    response = f"Depósito de R${amount:.2f} realizado. Novo saldo: R${accounts[account]:.2f}"
                                else:
                                    response = "Erro: Conta não encontrada."
                    except ValueError:
                        response = "Erro: Valor de depósito inválido."
            elif command == 'SAQUE':
                if len(parts) < 3:
                    response = "Erro: Comando SAQUE requer um valor. Formato: SAQUE <CONTA> <VALOR>"
                else:
                    try:
                        amount = float(parts[2])
                        if amount <= 0:
                            response = "Erro: Valor de saque deve ser positivo."
                        else:
                            with accounts_lock:
                                if account in accounts:
                                    if accounts[account] >= amount:
                                        accounts[account] -= amount
                                        response = f"Saque de R${amount:.2f} realizado. Novo saldo: R${accounts[account]:.2f}"
                                    else:
                                        response = "Erro: Saldo insuficiente."
                                else:
                                    response = "Erro: Conta não encontrada."
                    except ValueError:
                        response = "Erro: Valor de saque inválido."
            elif command == 'SAIR':
                response = "Conexão encerrada."
                client_socket.send(response.encode('utf-8'))
                break
            else:
                response = "Erro: Comando inválido."

            client_socket.send(response.encode('utf-8'))
        except Exception as e:
            print(f"Erro ao processar a requisição: {e}")
            response = "Erro interno no servidor."
            client_socket.send(response.encode('utf-8'))
            break

    client_socket.close()
    print("Conexão com o cliente fechada.")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('0.0.0.0', 9999))
    server.listen(5)
    print("Servidor iniciado e aguardando conexões...")

    while True:
        client_socket, addr = server.accept()
        print(f"Conexão estabelecida com {addr}")
        client_handler = threading.Thread(target=handle_client, args=(client_socket,))
        client_handler.start()

if __name__ == "__main__":
    start_server()