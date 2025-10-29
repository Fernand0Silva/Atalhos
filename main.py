import pyautogui
import keyboard
import time

def tarefa():
    time.sleep(1)
    pyautogui.press("win")
    time.sleep(0.5)
    pyautogui.write("Bloco de Notas")
    time.sleep(0.5)
    pyautogui.press("enter")

keyboard.add_hotkey("ctrl+alt+a", tarefa)

print("Pressione o crtl + alt + a para abrir o bloco de notas e pressione o esc para encerrar")
keyboard.wait("esc")

