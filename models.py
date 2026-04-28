from sqlalchemy import create_engine, Collumn, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils.types import ChoiceType

# Criando a conexão do banco de dados
db = create_engine("sqlite:///banco.db")

# Cria a base do banco de dados
Base = declarative_base()

# Criar as claasses/tabelas do banco
class Usuario(Base):
    __tablename__ = "usuarios"
    id = Collumn("id", Integer, primary_key=True, autoincrement=True)
    nome = Collumn("nome", String)
    email = Collumn("email", String, nullable=False)
    senha = Collumn("senha", String)
    ativo = Collumn("ativo", Boolean)
    admin = Collumn("admin", Boolean, default=False)

    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin

# Pedido
class Pedido(Base):
    __tablename__ = "pedidos"

    STATUS_PEDIDOS = (
        ("PENDENTE","PENDENTE"),
        ("CANCELADO","CANCELADO"),
        ("FINALIZADO","FINALIZADO")
    )
    id = Collumn("id", Integer, primary_key=True, autoincrement=True)
    status = Collumn("status", ChoiceType(choices=STATUS_PEDIDOS)) # pendente, cancelado, finalizado
    usuario = Collumn("usuario", ForeignKey("usuarios.id")) 
    preco = Collumn("preco", Float)

    def __init__(self, usuario, status='PENDENTE', preco=0):
        self.usuario = usuario
        self.preco = preco
        self.status = status
    # itens =
# Executa a criação dos metadados do banco (cria efetivamento o banco de dados)