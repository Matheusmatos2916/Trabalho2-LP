"""Implementação orientada a objetos para somar elementos de uma lista.
Classe: ListSummer
Métodos: sum_iterative, sum_recursive, __call__
"""

from typing import List, Optional

class ListSummer:
    """Classe que encapsula estratégias de soma de listas."""
    
    def __init__(self, lst: Optional[List[int]] = None):
        """Inicializa a classe com uma lista opcional."""
        self.lst = lst if lst is not None else []
    
    def sum_iterative(self, lst: Optional[List[int]] = None) -> int:
        """Soma iterativa dos elementos da lista.
        
        Args:
            lst: Lista a ser somada. Se None, usa a lista da instância.
        """
        target_list = lst if lst is not None else self.lst
        total = 0
        for x in target_list:
            total += x
        return total

    def sum_recursive(self, lst: Optional[List[int]] = None) -> int:
        """Implementação recursiva simples.
        
        Args:
            lst: Lista a ser somada. Se None, usa a lista da instância.
        """
        target_list = lst if lst is not None else self.lst
        if not target_list:
            return 0
        return target_list[0] + self.sum_recursive(target_list[1:])

    def __call__(self, lst: Optional[List[int]] = None, method: str = 'iterative') -> int:
        """Permite chamar o objeto como função.
        
        Args:
            lst: Lista a ser somada. Se None, usa a lista da instância.
            method: Método a ser usado ('iterative' ou 'recursive').
        """
        if method == 'iterative':
            return self.sum_iterative(lst)
        elif method == 'recursive':
            return self.sum_recursive(lst)
        else:
            raise ValueError(f"Método desconhecido: {method}")

