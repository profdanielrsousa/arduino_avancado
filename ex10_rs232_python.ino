/* DÉCIMO EXEMPLO (COMUNICAÇÃO SERIAL RS-232 E PYTHON)
   DANIEL RODRIGUES DE SOUSA 15/03/2024
   REFERÊNCIA: https://github.com/WaveShapePlay/Arduino_RealTimePlot/tree/master */

#define POT A0  // Define o pino analógico A0 conectado ao potenciômetro

int  dado = 0;  // Armazena o valor digital convertido pelo canal analógico A0 (0 a 1023)
char caractere; // Armazena o caractere de solicitação recebido pela porta serial

void setup()
{
  Serial.begin(9600);           // Inicializa a comunicação serial RS-232/UART com taxa de 9600 bps
}

void loop()
{
  if(Serial.available() > 0)    // Verifica se há bytes disponíveis no buffer de recepção serial
  { 
    caractere = Serial.read();  // Lê o próximo caractere recebido pela interface serial
    if(caractere == 'g')        // Verifica se o caractere recebido corresponde ao comando 'g'
    {
      dado = analogRead(POT);   // Realiza a leitura analógica no pino A0 (POT)
      Serial.println(dado);     // Transmite o valor lido seguido de quebra de linha pela porta serial
    }
  }
}