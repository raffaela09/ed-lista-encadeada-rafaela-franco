class Node:
    """cada nó da lista encadeada, ou seja, quem guarda a informacao e aponta para o proximo nó"""
    def __init__(self, data=None):
        self.data = data #guarda o valor real
        self.next = None #guard a seta para o proximo nó -> comeca apontando para nada
#------------------------------------------------------------------
class LinkList:
    """lista encadeada simples, é quem gerencia a lista toda, sabe onde a lista comeca"""
    def __init__(self):
        self.head = None #o head (cabeca) é o ponto de partida, caso seja none, a lista está vazia
        self._size = 0  #variavel auxiliar para o metodo size, um contador interno para saber o tamanho da lista, sem ter a necessidade de contar um por um 
#------------------------------------------------------------------
    def is_empty(self):
        """verifica se a lista está vazia -> true ou false"""
        return self.head is None
#------------------------------------------------------------------
    def size(self):
        """devolve o tamanho da lista"""
        return self._size
#------------------------------------------------------------------
    def insert_beginning(self, value):
        """colocar elementos na lista"""
        new_node = Node(value) #novo nó
        new_node.next = self.head #head, seta que aponta para quem era o nó anterior
        self.head = new_node # atualiza a lista dizendo dizendo que este novo nó é o primeiro
        self._size += 1 #aumenta o contador do tamanho
#------------------------------------------------------------------
    def insert_end(self, value):
        """insere um elemento no final da lista"""
        #ja que o head so conhece o primeiro da fila, para colocar alguem no final
        new_node = Node(value) #novo nó
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            #percorre ate o ultimo nó, enquanto estiver ligado a algo, para a proxima, quando o current.next for none, quer dizer que achamos o ultimo da fila, ai é so ligar com o new_node
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1
#------------------------------------------------------------------
    def search(self, value):
        """busca um elemento na lista, e retorna true ou false"""
        current = self.head
        while current:
            if current.data == value:
                return True
            current = current.next
        return False
#------------------------------------------------------------------
    def remove(self, value):
        """remove o primeiro elemento da lista"""
        if self.is_empty():
            print(f"A lista está vazia. Não é possível remover '{value}'.")
            return False

        #para caso o primeiro elemento (head) seja removido
        if self.head.data == value:
            self.head = self.head.next
            self._size -= 1
            return True

        #caso o elemento esteja no meio ou final da lista
        current = self.head
        while current.next:
            if current.next.data == value:
                # "Pula" o nó que será removido
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        
        print(f"Elemento '{value}' não encontrado para remoção.")
        return False
#------------------------------------------------------------------
    def print_list(self):
        """Imprime os elementos da lista de forma legível."""
        if self.is_empty():
            print("Lista Vazia")
            return
            
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))
#------------------------------------------------------------------

#testes------------------------------------------------------------
if __name__ == "__main__":
    print("--- Iniciando Testes ---")
    lista = LinkList()

    print(f"1. A lista está vazia? {lista.is_empty()}") #esperado: True

    print("\n--- Inserindo Elementos ---")
    lista.insert_end(10)
    lista.insert_end(20)
    lista.insert_beginning(5)
    lista.insert_end(30)
    
    print("2. Imprimindo a lista atual:")
    lista.print_list()  #esperado: 5 -> 10 -> 20 -> 30
    
    print(f"3. Tamanho da lista: {lista.size()}") #esperado: 4
    print(f"4. A lista está vazia? {lista.is_empty()}") #esperado: False

    print("\n--- Buscando Elementos ---")
    print(f"5. Buscar o número 20: {lista.search(20)}") #esperado: True
    print(f"6. Buscar o número 100: {lista.search(100)}") #esperado: False

    print("\n--- Removendo Elementos ---")
    print("7. Removendo o número 10 (meio)...")
    lista.remove(10)
    lista.print_list()  #esperado: 5 -> 20 -> 30

    print("8. Removendo o número 5 (início)...")
    lista.remove(5)
    lista.print_list()  #esperado: 20 -> 30
    
    print("9. Removendo o número 100 (não existe)...")
    lista.remove(100)   #esperado: Mensagem de não encontrado

    print(f"10. Tamanho final da lista: {lista.size()}") #esperado: 2