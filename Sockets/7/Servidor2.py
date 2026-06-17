import socket
import struct
import threading
import sys

# Configurações do Grupo Multicast
MULTICAST_GROUP = '224.1.1.2'
PORT = 5007

def escutar_grupo():
    """Função que roda em segundo plano para receber mensagens do grupo."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(('', PORT))
    
    # Entrar no grupo multicast
    mreq = struct.pack("4sl", socket.inet_aton(MULTICAST_GROUP), socket.INADDR_ANY)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)
    
    print(f"[*] Servidor sintonizado no grupo {MULTICAST_GROUP}:{PORT}")
    
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            mensagem = data.decode('utf-8')
            # Ignora as próprias mensagens se vierem do mesmo IP/Porta (opcional)
            print(f"\n[{addr[0]}:{addr[1]}] diz: {mensagem}\nServidor > ", end="")
        except Exception as e:
            print(f"Erro ao receber: {e}")
            break

def enviar_mensagens():
    """Função principal para enviar mensagens para o grupo."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    
    # Configura o Time-To-Live (TTL) para 1 (restrito à rede local)
    ttl = struct.pack('b', 1)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)
    
    # Inicia a thread para escutar o grupo enquanto enviamos
    thread_escuta = threading.Thread(target=escutar_grupo, daemon=True)
    thread_escuta.start()
    
    print("--- CHAT MULTICAST INICIADO (SERVIDOR) ---")
    print("Digite suas mensagens abaixo:")
    
    while True:
        try:
            msg = input("Servidor > ")
            if msg.lower() == 'sair':
                break
            if msg.strip():
                sock.sendto(f"[Servidor]: {msg}".encode('utf-8'), (MULTICAST_GROUP, PORT))
        except (KeyboardInterrupt, SystemExit):
            break

if __name__ == '__main__':
    enviar_mensagens()