import subprocess
import threading
import queue
import ipaddress
import sys
import platform

def ping_ip(ip, result_queue):
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', '-w', '500', str(ip)]
    
    try:
        output = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=2)
        if output.returncode == 0:
            result_queue.put((str(ip), True))
        else:
            result_queue.put((str(ip), False))
    except:
        result_queue.put((str(ip), False))

def scan_network(network_str):
    try:
        network = ipaddress.ip_network(network_str, strict=False)
    except ValueError:
        print("[-] Faixa de IP inválida. Exemplo: 192.168.1.0/24")
        sys.exit(1)
    
    print(f"[*] Escaneando {network.network_address} / {network.prefixlen} ({network.num_addresses} IPs possíveis)...")
    print("[*] Isso pode demorar alguns segundos/minutos dependendo da rede.\n")
    
    result_queue = queue.Queue()
    threads = []
    
    max_threads = 100
    
    for ip in network.hosts():
        t = threading.Thread(target=ping_ip, args=(ip, result_queue))
        t.start()
        threads.append(t)

        while threading.active_count() > max_threads + 1:
            pass
    
    for t in threads:
        t.join()
    
    active_devices = []
    while not result_queue.empty():
        ip, alive = result_queue.get()
        if alive:
            active_devices.append(ip)
    
    if active_devices:
        print("\nDispositivos ativos encontrados:")
        print("IP".ljust(20) + "Status")
        print("-" * 30)
        for ip in sorted(active_devices):
            print(f"{ip:<20}Online")
        print(f"\nTotal encontrado: {len(active_devices)}")
    else:
        print("[-] Nenhum dispositivo respondeu ao ping.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python ping_scanner.py 192.168.1.0/24")
        sys.exit(1)
    
    scan_network(sys.argv[1])