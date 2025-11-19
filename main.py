from personagem import Personagem

print("Make Pizza")
print("1.cadastrar pizzaria")
print("2.listar pizzaria")
print("3.ativar pizzaria")
print("4.sair pizzaria")
opcao = int(input("Escolhe uma opção: "))
print("Quais os dados do personagem?")

p1 = Personagem(nome="Enzo",idade=10,altura=1.78,peso=78.0,cor="parda")

print(f"O nome do personagem é {p1.nome}")
print(f"A idade do personagem é {p1.idade}")
print(f"A altura do personagem é {p1.altura}")
print(f"O peso do personagem é {p1.peso}")
print(f"A cor do personagem é {p1.cor}")

# objeto é uma instancia da classe
# p1 é um objeto da classe Personagem
