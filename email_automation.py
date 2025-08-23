import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Informações do remetente
remetente = "filipefrancabatista@gmail.com"
senha = "thkicgsfrxkoaswj"

# Destinatários
destinatarios = ["filipecanindr@gmail.com", "lucasfrancabatista@gmail.com"]

# Criando a mensagem
mensagem = MIMEMultipart()
mensagem['From'] = remetente
mensagem['To'] = ", ".join(destinatarios)
mensagem['Subject'] = "Teste de Automação em Python"

corpo = "Este é um teste de automação em Python"
mensagem.attach(MIMEText(corpo, 'plain'))

# Conectando ao servidor Gmail e enviando o e-mail
try:
    servidor = smtplib.SMTP('smtp.gmail.com', 587)
    servidor.starttls()
    servidor.login(remetente, senha)
    servidor.sendmail(remetente, destinatarios, mensagem.as_string())
    servidor.quit()
    print("E-mail enviado com sucesso!")
except Exception as e:
    print(f"Erro ao enviar e-mail: {e}")
