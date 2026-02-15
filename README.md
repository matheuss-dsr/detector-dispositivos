# Detector de Dispositivos na Rede (Ping Sweep)

Uma ferramenta simples em Python para descobrir dispositivos ativos em uma rede local usando **ping sweep** (envio de pacotes ICMP/ping).  
Funciona perfeitamente no **Windows** sem precisar instalar Npcap, libpcap ou Scapy — ideal para ambientes onde você não quer ou não pode instalar drivers extras.

### Por que este projeto?
- Evita o erro comum "No libpcap provider available" do Scapy no Windows.
- Usa apenas bibliotecas padrão do Python + `subprocess` (ping do sistema).
- Multi-thread para escanear mais rápido.
- Fácil de usar e entender — ótimo para aprendizado de redes e cibersegurança.

### Funcionalidades
- Escaneia uma faixa de IP (ex: 192.168.1.0/24)
- Detecta dispositivos que respondem ao ping (ICMP echo reply)
- Mostra lista de IPs ativos com formatação simples
- Multi-thread com limite configurável para não sobrecarregar a rede/máquina

### Limitações
- Dispositivos com firewall que bloqueiam ICMP (ping) **não serão detectados** (ex: muitos celulares Android/iOS, algumas impressoras, dispositivos IoT).
- Mais lento que um scan ARP real (mas não requer privilégios de administrador nem drivers extras).
- Não resolve nomes de host nem MAC addresses (versão básica).

### Requisitos
- Python 3.6 ou superior (testado em 3.8–3.12)
- Windows, Linux ou macOS
- Nenhum pacote externo necessário (só módulos padrão: `subprocess`, `threading`, `queue`, `ipaddress`, `sys`, `platform`)

### Instalação
1. Clone ou baixe este repositório:
   ```bash
   git clone https://github.com/matheuss-dsr/detector-dispositivos.git
   cd detector-dispositivos