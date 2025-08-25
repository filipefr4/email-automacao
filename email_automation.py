import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

remetente = os.getenv("EMAIL_USER")
senha = os.getenv("EMAIL_PASS")
destinatarios = ["filipecanindr@gmail.com"]

mensagem = MIMEMultipart()
mensagem['From'] = remetente
mensagem['To'] = ", ".join(destinatarios)
mensagem['Subject'] = "Teste de Automação em Python"

corpo = "Este é um teste de automação em Python"
mensagem.attach(MIMEText(corpo, 'plain'))

servidor = smtplib.SMTP('smtp.gmail.com', 587)
servidor.starttls()
servidor.login(remetente, senha)
servidor.sendmail(remetente, destinatarios, mensagem.as_string())
servidor.quit()

print("E-mail enviado com sucesso!")
