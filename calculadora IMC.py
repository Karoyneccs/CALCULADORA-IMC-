import tkinter as tk

# Funcao que calcula o IMC
def calcular():
    altura = float(campo_altura.get())
    peso = float(campo_peso.get())

    altura_m = altura / 100        # converte cm para metros
    imc = peso / (altura_m ** 2)   # formula do IMC

    resultado["text"] = f"IMC: {imc:.2f}"

# Criando a janela
janela = tk.Tk()
janela.title("Calculo de IMC")

# Nome
tk.Label(janela, text="Nome:").grid(row=0, column=0)
campo_nome = tk.Entry(janela)
campo_nome.grid(row=0, column=1)

# Endereço
tk.Label(janela, text="Endereço:").grid(row=1, column=0)
campo_endereco = tk.Entry(janela)
campo_endereco.grid(row=1, column=1)

# Altura
tk.Label(janela, text="Altura (cm):").grid(row=2, column=0)
campo_altura = tk.Entry(janela)
campo_altura.grid(row=2, column=1)

# Peso
tk.Label(janela, text="Peso (kg):").grid(row=3, column=0)
campo_peso = tk.Entry(janela)
campo_peso.grid(row=3, column=1)

# Botão calcular
botao = tk.Button(janela, text="Calcular IMC", command=calcular)
botao.grid(row=4, column=0, columnspan=2)

# Resultado
resultado = tk.Label(janela, text="IMC aparecera aqui")
resultado.grid(row=5, column=0, columnspan=2)

# Iniciar programa
janela.mainloop()
