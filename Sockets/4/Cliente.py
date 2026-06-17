import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 9999))

while True:
    command = input("Digite o comando (SALDO, DEPOSITO, SAQUE, SAIR): ")
    client.send(command.encode('utf-8'))
    response = client.recv(1024).decode('utf-8')
    print(response)
    if command.split()[0] == 'SAIR':
        break

client.close()