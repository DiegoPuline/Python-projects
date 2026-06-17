import socket
import time
import random
import threading

def simulate_transactions(branch_id):
    max_attempts = 5
    attempt = 0

    while attempt < max_attempts:
        try:
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect(('127.0.0.1', 9999))
            print(f"Filial {branch_id} conectada ao servidor central.")

            for i in range(1500):
                transaction_type = random.choice(["COMPRA", "VENDA"])
                amount = random.randint(1, 1000)
                transaction = f"{branch_id}|{transaction_type}|{amount}"

                client_socket.send(transaction.encode('utf-8'))

                time.sleep(random.uniform(0.1, 0.5))

            print(f"Filial {branch_id} finalizou suas transações.")
            break

        except Exception as e:
            attempt += 1
            print(f"Erro na filial {branch_id} (tentativa {attempt}/{max_attempts}): {e}. Tentando reconectar...")
            time.sleep(5)
        finally:
            client_socket.close()

    if attempt == max_attempts:
        print(f"Filial {branch_id} atingiu o limite máximo de tentativas. Abortando.")

if __name__ == "__main__":
    branches = ["Filial1", "Filial2", "Filial3", "Filial4", "Filial5"]
    threads = []

    for branch in branches:
        thread = threading.Thread(target=simulate_transactions, args=(branch,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("Todas as filiais finalizaram suas transações.")