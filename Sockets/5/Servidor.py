import socket
import threading

branch_data = {}
data_lock = threading.Lock()

def handle_branch_connection(branch_socket, branch_address):
    print(f"Conexão estabelecida com a filial {branch_address}")
    try:
        while True:
            data = branch_socket.recv(1024).decode('utf-8')
            if not data:
                print(f"Conexão com a filial {branch_address} fechada pelo cliente.")
                break

            if "|" not in data:
                print(f"Dados malformados recebidos da filial {branch_address}: {data}")
                continue
            
            parts = data.split("|")
            if len(parts) != 3:
                print(f"Dados malformados recebidos da filial {branch_address}: {data}")
                continue

            branch_id, transaction_type, amount = parts

            with data_lock:
                if branch_id not in branch_data:
                    branch_data[branch_id] = []
                branch_data[branch_id].append((transaction_type, float(amount)))
                print(f"Recebido da filial {branch_id}: {transaction_type} de R${amount}")

    except Exception as e:
        print(f"Erro na conexão com a filial {branch_address}: {e}")
    finally:
        branch_socket.close()
        print(f"Conexão com a filial {branch_address} fechada.")

def start_central_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('0.0.0.0', 9999))
    server.listen(5)
    print("Servidor central iniciado. Aguardando conexões das filiais...")

    while True:
        branch_socket, branch_address = server.accept()
        thread = threading.Thread(target=handle_branch_connection, args=(branch_socket, branch_address))
        thread.start()

if __name__ == "__main__":
    start_central_server()