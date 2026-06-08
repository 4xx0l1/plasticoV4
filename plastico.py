import tkinter as tk
from tkinter import ttk
import serial
import time
import os
from tkinter import messagebox
from PIL import Image, ImageTk

"""!
@file plastico.py
@brief gestione impianto stradale con arduino file di python che coordina e controlla le funzioni di arduino.
@authors Matteo Azzoli
@details questo progetto riguarda la gestione di una strada in miniatura automatizzata con arduino.
@note Assicurarsi che la porta COM5 sia corretta per il proprio sistema.
@note Richiede le librerie: pyserial, tkinter, Pillow.
@version 4.0
@date Dicembre 2025
"""

# ---------------- SERIAL SETUP ----------------
arduino = serial.Serial(port="COM5", baudrate=115200, timeout=1)
    
def comunica_arduino():
    """!
    @brief questa funzione serve per ricevere dati da arduino tramite la porta seriale in comune 115200.
    @return ritorna i dati ricevuti da arduino se la comunicazione è andata a buon fine, altrimenti ritorna un messaggio di errore.
    """

    try:
        arduino.reset_input_buffer()
        time.sleep(0.1)
        data = arduino.readline().decode().strip()
        return data
    except Exception as e:
        print(f"Errore: {e}")
        return None

def trasforma_codice_in_stringa(valore):
    """!
    @brief questa funzione trasforma i numeri ricevuti da arduino in stringhe comprensibili. (1=verde,2=giallo,3=rosso)
    @param valore, stringa ricevuta da arduino contenente i valori dei semafori.
    @return ritorna una stringa con lo stato di ogni semaforo. 
    """ 

    ris=""
    i=0
    for i in range(3):
        a = ""
        if valore[i] == "1":
            a = "verde"
        elif valore[i] == "2":
            a = "giallo"
        elif valore[i] == "3":
            a = "rosso"
        ris=ris +(f"Stato semaforo {i + 1}: {a}\n")
    return ris

def comunica_semaforo(valore):
    """!
    @brief questa funzione serve per far comunicare il file python con arduino, gestendo i semafori.
    @param valore, valore inviato ad arduino tramite la porta seriale in comune 115200.
    @return in base a come è andata la comunicazione ritorna un dato se è andata a buon fine se no ritorna un messaggio di errore.
    """

    try:
        arduino.reset_input_buffer()
        arduino.write(bytes("s"+valore, "utf-8"))
        time.sleep(0.1)
        data = arduino.readline().decode().strip()
        if data:
            val=trasforma_codice_in_stringa(data)
            print(val)
            labelRiusltato.config(text=val)
            labelRiusltato.grid(row=3,column=1)
            return data
    except Exception as e:
        return(f"Errore: {e}")

def comunica_lampione(x):
    """!
    @brief questa funzione serve per far comunicare il file python con arduino, gestendo i lampioni.
    @param x, valore inviato ad arduino tramite la porta seriale in comune 115200.
    @return in base a come è andata la comunicazione ritorna un dato se è andata a buon fine se no ritorna un messaggio di errore.
    """

    try:
        arduino.reset_input_buffer()
        s = "l" + str(x)
        arduino.write(bytes(s, "utf-8"))
        time.sleep(0.05)
        data = arduino.readline().decode().strip()
        if data != "":
            labelRiusltato.config(text=data)
            labelRiusltato.grid(row=3,column=1)
            return data
    except Exception as e:
        return f"Errore comunicazione lampione: {e}"
    
# ---------------- FUNZIONI GUI ----------------
def mostraSemafori():
    """!
    @brief Mostra il menu per la gestione dei semafori.
    @details Configura la finestra e i widget per le operazioni sui semafori.
    """

    window.geometry("440x300")  # Geometria della finestra per menu semafori
    cmbBox.set("")  # indice -1
    cmbBox["values"] = ["stato", "setta tempo"]
    cmbBox.grid(column=1, row=2)  # Posizione originale della combobox
    labelAzione.grid(column=0, row=2, padx=10, pady=25)
    
    # Aggiorna comando pulsante per semafori
    buttonSeleziona.config(command=action_semafori)
    buttonSeleziona.grid(column=2, row=2, padx=10, pady=10)

def action_semafori():
    """!
    @brief Gestisce l'azione scelta nella sezione semafori.
    @details Mostra i widget appropriati in base alla selezione dell'utente.
    """

    scelta = cmbBox.get()
    labelAzione.grid(column=0, row=2, padx=10, pady=25)
    buttonSeleziona.grid(column=2, row=2, padx=10, pady=10)
    
    if scelta == "stato":
        buttonInvia.config(text="ricevi", command=lambda: comunica_semaforo("2"))
        buttonInvia.grid(column=3, row=2, padx=10, pady=10)
    elif scelta == "setta tempo":
        textBox.grid(column=1, row=3)
        labelTempo.grid(column=0, row=3, padx=10, pady=10)
        buttonInvia.config(command=lambda: comunica_semaforo(textBox.get()), text="invia")
        buttonInvia.grid(column=2, row=3, padx=10, pady=10)
    else:
        messagebox.showerror("Errore", "Scegliere un'opzione")

def mostraLampioni():
    """!
    @brief Mostra il menu per la gestione dei lampioni.
    @details Configura la finestra e i widget per le operazioni sui lampioni.
    """

    window.geometry("445x300")
    cmb_lampioni.set("")  # indice -1
    cmb_lampioni.grid(column=1, row=2)
    labelAzione.grid(column=0, row=2, padx=10, pady=25)
    
    # Aggiorna comando pulsante per lampioni
    buttonSeleziona.config(command=action_lampioni)
    buttonSeleziona.grid(column=2, row=2, padx=10, pady=10)

def action_lampioni():
    """!
    @brief Gestisce l'azione scelta nella sezione lampioni.
    @details Mostra i widget appropriati in base alla selezione dell'utente.
    """

    scelta = cmb_lampioni.get()  # ora prende il valore corretto
    labelAzione.grid(column=0, row=2, padx=10, pady=25)
    buttonSeleziona.grid(column=2, row=2, padx=10, pady=10)
    
    if scelta == "Spegni":
        buttonInvia.config(command=lambda: comunica_lampione(0), text="invia")
        buttonInvia.grid(column=3, row=2, padx=10, pady=10)
    elif scelta == "Accendi":
        buttonInvia.config(command=lambda: comunica_lampione(1), text="invia")
        buttonInvia.grid(column=3, row=2, padx=10, pady=10)
    elif scelta == "Automatici":
        labelTempo.config(text="imposta valore (0-700)")
        labelTempo.grid(row=3, column=0)
        textBox.grid(row = 3, column= 1)
        buttonInvia.config(command=lambda: comunica_lampione("2"+str(textBox.get())), text="invia")
        buttonInvia.grid(column=2, row=3, padx=10, pady=10)
    elif scelta == "Stato":
        buttonInvia.config(command=lambda: comunica_lampione(3), text="ricevi")
        buttonInvia.grid(column=3, row=2, padx=10, pady=10)
    elif scelta == "Imposta Sole":
        labelTempo.config(text="imposta valore sole (0-255)")
        labelTempo.grid(row=3, column=0)
        textBox.grid(row = 3, column= 1)
        buttonInvia.config(command=lambda: comunica_lampione("4"+str(textBox.get())), text="invia")
        buttonInvia.grid(column=2, row=3, padx=10, pady=10)


def reset_gui_widgets():
    """!
    @brief Resetta la GUI nascondendo tutti i widget dinamici e ripristinando le impostazioni iniziali.
    """

    window.geometry("320x180")  # Dimensione iniziale finestra
    for widget in [labelAzione, textBox, labelTempo, buttonSeleziona, buttonInvia, labelRiusltato]:
        widget.grid_remove()
    
    cmbBox.grid_remove()
    cmbBox.set("")  # Azzera selezione combobox
    cmb_lampioni.grid_remove()
    cmb_lampioni.set("")  # Azzera selezione combobox lampioni
    textBox.delete(0, tk.END)  # Azzera contenuto Entry

# ---------------- SETUP GUI ----------------
window = tk.Tk()
window.title("Gestione impianto")
window.geometry("320x180")  # Dimensione iniziale finestra
window.resizable(True, True)

# Combobox principale (inizialmente nascosta)
cmbBox = ttk.Combobox(window, width=27, state="readonly")
cmbBox.grid_remove()

# Combobox per lampioni
cmb_lampioni = ttk.Combobox(window, width=27, state="readonly")
cmb_lampioni["values"] = ["Spegni", "Accendi", "Automatici", "Stato","Imposta Sole"]
cmb_lampioni.grid_remove()  # inizialmente nascosta

# Widget dinamici (creati all'inizio e poi mostrati/nascosti)
labelAzione = ttk.Label(window, name="labelAzione", text="Seleziona Azione", font=("Times New Roman", 10))
labelAzione.grid_remove()

labelTempo = ttk.Label(window, name="labelTempo", text="setta tempo:", font=("Times New Roman", 10))
labelTempo.grid_remove()

labelRiusltato = ttk.Label(window, name="labelRisultato", text="", font=("Times New Roman", 10))
labelRiusltato.grid_remove()

buttonSeleziona = ttk.Button(window, name="buttonSeleziona", text="Seleziona", command=action_semafori)
buttonSeleziona.grid_remove()

buttonInvia = ttk.Button(window, name="buttonInvia", text="Invia")
buttonInvia.grid_remove()

textBox = ttk.Entry(window, name="textBox")
textBox.grid_remove()

# ---------------- IMMAGINI ----------------
immagineSem = Image.open(os.path.join(os.path.dirname(__file__), "sem.jpg")).resize((60, 100))
foto_sem = ImageTk.PhotoImage(immagineSem)
label_sem = ttk.Label(window, image=foto_sem)
label_sem.image = foto_sem 
label_sem.grid(column=0, row=0, padx=10, pady=10)

immagineLam = Image.open(os.path.join(os.path.dirname(__file__), "lam.png")).resize((100, 100))
foto_lam = ImageTk.PhotoImage(immagineLam)
label_lam = ttk.Label(window, image=foto_lam)
label_lam.image = foto_lam
label_lam.grid(column=1, row=0, padx=10, pady=10)

# ---------------- MENU PRINCIPALE ----------------
ttk.Button(window, text="Semafori", command=mostraSemafori).grid(column=0, row=1, padx=10, pady=10)
ttk.Button(window, text="Lampioni", command=mostraLampioni).grid(column=1, row=1, padx=10, pady=10)
ttk.Button(window, text="Reset", command=reset_gui_widgets).grid(column=2, row=1, padx=10, pady=10)

window.mainloop()
