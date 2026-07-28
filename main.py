import os
from time import sleep

def ascii():
    print("""                        .odbo.
                    .od88888888bo.   
                .od8888888888888888bo.
            .od888888888888888888888888bo.
         od88888888888888888888888888888888bo
           `~888888888888888888888888888888~'
              `~888888888888888888888888~'|
                 `~888888888888888888~'   |
                   |`~888888888888~'|     |
                   \   `~888888~'   /     A
                    `-_   `~~'   _-'      H
                       `--____--'                 
 """)

def cleanTerminal():
    os.system('cls' if os.name == 'nt' else 'clear')


def lerNome():
    erro = ""

    while True:  
        cleanTerminal()
        ascii()

        nome = input(
            f"{erro}"
            "nome do aluno:\n"
            "> "
        ).strip()

        if nome:
            return nome

        erro = "entrada inválida. tente novamente.\n"


def lerNota(nome, numero):
    erro = ""

    while True:
        cleanTerminal()
        ascii()

        try:
            nota = float(input(
                f"{erro}"
                f"> {nome}\n"
                f"{numero}ª nota:\n"
                "> "
            ))

            if 0 <= nota <= 10:
                return nota

        except ValueError:
            pass

        erro = "nota inválida. digite um valor entre 0 e 10.\n"   

def mostrarBoletim(boletim):
    cleanTerminal()
    ascii()

    print("┌──────────────────────────────────────────────────────┐")
    print(f"│{'* * *               BOLETIM               * * *':^54}│")
    print("├────┬────────────────────────┬────────────────────────┤")
    print("│ Nº │ ALUNO                  │ MÉDIA                  │")
    print("├────┼────────────────────────┼────────────────────────┤")

    for i, aluno in enumerate(boletim):
        print(
            f"│ {i:<2} │ "
            f"{aluno['nome']:<22} │ "
            f"{aluno['media']:<22.1f} │"
        )

    print("└────┴────────────────────────┴────────────────────────┘")


def linha(campo, valor):
    print(f"│ {campo} {'.' * (50 - len(campo) - len(str(valor)))} {valor:>} │")


def mostrarFicha(aluno):
    cleanTerminal()
    ascii()

    print("┌──────────────────────────────────────────────────────┐")
    print(f"│{'* *              FICHA DO ALUNO              * *':^54}│")
    print("├──────────────────────────────────────────────────────┤")

    linha("NOME", aluno["nome"])
    linha("NOTA 1", f"{aluno['notas'][0]:.1f}")
    linha("NOTA 2", f"{aluno['notas'][1]:.1f}")
    linha("MÉDIA", f"{aluno['media']:.1f}")

    print("└──────────────────────────────────────────────────────┘")


def Boletim():
    boletim = []

    while True:       
        nome = lerNome()
        nota1 = lerNota(nome, 1)
        nota2 = lerNota(nome, 2)

        media = (nota1 + nota2) / 2

        nome.upper()

        boletim.append({
            "nome": nome.upper(),
            "notas": [nota1, nota2],
            "media": media
        })

        cleanTerminal()
        ascii()

        msg = ""

        while True:
        
            opcao = input(
                f"{msg}"
                "aluno cadastrado com sucesso.\n"
                "deseja cadastrar outro? [S/N]\n"
                "> "
            ).strip().lower()

            if opcao in ("s", "n"):
                break

            msg = "entrada inválida.\n"   
            cleanTerminal()
            ascii()      

        if opcao == "n":
            break

    msg = ""

    while True:
        mostrarBoletim(boletim) 

        try:
            indice = int(input(
                f"\n{msg}"
                "mostrar notas de qual aluno?\n"
                "[-1] encerrar\n"
                "> "
            ))

        except ValueError:
            msg = "entrada inválida.\n"
            continue

        if indice == -1:
            cleanTerminal()
            ascii()
            print("\nfinalizando programa...")
            sleep(1.5)
            cleanTerminal()
            break

        if 0 <= indice < len(boletim):
            mostrarFicha(boletim[indice])
            input("\naperte ENTER para voltar ao boletim...")
            msg = ""
        else:
            msg = "aluno inexistente.\n"

Boletim()