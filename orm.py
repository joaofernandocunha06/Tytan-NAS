from sqlalchemy import create_engine
from sqlalchemy import ForeignKey
from sqlalchemy import select
from datetime import date

from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker
)

engine = create_engine("sqlite:///banco.db")

SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class Dia(Base):

    __tablename__ = "dias"

    id: Mapped[int] = mapped_column(primary_key=True)

    data: Mapped[date]

    arquivos: Mapped[list["Arquivo"]] = relationship(
        back_populates="dia"
    )


class Arquivo(Base):

    __tablename__ = "arquivos"

    id: Mapped[int] = mapped_column(primary_key=True)

    nome: Mapped[str]

    caminho: Mapped[str]

    extensao: Mapped[str]

    tamanho: Mapped[int]

    dia_id: Mapped[int] = mapped_column(
        ForeignKey("dias.id")
    )

    dia: Mapped["Dia"] = relationship(
        back_populates="arquivos"
    )

def obter_ou_criar_dia():

    hoje = date.today()

    with SessionLocal() as session:

        statement = select(Dia).where(
            Dia.data == hoje
        )

        dia = session.scalar(statement)

        if dia:
            return dia.id

        novo_dia = Dia(data=hoje)

        session.add(novo_dia)

        session.commit()

        return novo_dia.id
    
def registrar_arquivo(
    nome: str,
    caminho: str,
    extensao: str,
    tamanho: int
):

    dia_id = obter_ou_criar_dia()

    with SessionLocal() as session:

        arquivo = Arquivo(
            nome=nome,
            caminho=caminho,
            extensao=extensao,
            tamanho=tamanho,
            dia_id=dia_id
        )

        session.add(arquivo)

        session.commit()

def arquivos_de_hoje():

    hoje = date.today()

    with SessionLocal() as session:

        statement = select(Dia).where(
            Dia.data == hoje
        )

        dia = session.scalar(statement)

        if not dia:
            return []

        return dia.arquivos

def ultimos_arquivos(limite: int = 10):

    with SessionLocal() as session:

        statement = (
            select(Arquivo)
            .order_by(Arquivo.id.desc())
            .limit(limite)
        )

        return session.scalars(statement).all()
    
def procurar_arquivo(nome: str):

    with SessionLocal() as session:

        statement = select(Arquivo).where(
            Arquivo.nome.like(f"%{nome}%")
        )

        return session.scalars(statement).all()

def db_init():

    Base.metadata.create_all(engine)

    print("database initialized")