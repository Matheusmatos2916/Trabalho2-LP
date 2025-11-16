""" Implementação de estilo lógico (inspirada em Prolog) para somar elementos de uma lista.
Usa geradores para simular busca/nondeterminismo e expressar a relação sumo(Lista, Soma).
"""

from typing import List, Generator, Optional


class LogicalSum:
    """Classe que implementa soma lógica estilo Prolog usando geradores."""
    
    def __init__(self, lst: Optional[List[int]] = None):
        """Inicializa a classe com uma lista opcional."""
        self.lst = lst if lst is not None else []
    
    def sum_relation(self, lst: Optional[List[int]] = None) -> Generator[int, None, None]:
        """Relação lógica: produz possíveis valores da soma para a lista dada.
        Caso base: sumo([], 0).
        Caso recursivo: sumo([H|T], S) :- sumo(T, ST), S is H + ST.
        Retorna via 'yield' os resultados possíveis (aqui determinístico: apenas um).
        
        Args:
            lst: Lista a ser somada. Se None, usa a lista da instância.
        """
        target_list = lst if lst is not None else self.lst
        
        if target_list == []:
            yield 0
            return

        head, tail = target_list[0], target_list[1:]
        for sub_sum in self.sum_relation(tail):
            yield head + sub_sum

    def query_sum(self, lst: Optional[List[int]] = None) -> List[int]:
        """Executa a 'consulta lógica' e retorna todas as soluções (geralmente uma).
        
        Args:
            lst: Lista a ser somada. Se None, usa a lista da instância.
        """
        return list(self.sum_relation(lst))
