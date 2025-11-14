import pyautogui
import time # verificar em determinado momento, precise esperar por alugns segundos.

# pyautogui.PAUSE = 1 -> da uma pausa a cada comando, colocar antes de iniciar o programa
# pyautougui.press() -> aperta 1 tecla
# pyautogui.click -> clicar com o mouse
# pyautogui.write -> escever um texto
# pyautogui.hotkey("ctrl", "c")

pyautogui.PAUSE = 1
# FAZER TODO O PASSA A PASSO
# abriria o meu navegador (Chrome)
# entrar no site (hashtagtreinamentos.com/curso-python)
# preencher o formulário
# enviar o formulário

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write("hashtagtreinamentos.com/curso-python")
pyautogui.press("enter")
time.sleep(5) # espera carregar, depois executa comando
pyautogui.click(x=422, y=827) # posição do teclado
pyautogui.write("Laecio")
pyautogui.press("tab")
pyautogui.write("lj@gmail.com")
pyautogui.press("tab")
pyautogui.write("6199999999")
pyautogui.press("tab")
pyautogui.press("enter")