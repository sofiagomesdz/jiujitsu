from typing import Dict, List, Tuple

class Competidor:
    def __init__(self, nome, cpf, idade, genero, peso, faixa, escola, cad_unico=False):
        self.nome = nome
        self.cpf = cpf
        self.idade = idade
        self.genero = genero.upper()
        self.peso = peso
        self.faixa = faixa
        self.escola = escola
        self.cad_unico = cad_unico

    def __repr__(self):
        return (f"<Competidor(nome='{self.nome}', idade={self.idade}, genero='{self.genero}', "
                f"peso={self.peso}, faixa='{self.faixa}', escola='{self.escola}')>")

    def to_dict(self) -> Dict:
        """Converte o competidor para dicionário simples"""
        return {
            "nome": self.nome,
            "cpf": self.cpf,
            "idade": self.idade,
            "genero": self.genero,
            "peso": self.peso,
            "faixa": self.faixa,
            "escola": self.escola,
            "cad_unico": self.cad_unico
        }


def determinar_categoria(idade: int, genero: str, faixa: str, peso: float) -> Dict:
    """
    Retorna um dicionário com informações da categoria:
    - grupo_etario: Infantil, Juvenil, Adulto, MasterX
    - faixa_etaria: descrição
    - peso_intervalo: tupla (min, max) ou 'Livre' se não aplicável
    """
    genero = genero.upper()
    # Grupo etário
    if idade <= 12:
        grupo = "Infantil"
        faixa_etaria = "0-12"
    elif idade < 16:
        grupo = "Juvenil"
        faixa_etaria = "13-15"
    elif idade <= 30:
        grupo = "Adulto"
        faixa_etaria = "16-30"
    else:
        # Masters: a partir dos 30, cada 5 anos
        master_index = ((idade - 30) // 5) + 1
        grupo = f"Master{master_index}"
        faixa_etaria = f"{30 + (master_index-1)*5} - {30 + master_index*5 - 1}"

    # Intervalos de peso (genéricos)
    peso_classes_m = [(0,50),(50,57),(57,64),(64,71),(71,78),(78,86),(86,100),(100,1000)]
    peso_classes_f = [(0,45),(45,48),(48,52),(52,56),(56,60),(60,66),(66,72),(72,1000)]

    classes = peso_classes_m if genero == "M" else peso_classes_f
    peso_intervalo = None
    for lo, hi in classes:
        if lo <= peso <= hi:
            peso_intervalo = (lo, hi)
            break
    if peso_intervalo is None:
        peso_intervalo = ("Livre", "Livre")

    return {
        "grupo": grupo,
        "faixa_etaria": faixa_etaria,
        "peso_intervalo": peso_intervalo,
        "genero": genero,
        "faixa": faixa
    }


def agrupar_competidores_por_categoria(competidores: List[Competidor]) -> Dict[Tuple, List[Competidor]]:
    """
    Agrupa objetos Competidor em dicionário de categorias.
    Chave = (grupo, faixa, peso_intervalo, genero)
    """
    categorias = {}
    for c in competidores:
        cat = determinar_categoria(c.idade, c.genero, c.faixa, c.peso)
        key = (cat["grupo"], cat["faixa"], cat["peso_intervalo"], cat["genero"])
        categorias.setdefault(key, []).append(c)
    return categorias
