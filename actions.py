import os
import re
import subprocess
import threading

def clear_dns_cache(callback=None):
    """Limpa o cache DNS do Windows e chama o callback com mensagem"""
    os.system("cmd /c ipconfig /flushdns")
    message = "Cache DNS limpo com sucesso!"
    if callback:
        callback(message)

def get_ip_address(callback=None):

    try:
        result = subprocess.run("cmd /c ipconfig", shell=True, capture_output=True, text=True)
        output = result.stdout
        ipv4_matches = re.findall(r"IPv4.*?: (\d+\.\d+\.\d+\.\d+)", output)
        ipv6_matches = re.findall(r"IPv6.*?: ([\da-fA-F:]+)", output)

        message = "Informações de IP do seu computador!\n\n"
        message += "IPv4:\n" + ("\n".join(ipv4_matches) if ipv4_matches else "Não encontrado")
        message += "\n\nIPv6:\n" + ("\n".join(ipv6_matches) if ipv6_matches else "Não encontrado")

        if callback:
            callback(message)

    except Exception as e:
        if callback:
            callback(f"Erro ao obter IPs: {e}")

