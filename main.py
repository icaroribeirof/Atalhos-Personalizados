import pyautogui    # Biblioteca que permite controlar o computador
import keyboard     # Biblioteca que permite associar atalho à alguma tecla do teclado
import time         # Biblioteca para adicionar um intervalo de tempo

# Função
def tarefa():
    #Informa o início da automação
    print("Automação iniciada!")

    # Adiciona um intervalo
    time.sleep(1)

    # Abre o navegador
    pyautogui.press("win")
    time.sleep(0.5)
    pyautogui.write("chrome")
    pyautogui.press("enter")
    time.sleep(1)

    # Entra no Google Meet
    pyautogui.write("https://meet.google.com")
    pyautogui.press("enter")
    time.sleep(3)

    # Entra na sala de reunião


# Associa a tarefa a uma combinação de teclas
keyboard.add_hotkey("ctrl+alt+a", tarefa)

# Encerra a automação
keyboard.wait("esc")