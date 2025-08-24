import ctypes
import sys
import os
import subprocess
import tkinter as tk

from actions import clear_dns_cache, get_ip_address


# =========================
# Função para verificar admin
# =========================
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

# =========================
# Elevação de privilégios
# =========================
if not is_admin():
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, " ".join(sys.argv), None, 1
    )
    sys.exit()

# =========================
# Configurações da janela
# =========================
root = tk.Tk()
root.title("Painel de Ferramentas")
root.geometry("700x400")
root.configure(bg="#f0f0f0")

# =========================
# Função para atualizar resultado
# =========================
def update_result(text):
    result_text.config(state="normal")
    result_text.delete(1.0, tk.END)
    result_text.insert(tk.END, text)
    result_text.config(state="disabled")

# =========================
# Frames principais
# =========================
frame_left = tk.Frame(root, bg="#f0f0f0", width=200)
frame_left.pack(side="left", fill="y", padx=10, pady=10)

frame_right = tk.Frame(root, bg="#ffffff")
frame_right.pack(side="right", fill="both", expand=True, padx=10, pady=10)

# =========================
# Botões na esquerda
# =========================
btn_dns = tk.Button(
    frame_left, text="Limpar DNS", width=20, bg="#4CAF50", fg="white",
    font=("Helvetica", 11, "bold"), command=lambda: clear_dns_cache(update_result)
)
btn_dns.pack(pady=10)

btn_ip = tk.Button(
    frame_left, text="Exibir IPs", width=20, bg="#2196F3", fg="white",
    font=("Helvetica", 11, "bold"), command=lambda: get_ip_address(update_result)
)
btn_ip.pack(pady=10)


# =========================
# Área de resultados com barra de rolagem
# =========================
result_text = tk.Text(frame_right, font=("Helvetica", 11), bg="#ffffff", fg="#333333", wrap="word")
scrollbar = tk.Scrollbar(frame_right, command=result_text.yview)
scrollbar.pack(side="right", fill="y")
result_text.config(yscrollcommand=scrollbar.set)
result_text.pack(fill="both", expand=True)
result_text.config(state="disabled")

# =========================
# Loop principal
# =========================
root.mainloop()
