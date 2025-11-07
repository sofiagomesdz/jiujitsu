from typing import Dict, Tuple, List

class Categoria:
    def __init__(self, grupo: str, faixa_etaria: str, peso_intervalo: Tuple, genero: str, faixa: str):
        self.grupo = grupo
        self.faixa_etaria = faixa_etaria
        self.peso_intervalo = peso_intervalo
        self.genero = genero
        self.faixa = faixa

    def __repr__(self):
        return (f"<Categoria(grupo='{self.grupo}', faixa='{self.faixa}', genero='{self.genero}', "
                f"peso={self.peso_intervalo}, faixa_etaria='{self.faixa_etaria}')>")

    @staticmethod
    def determinar_categoria(idade: int, genero: str, faixa: str, peso: float) -> "Categoria":
        """Determina e retorna um objeto Categoria conforme os parâmetros"""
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
            master_index = ((idade - 30) // 5) + 1
            grupo = f"Master{master_index}"
            faixa_etaria = f"{30 + (master_index-1)*5} - {30 + master_index*5 - 1}"

        # Intervalos de peso
        peso_classes_m = [(0,50),(50,57),(57,64),(64,71),(71,78),(78,86),(86,100),(100,1000)]
        peso_classes_f = [(0,45),(45,48),(48,52),(52,56),(56,60),(60,66),(66,72),(72,1000)]

        classes = peso_classes_m if genero == "M" else peso_classes_f
        peso_intervalo = next(((lo, hi) for lo, hi in classes if lo <= peso <= hi), ("Livre", "Livre"))

        return Categoria(grupo, faixa_etaria, peso_intervalo, genero, faixa)
