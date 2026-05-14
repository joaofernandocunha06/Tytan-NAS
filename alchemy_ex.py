from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import Session

'''
Quando o SQLite percebe que banco.db não existe, ele cria o arquivo automaticamente.

Então:

engine = conexão/configuração do banco
o arquivo físico do banco nasce quando a conexão é usada pela primeira vez

Normalmente isso acontece aqui:
'''
engine = create_engine("sqlite:///banco.db")

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]

Base.metadata.create_all(engine)

with Session(engine) as session:
    usuario = User(nome="João")

    session.add(usuario)

    session.commit()