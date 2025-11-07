# ===============================================
#  ORM - Sistema de Controle de Lutas (Jiu-Jitsu)
#  Autor: Sofia Gomes dos Santos e grupo
#  Versão com categorização automática (CBJJ/IBJJF)
# ===============================================

from sqlalchemy import (
    create_engine, Column, Integer, String, Float, Boolean,
    Date, ForeignKey
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import date

# ------------------ CONFIGURAÇÃO DO BANCO ------------------

DATABASE_URL = "sqlite:///jiujitsu.db"
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ------------------ CLASSE ESCOLA ------------------

class Escola(Base):
    _tablename_ = "escolas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    nome_fantasia = Column(String(100))
    cnpj = Column(String(18), unique=True)
    endereco = Column(String(200))
    telefone = Column(String(20))
    responsavel = Column(String(100))
    email = Column(String(100))

    competidores = relationship("Competidor", back_populates="escola")

# ------------------ CLASSE COMPETIDOR ------------------

class Competidor(Base):
    _tablename_ = "competidores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    cpf = Column(String(14), unique=True)
    genero = Column(String(10))
    idade = Column(Integer)
    peso = Column(Float)
    faixa = Column(String(20))
    cad_unico = Column(Boolean, default=False)
    comprovante_pagamento = Column(String(200))
    contato = Column(String(100))
    categoria_etaria = Column(String(30))
    categoria_peso = Column(String(30))

    escola_id = Column(Integer, ForeignKey("escolas.id"))
    escola = relationship("Escola", back_populates="competidores")

# ------------------ CLASSIFICAÇÃO DE CATEGORIAS ------------------

def classificar_categoria_etaria(idade: int) -> str:
    """Define a categoria de idade segundo CBJJ/IBJJF."""
    if idade <= 12:
        return "Infantil"
    elif idade <= 16:
        return "Juvenil"
    elif idade < 30:
        return "Adulto"
    elif 30 <= idade < 35:
        return "Master 1"
    elif 35 <= idade < 40:
        return "Master 2"
    elif 40 <= idade < 45:
        return "Master 3"
    elif 45 <= idade < 50:
        return "Master 4"
    elif 50 <= idade < 55:
        return "Master 5"
    elif 55 <= idade < 60:
        return "Master 6"
    else:
        return "Master 7"


def classificar_categoria_peso(peso: float, genero: str) -> str:
    """Define a categoria de peso com base em tabela IBJJF (adulto, kimono)."""
    genero = genero.lower()
    categorias_masculino = [
        (57.5, "Galo"), (64.0, "Pluma"), (70.0, "Pena"), (76.0, "Leve"),
        (82.3, "Médio"), (88.3, "Meio-Pesado"), (94.3, "Pesado"),
        (100.5, "Super Pesado"), (999, "Pesadíssimo")
    ]

    categorias_feminino = [
        (48.5, "Galo"), (53.5, "Pluma"), (58.5, "Pena"), (64.0, "Leve"),
        (69.0, "Médio"), (74.0, "Meio-Pesado"), (79.3, "Pesado"), (999, "Super Pesado")
    ]

    tabela = categorias_masculino if genero.startswith("m") else categorias_feminino
    for limite, nome in tabela:
        if peso <= limite:
            return nome
    return "Indefinido"

# ------------------ FUNÇÕES DO SISTEMA ------------------

def criar_banco():
    Base.metadata.drop_all(engine) # Drop existing tables
    Base.metadata.create_all(engine)
    print("✅ Banco de dados e tabelas criadas com sucesso!\n")


def cadastrar_escola(session):
    print("\n--- CADASTRAR ESCOLA ---")
    nome = input("Nome da escola: ")
    nome_fantasia = input("Nome fantasia: ")
    cnpj = input("CNPJ: ")
    endereco = input("Endereço: ")
    telefone = input("Telefone: ")
    responsavel = input("Responsável: ")
    email = input("E-mail: ")

    escola = Escola(
        nome=nome, nome_fantasia=nome_fantasia, cnpj=cnpj,
        endereco=endereco, telefone=telefone,
        responsavel=responsavel, email=email
    )
    session.add(escola)
    session.commit()
    print("🏫 Escola cadastrada com sucesso!\n")


def inscrever_aluno(session):
    print("\n--- INSCRIÇÃO DE ALUNO ---")

    escolas = session.query(Escola).all()
    if not escolas:
        print("❌ Nenhuma escola cadastrada ainda.")
        return

    print("\nEscolas disponíveis:")
    for e in escolas:
        print(f"{e.id} - {e.nome}")

    escola_id = int(input("Selecione o ID da escola do aluno: "))

    nome = input("Nome completo: ")
    cpf = input("CPF: ")
    genero = input("Gênero (Masculino/Feminino): ")
    idade = int(input("Idade: "))
    peso = float(input("Peso (kg): "))
    faixa = input("Faixa: ")
    cad_unico = input("Possui CadÚnico? (s/n): ").lower() == "s"
    comprovante = input("Nome do arquivo do comprovante (simulação): ")
    contato = input("Contato (e-mail ou telefone): ")

    # Classificação automática
    categoria_idade = classificar_categoria_etaria(idade)
    categoria_peso = classificar_categoria_peso(peso, genero)

    novo = Competidor(
        nome=nome, cpf=cpf, genero=genero, idade=idade,
        peso=peso, faixa=faixa, cad_unico=cad_unico,
        comprovante_pagamento=comprovante, contato=contato,
        escola_id=escola_id,
        categoria_etaria=categoria_idade,
        categoria_peso=categoria_peso
    )

    session.add(novo)
    session.commit()
    print(f"✅ Aluno {nome} inscrito com sucesso!")
    print(f"➡ Categoria: {categoria_idade} - Peso: {categoria_peso}\n")


# ------------------ MENU PRINCIPAL ------------------

def menu():
    criar_banco()
    session = SessionLocal()

    while True:
        print("""
======== MENU PRINCIPAL ========
1 - Cadastrar nova escola
2 - Inscrever novo aluno
3 - Listar competidores
0 - Sair
================================
""")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_escola(session)
        elif opcao == "2":
            inscrever_aluno(session)
        elif opcao == "3":
            competidores = session.query(Competidor).all()
            print("\n--- LISTA DE COMPETIDORES ---")
            for c in competidores:
                print(f"{c.nome} | {c.categoria_etaria} - {c.categoria_peso} | {c.faixa} | Escola: {c.escola.nome}")
            print()
        elif opcao == "0":
            print("Encerrando o sistema... 👋")
            break
        else:
            print("Opção inválida!\n")

    session.close()


# ------------------ EXECUÇÃO ------------------

if _name_ == "_main_":
    menu()