import os # Importando uma biblioteca

print ("""
╭━━━╮╱╱╱╭╮╭╮╱╱╱╱╱╱╱╱╱╱╱╱╱╭╮╱╱╱╱╱╱╱╭╮
┃╭━╮┃╱╱╭╯╰┫┃╱╱╱╱╱╱╱╱╱╱╱╱╱┃┃╱╱╱╱╱╱╱┃┃
┃╰━╯┣╮╱┣╮╭┫╰━┳━━┳━╮╭━━┳━━┫╰━┳━━┳━━┫┃
┃╭━━┫┃╱┃┃┃┃╭╮┃╭╮┃╭╮┫━━┫╭━┫╭╮┃╭╮┃╭╮┃┃
┃┃╱╱┃╰━╯┃╰┫┃┃┃╰╯┃┃┃┣━━┃╰━┫┃┃┃╰╯┃╰╯┃╰╮
╰╯╱╱╰━╮╭┻━┻╯╰┻━━┻╯╰┻━━┻━━┻╯╰┻━━┻━━┻━╯
╱╱╱╱╭━╯┃
╱╱╱╱╰━━╯""")

#variável #input - ler o teclado string (texto)
nome_categoria = input("Digite o nome da categoria:  ")
#print - mostrar na tela
print(nome_categoria)

print(type(nome_categoria))

os.system("pause") #pausa no sistema
os.system("cls") # limpamos a tela