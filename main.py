# Cronograma de estudo

# bibliotecas necessárias

import sqlite3
import time
from rich.console import Console

console = Console()

def mostrar_titulo():
    print("Cronograma de estudos - v0.1\n")
    
# 1 Passo: Criar um banco de dados local

print("Configurando...\n")
time.sleep(1)
print("\033c", end="")
db = sqlite3.connect("meu_cronograma.db")

db.execute("CREATE TABLE IF NOT EXISTS Cronograma_de_estudos (Matéria TEXT, Assunto TEXT, Tempo_total REAL)")

console.print("[green]>>> Configuração feita com sucesso.[/green]\n")
time.sleep(1)

print("\033c", end="")

while True:
    
    # 2 Passo: Criar o menu principal 
    
    mostrar_titulo()
    print("1. Meu cronograma\n2. Cadastrar\n3. Sair\n")
    print("\n")

    escolha = input(">>> ")
    print("\n")
    
    # 3 Passo: Criar uma área para visualizar matérias cadastradas
    
    if escolha == "1":
        print("\033c", end="")
        while True:
            print("Carregando... Aguarde!\n")
            time.sleep(1)            
            print("\033c", end="")
            
            print(db.execute("SELECT * FROM Cronograma_de_estudos").fetchall())
            print("\n")
            
            print("Dica: digite 'q' para sair.")
            escolha_2 = input(">>> ")
            
            if escolha_2 == "q":
                print("\033c", end="")
                break
                
    # 4 Passo: Criar uma área para cadastrar estudos
    
    elif escolha == "2":
        print("\033c", end="")
        materia = input("Digite uma matéria: ")
        assunto = input("Digite um assunto: ")
        tempo_total = input("Digite o tempo total: ")
        print("\n")

         
        db.execute("INSERT INTO Cronograma_de_estudos VALUES (?, ?, ?)",(materia, assunto, tempo_total + "min"))
        db.commit()
        console.print("[green]>>> Cadastrado com sucesso.[/green]\n")
        time.sleep(1)        
        print("\033c", end="")
        
    elif escolha == "3":
        print("\033c", end="")
        break
        
    else:
        console.print("[red] Comando não definido.[/red]\n")

db.close()
