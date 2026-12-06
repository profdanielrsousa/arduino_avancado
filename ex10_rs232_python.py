# DÉCIMO EXEMPLO (COMUNICAÇÃO SERIAL RS-232 E PYTHON)
# DANIEL RODRIGUES DE SOUSA 15/03/2024
# REFERÊNCIA: https://github.com/WaveShapePlay/Arduino_RealTimePlot/tree/master

import time                               # Importa a biblioteca para controle de atrasos temporais
import serial                             # Importa a biblioteca PySerial para comunicação pela porta serial RS-232
import matplotlib.pyplot as plt           # Importa o módulo pyplot do Matplotlib para geração de gráficos
import matplotlib.animation as animation  # Importa o módulo de animação para atualização dinâmica de gráficos

def animate(i, dataList, ser):            # Solicita nova leitura ao Arduino e atualiza o quadro do gráfico
    ser.write(b'g')                       # Transmite o byte 'g' para solicitar um ponto de dados ao Arduino
    arduinoData_string = ser.readline().decode('ascii')  # Lê a linha recebida da serial e decodifica como texto ASCII

    try:
        arduinoData_float = float(arduinoData_string)    # Converte a string recebida para ponto flutuante (float)
        dataList.append(arduinoData_float)               # Adiciona o novo valor convertido ao final da lista de pontos
    except:                               # Ignora a amostra caso ocorra falha de leitura ou conversão numérica
        pass

    dataList = dataList[-50:]             # Mantém apenas as últimas 50 amostras na janela deslizante do gráfico
    
    ax.clear()                            # Limpa o quadro anterior dos eixos antes da nova plotagem
    ax.plot(dataList)                     # Traça a curva com os pontos armazenados na lista
    
    ax.set_ylim([0, 1200])                # Fixa os limites do eixo vertical (Y) entre 0 e 1200
    ax.set_title("Dados do Arduino (RS-232)")  # Define o título superior da figura
    ax.set_ylabel("Valor")                # Define o rótulo do eixo vertical (Y)

dataList = []                             # Inicializa a lista vazia para armazenamento das amostras recebidas
                                                        
fig = plt.figure()                        # Cria a janela principal de plotagem do Matplotlib
ax  = fig.add_subplot(111)                # Adiciona uma grade única de eixos (1 linha, 1 coluna, índice 1)

ser = serial.Serial("COM3", 9600)         # Abre a comunicação serial RS-232 na porta COM3 com taxa de 9600 bps
time.sleep(2)                             # Aguarda 2 segundos para reinicialização e estabilização do Arduino

# Configura a animação do Matplotlib para atualizar o gráfico em tempo real a cada 50 ms
ani = animation.FuncAnimation(fig, animate, frames=100, fargs=(dataList, ser), interval=50) 

plt.show()                                # Exibe a janela gráfica e mantém o loop ativo até o fechamento
ser.close()                               # Encerra a conexão serial após o fechamento da janela do gráfico