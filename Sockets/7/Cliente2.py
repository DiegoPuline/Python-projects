import socket
import struct
import threading
import sys

MULTICAST_GROUP = '224.1.1.2'
PORT = 5007

def escutar_grupo(nome_usuario):
    """Escuta tudo o que é enviado no grupo multicast."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(('', PORT))
    
    # Entrar no grupo multicast
    mreq = struct.pack("4sl", socket.inet_aton(MULTICAST_GROUP), socket.INADDR_ANY)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)
    
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            mensagem = data.decode('utf-8')
            
            # Não exibe na tela a própria mensagem que você acabou de enviar
            if not mensagem.startswith(f"[{nome_usuario}]"):
                print(f"\n{mensagem}\n{nome_usuario} > ", end="")
        except Exception as e:
            print(f"Erro ao receber: {e}")
            break

def enviar_mensagens():
    apelido = input("Escolha seu apelido no chat: ").strip()
    if not apelido:
        apelido = "Anônimo"
        
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    ttl = struct.pack('b', 1)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)
    
    # Dispara a escuta em segundo plano
    thread_escuta = threading.Thread(target=escutar_grupo, args=(apelido,), daemon=True)
    thread_escuta.start()
    
    print(f"--- Bem-vindo ao chat, {apelido}! (Digite 'sair' para fechar) ---")
    
    while True:
        try:
            msg = input(f"{apelido} > ")
            if msg.lower() == 'sair':
                break
            if msg.strip():
                formato_msg = f"[{apelido}]: {msg}"
                sock.sendto(formato_msg.encode('utf-8'), (MULTICAST_GROUP, PORT))
        except (KeyboardInterrupt, SystemExit):
            break

if __name__ == '__main__':
    enviar_mensagens()