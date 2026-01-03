from dataclasses import dataclass

@dataclass
class Tratta:
    id1: int
    id2: int
    nome_hub1: str
    nome_hub2: str
    media_tratta : float

    def __str__(self):
        return f")[{self.nome_hub1}-> {self.nome_hub2}]-- Guadagno Medio Per Spedizione: ${self.media_tratta}]"

    def __repr__(self):
        return f"{self.id1}-{self.id2}: {self.media_tratta}"


