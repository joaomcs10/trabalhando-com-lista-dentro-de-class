"""
Exercício Manipulador de Listas em Python

Objetivo:

Neste exercício, você criará uma aplicação Python que ajuda os usuários a
manipular listas de números inteiros. A aplicação deve oferecer opções para
adicionar elementos, remover elementos, encontrar o maior e o menor elemento,
calcular a média dos elementos e mais.

Requisitos:

    1. Crie uma classe chamada ManipuladorDeLista que será responsável por todas as
    operações de manipulação de lista.

        - adicionar_elemento(elemento): adiciona um elemento no final da lista.
        - remover_elemento(elemento): remove a primeira ocorrência do elemento na lista.
        - encontrar_maior(): encontra e retorna o maior elemento da lista.
        - encontrar_menor(): encontra e retorna o menor elemento da lista.
        - calcular_media(): calcula e retorna a média dos elementos na lista.
        - mostrar_lista(): retorna a lista atual.

    2. Implemente uma função menu() que serve como interface do usuário. Essa
    função deve mostrar um menu com as opções de manipulação e realizar a operação
    escolhida pelo usuário.

    3. O programa deve continuar rodando e mostrando o menu até que o usuário escolha sair.

"""

class ManipuladorDeLista:

    def __init__(self):

        self.lista = []

    def adicionar_elemento(self, valor):

        if not isinstance(valor,int):

            print('Elemento invalido, digite um numero inteiro')

        else:

            self.lista.append(valor)

            print(f'O numero : {valor} adicionado com sucesso')

    def remover_elemento(self, valor):

        if valor in self.lista:

            self.lista.remove(valor)

            print(f'O numero : {valor} removido com sucesso')

            return True

        else:

            print(f'O numero : {valor} não existe na lista')

            return False

    def encontrar_maior(self):

        if self.lista:

            maior = max(self.lista)

            print(f'O maior numero na lista e : {maior}')

            return maior

        else:

            print('A lista está vazia')

            return None

    def encontrar_menor(self):

        if self.lista:

            menor = min(self.lista)

            print(f'O menor numero na lista e : {menor}')

            return menor

        else:

            print('A lista está vazia')

            return None

    def calcular_media(self):

        if self.lista:

            media = sum(self.lista)/len(self.lista)

            print(f'A media da lista e: {media:.2f}')

            return media

        else:

            print('A lista está vazia')

            return None



    def mostrar_lista(self):

        if self.lista:

          numeros = ' '.join(str(n) for n in self.lista)

          print(f'A lista atual e : {numeros} ')

        else:

            print('A lista está vazia')

def menu():

    m = ManipuladorDeLista()

    while True:

      print('Bem vindo ao manipulador de listas')
      print(' ---- Menu ----')
      print('1 - Adicionar numero')
      print('2 - Remover numero')
      print('3 - Maior numero ')
      print('4 - Menor numero ')
      print('5 - calcular Media')
      print('6 - Mostrar lista')
      print('7 - Sair do programa')

      try:


          entrada = int(input('Escolha uma opção : '))

      except ValueError :

            print('Opção invalida. Tente novamente')

            continue

      if entrada == 1 :

          while True:

             try:

                 elemento = int(input('Digite o numero que deseja adicionar : '))

                 m.adicionar_elemento(elemento)

                 break

             except ValueError:

                 print('Digite um numero inteiro')

      elif entrada == 2 :

          while True:

             try:

                 elemento = int(input('Digite o numero que deseja remover: '))

                 if elemento in m.lista:

                     m.remover_elemento(elemento)

                     break

                 else:

                      print(f'O numero: {elemento} não existe na lista. Tente novamente')

             except ValueError:

                 print('Escolha invalida, por favor digite um numero inteiro')

      elif entrada == 3 :

           m.encontrar_maior()

      elif entrada == 4:

           m.encontrar_menor()

      elif entrada == 5:

           m.calcular_media()

      elif entrada == 6:

           m.mostrar_lista()

      elif entrada == 7:

           print('Saindo do programa....')

           print('\n Programa finalizado com sucesso')

           break

      else:

            print('entrada invalida. Tente novamente')

menu()
