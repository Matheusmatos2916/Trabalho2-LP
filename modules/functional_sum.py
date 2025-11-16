"""Implementação funcional para somar elementos de uma lista.
Inclui: recursão simples, recursão com acumulador, e reduce.
"""

from functools import reduce
from typing import List, Optional


class FunctionalSum:
    """Classe que encapsula estratégias funcionais de soma de listas."""
    
    def __init__(self, lst: Optional[List[int]] = None):
        """Inicializa a classe com uma lista opcional."""
        self.lst = lst if lst is not None else []
    
    def sum_list(self, lst: Optional[List[int]] = None) -> int:
        """Função recursiva tradicional.
        
        Args:
            lst: Lista a ser somada. Se None, usa a lista da instância.
        """
        target_list = lst if lst is not None else self.lst
        if not target_list:
            return 0
        return target_list[0] + self.sum_list(target_list[1:])

    def sum_tail(self, lst: Optional[List[int]] = None, acc: int = 0) -> int:
        """Recursão com acumulador (sem TCO real em Python, mas representativa).
        
        Args:
            lst: Lista a ser somada. Se None, usa a lista da instância.
            acc: Acumulador inicial.
        """
        target_list = lst if lst is not None else self.lst
        if not target_list:
            return acc
        return self.sum_tail(target_list[1:], acc + target_list[0])

    def sum_reduce(self, lst: Optional[List[int]] = None) -> int:
        """Soma usando reduce.
        
        Args:
            lst: Lista a ser somada. Se None, usa a lista da instância.
        """
        target_list = lst if lst is not None else self.lst
        return reduce(lambda a, b: a + b, target_list, 0)
