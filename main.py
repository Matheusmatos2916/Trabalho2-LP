from modules.logical_sum import LogicalSum
from modules.oop_sum import ListSummer
from modules.functional_sum import FunctionalSum

if __name__ == '__main__':
    example = [1, 2, 3, 4, 5]
    
    # Uso com instância
    logical_sum = LogicalSum(example)
    print('Lógico (instância):', logical_sum.query_sum())
    
    # Uso com método passando lista
    logical_sum2 = LogicalSum()
    print('Lógico (parâmetro do método):', logical_sum2.query_sum(example))

    # Uso com instância inicializada com lista
    s1 = ListSummer(example)
    print('Iterativo (instância):', s1.sum_iterative())
    print('Recursivo (instância):', s1.sum_recursive())
    
    # Uso com instância vazia, passando lista como parâmetro
    s2 = ListSummer()
    print('Iterativo (parâmetro):', s2(example, 'iterative'))
    print('Recursivo (parâmetro):', s2(example, 'recursive'))

    # Uso com instância
    functional_sum = FunctionalSum(example)
    print('Funcional (instância):', functional_sum.sum_list())
    print('Funcional (parâmetro do método):', functional_sum.sum_list(example))