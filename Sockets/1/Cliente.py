import socket

def send_command(command):
    host = "127.0.0.1"
    port = 12345

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))

    client_socket.send(command.encode())
    response = client_socket.recv(1024).decode()
    print(f"Resposta do servidor: {response}")

    client_socket.close()


send_command("GET-FORTUNE")
#send_command("ADD-FORTUNE Aprenda com os erros e siga em frente.")
#send_command("UPD-FORTUNE 2 A paciência é uma virtude.")
#send_command("LST-FORTUNE")