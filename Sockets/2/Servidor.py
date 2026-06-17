import socket

def calcular_resultado(numeros, operacao):
    if operacao == '+':
        return sum(numeros)
    elif operacao == '-':
        resultado = numeros[0]
        for num in numeros[1:]:
            resultado -= num
        return resultado
    elif operacao == '*':
        resultado = 1
        for num in numeros:
            resultado *= num
        return resultado
    elif operacao == '/':
        resultado = numeros[0]
        for num in numeros[1:]:
            resultado /= num
        return resultado
    else:
        raise ValueError("Operação inválida")

def main():
    host = '127.0.0.1'
    port = 12345

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor_socket:
        servidor_socket.bind((host, port))
        servidor_socket.listen(1)
        print(f"Servidor escutando em {host}:{port}")

        while True:
            conn, addr = servidor_socket.accept()
            with conn:
                print(f"Conexão estabelecida com {addr}")
                numeros = []
                while True:
                    data = conn.recv(1024).decode('utf-8')
                    if not data:
                        break
                    if data.strip() in ['+', '-', '*', '/']:
                        operacao = data.strip()
                        break
                    numeros.append(int(data.strip()))
                
                try:
                    resultado = calcular_resultado(numeros, operacao)
                    conn.sendall(str(resultado).encode('utf-8'))
                except Exception as e:
                    conn.sendall(f"Erro: {str(e)}".encode('utf-8'))

if __name__ == "__main__":
    main()