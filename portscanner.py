import socket
from concurrent.futures import ThreadPoolExecutor


# Воркер: делает всю работу.
# Суть: открываем сокет -> пробуем соединиться -> закрываем.
def check_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)


    if s.connect_ex((ip, port)) == 0:
        print(f"Открыт: {port}")
    s.close()  # чтобы не текла память


# Ввод данных
ip = input("Введите IP: ") or "127.0.0.1"
common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080, 8443, 28579, 29047]

ports_in = input("Введите порты (или Enter для авто-поиска): ").split()
ports = [int(p) for p in ports_in] if ports_in else common_ports


with ThreadPoolExecutor(max_workers=50) as boss:
    for port in ports:
        boss.submit(check_port, ip, port)

print("Сканирование завершено.")