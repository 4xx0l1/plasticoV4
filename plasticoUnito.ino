/**
 * @brief Permette di verificare il passaggio di una determinata porzione di tempo senza fermare il programma.
 * @warning Attualmente non utilizzabile.
 */
class CTimer 
{
  private:
    long startTime;
    bool attivo;
  public:
    CTimer();
  	void start();
	void stop();
  	void reset();
  	bool timePass(int millisecondi);
};

CTimer::CTimer()
{
  if (attivo == NULL)
  attivo = false;
}

void CTimer::start()
{
  if (!attivo)
  	startTime = millis();
  attivo = true;
}

void CTimer::stop()
{
  attivo = false;
}

void CTimer::reset()
{
  stop();
  start();
}

bool CTimer::timePass(int millisecondi)
{
  bool ris = false;
  
  if (attivo && millis() - startTime >= millisecondi)
  {
  	ris = true;
  }
  
  return ris;
}

/**
 * @file plasticoUnito.ino
 * @brief Programma che permette la gestione di lampioni e semafori in un plastico.
 * @author Gabriele Ciceri, Matteo Bodini, Mattia Valsecchi, Thomas Busnelli, Lorenzo Buzzi, Andrea Pozzoli
 * @date 2025-12-10
 * @version 1.1
 */

#define slum A0 /**< Associazione fotoresistore pin A0. */
#define led 12 /**< Associazione led pin 12. */
const int ledRosso1 = 3;
const int ledGiallo1 = 4;
const int ledVerde1 = 5;

const int ledRosso2 = 6;
const int ledGiallo2 = 7;
const int ledVerde2 = 8;

const int ledRosso3 = 9;
const int ledGiallo3 = 10;
const int ledVerde3 = 11;
String messaggio="l2400";/**< Valore letto dalla seriale, il primo carattere indica se è riferito ai semafori o ai lampioni(l,s). */
String messaggioLampioni = "2400";/**< Messaggio di default dei lampioni: controllo automatico con soglia impostata a 400. */
String messaggioSemafori = "12000";/**< Messaggio di default dei semaforo: tempo di attesa di 2000 millisecondi. */
int soglia;/**< Soglia sotto la quae il led deve accendersi. */
String temp;/**< Memorizza il messaggio per evitare errori nel ritorno di stato dei lampioni. */
int tempo;
int semaforo1 = 0;
int semaforo2 = 0;
int semaforo3 = 0;
#define sole 13//per versione sole 
long startTime = millis();
CTimer t1 = CTimer();
CTimer t2 = CTimer();
CTimer t3 = CTimer();
CTimer t4 = CTimer();
CTimer t5 = CTimer();
CTimer t6 = CTimer();

void lampioni(String messaggioLampioni);
void semafori(String messaggioSemafori);

/**
 * @brief Funzione che inizializza il programma di arduino.
 */
void setup()
{
Serial.begin(115200);//velocità della seriale
Serial.setTimeout(1);
pinMode(led, OUTPUT);
pinMode(slum, INPUT);
//pinMode(sole, OUTPUT);
  pinMode(ledRosso1, OUTPUT);
  pinMode(ledGiallo1, OUTPUT);
  pinMode(ledVerde1, OUTPUT);

  pinMode(ledRosso2, OUTPUT);
  pinMode(ledGiallo2, OUTPUT);
  pinMode(ledVerde2, OUTPUT);

  pinMode(ledRosso3, OUTPUT);
  pinMode(ledGiallo3, OUTPUT);
  pinMode(ledVerde3, OUTPUT);

  pinMode(sole, OUTPUT);
}

/**
 * @brief Funzione nella quale viene eseguito il loop del programma. <br>
 */
void loop()
{
//int valSole = 120;//per versione sole
//analogWrite(sole, valSole);//per versione sole

temp = messaggio.substring(1, messaggio.length());//salva il messaggio precedente per stamparlo quando il messaggio sarà 3
if (Serial.available())//controlla se ci sono dei dati nella seriale
  messaggio=Serial.readString();//legge la seriale e memorizza il dato nella variabile messaggio

//Serial.println(messaggio);

char seleziona = messaggio[0];
if(seleziona == 'l')
{
  messaggioLampioni = messaggio.substring(1, messaggio.length());
}
else if(seleziona == 's')
   messaggioSemafori = messaggio.substring(1, messaggio.length());

lampioni(messaggioLampioni);
semafori(messaggioSemafori);
}

/**
 * @brief Funzione che si occupa della gestione dei lampioni.
 * @param messaggioLampioni -> String
 */
void lampioni(String messaggioLampioni)
{
//se il primo valore della stringa messaggio vale 0 allora...
if(messaggioLampioni[0] == '0')
{
digitalWrite(led,LOW);//spegne il led
}
//se il primo valore della stringa messaggio vale 1 allora...
else if(messaggioLampioni[0] == '1')
{
digitalWrite(led,HIGH);//accende il led
}
//se il primo valore della stringa messaggio vale 2 allora attiva il controllo automatico
else if(messaggioLampioni[0] == '2')
{
  //in questo caso il messaggio sarà composto da più numeri, il primo ([0]) indica la gestione automatizzata dei lampioni
  //dal secondo carattere ([1]) al carattere precedete al terminatore viene indicata la soglia(il valore di luminosità sotto il quale i lampioni si devono accendere)
  soglia=(messaggioLampioni.substring(1,messaggioLampioni.length())).toInt();//assegnazione della soglia
  
  int sens=analogRead(slum);//lettura del valore della luminosità(fotoresistore)
  //Serial.println(slum);
  //Serial.println(sens);//utile per debug
  if(sens>soglia)//se la luminosità è maggiore della soglia...
  {
  digitalWrite(led,LOW);//spegni o mantieni spento il led
  }
  else//altrimenti...
  {
  sens = map(sens, 0, 700, 0, 255);//mappa la sensibilità ad un valore tra 0 e 255 //resistenza utilizzata 1k ohm
  int correctVal= constrain(sens, 0, 255);//garantisce che il valore rimanga all'interno dell'intervallo 0 - 255 [0;255]
  correctVal = 255 - correctVal;//+ è alta la luminosità < sarà il valore di luminosità del led 
  analogWrite(led, correctVal);//accende il led con la luminosità calcolata(rapporto con la luminosità esterna)
  }
}
//se il primo valore dellla stringa messaggio vale 3 allora stampa lo stato dei lampioni(spenti, accesi, automatici)
else if(messaggioLampioni[0] == '3')
{
  Serial.println(temp);//stampa lo stato
  messaggio = "l" + temp;//associa di nuovo il messaggio precedente(se verrà richiesto nuovamente lo stato non restiituirà '3' ma lo stato corretto(spenti, accesi, automatici))
}

else if(messaggioLampioni[0] == '4')
{
  int val=(messaggioLampioni.substring(1,messaggioLampioni.length())).toInt();
  analogWrite(sole, val);
  messaggio = "l" + temp;
}
}

/**
 * @brief Funzione che si occupa della gestione dei semafori.
 * @warning Attualmente non funzionante.
 * @param messaggioSemafori -> String
 */
void semafori(String messaggioSemafori)
{
  if (messaggioSemafori[0] == '1')
  {
    String num = messaggioSemafori.substring(1);
    int t = num.toInt();
      if (t > 0) 
      {
        tempo = t; // se in millisecondi
        //Serial.println("OK tempo: " + String(tempo)+" ms");
      } 
      messaggio = "s0"; //reset messaggio
  }
  else if (messaggioSemafori[0] == '2')
  {
    Serial.println(String(semaforo1) + String(semaforo2) + String(semaforo3));
    messaggio = "s0";
  }

  
  t1.start();
  if (!t1.timePass(tempo))
  {
    digitalWrite(ledVerde1, HIGH);
    semaforo1 = 1;
    digitalWrite(ledRosso2, HIGH);
    semaforo2 = 3;
    digitalWrite(ledRosso3, HIGH);
    semaforo3 = 3;
  }
  else if (t1.timePass(tempo))
  {
    t2.start();
    digitalWrite(ledVerde1, LOW);
    digitalWrite(ledGiallo1, HIGH);
    semaforo1 = 2;
    if (t2.timePass(tempo))
    {
      t3.start();
      digitalWrite(ledGiallo1, LOW);
      digitalWrite(ledRosso1, HIGH);
      semaforo1 = 3;
      digitalWrite(ledRosso2, LOW);
  	  digitalWrite(ledVerde2, HIGH);
      semaforo2 = 1;
      if (t3.timePass(tempo))
      {
        t4.start();
        digitalWrite(ledVerde2, LOW);
        digitalWrite(ledGiallo2, HIGH);
        semaforo2 = 2;
        if (t4.timePass(tempo))
        {
          t5.start();
          digitalWrite(ledRosso3, LOW);
          digitalWrite(ledVerde3, HIGH);
          semaforo3 = 1;
          digitalWrite(ledGiallo2, LOW);
          digitalWrite(ledRosso2, HIGH);
          semaforo2 = 3;
          if (t5.timePass(tempo))
          {
            t6.start();
            digitalWrite(ledRosso3, LOW);
            digitalWrite(ledGiallo3, HIGH);
            semaforo3 = 2;
            digitalWrite(ledVerde3, LOW);
            if (t6.timePass(tempo))
            {
              t1.reset();
              t2.stop();
              t3.stop();
              t4.stop();
              t5.stop();
              t6.stop();
              digitalWrite(ledRosso1, LOW);
              digitalWrite(ledGiallo3, LOW);
            }
            
          }
        }
        
      }
    }
  }
}


