# FastAPI é uma framework
pip install fastapi uvicorn sqlalchemy passlib[crypt] python-jose[cryptography] python-dotenv python-multipart
# uvicorn - gestor de servidor 
# agsi - gere requisições assíncronas
# python-jose -> gestão dos tokens
# python-dotenv - criar variáveis do ambiente
# python-multipart - dependência do python-jose

# Testar a aplicação
uvicorn main:app --reload

# Criar as nossas rotas
http://127.0.0.1:8000/orders/

#configurar o env.py da pasta alembic
import sys
import os 

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

linha 26 alterar para 
from models import base 
target_metadata  = base.metadata

#criar o ficheiro de migração 
alembic revision --autogenerate-m "Criação das tabelas"
#Executar o ficheiro de migração
alembic upgrade head

# o que uma dependência no SQL Alchemy ?
# É uma função que devolve um valor que vai ser utilizado como 
#parâmetro em outras funções 