from tkinter import *
from tkinter import messagebox

def opslaan():
    naam = ingavenaam.get()
    achternaam = ingavefamilie.get()
    studentennummer = ingavenummer.get()
    geslachtt=geslacht.get()

    if naam == "" or achternaam == "" or studentennummer == "" :
        messagebox.showerror("Fout", "Vul alle velden in")
        return

    antwoord = messagebox.askyesno(
        "Bevestiging",
        "Zijn alle gegevens juist ingevuld?"
    )

    if antwoord:
        with open("leerlingenfiche.txt", "a" ) as file:
            file.write(naam + " " +achternaam + " " +studentennummer +" "+geslachtt +"\n")
        messagebox.showinfo(
            "Succesvol",
            "Gegevens werden succesvol verstuurd"
        )

        ingavenaam.delete(0, END)
        ingavefamilie.delete(0, END)
        ingavenummer.delete(0, END)
root = Tk()
root.title("aanmaken leerlingenfiches")
root.geometry("500x400")


Label(root, text="voornaam").grid(row=0, column=0, padx=5, pady=5)
ingavenaam = Entry(root)
ingavenaam.grid(row=0, column=1, padx=5, pady=5,columnspan=3)

Label(root, text="familienaam").grid(row=1, column=0, padx=5, pady=5)
ingavefamilie = Entry(root)
ingavefamilie.grid(row=1, column=1, padx=5, pady=5,columnspan=3)

Label(root, text='studentennummer').grid(row=2, column=0, padx=5, pady=5)
ingavenummer = Entry(root)
ingavenummer.grid(row=2, column=1, padx=5, pady=5,columnspan=3)



Label(root, text="geslacht").grid(row=3, column=0, padx=5, pady=5)
geslacht = StringVar()

Radiobutton(root,
            text="M",
            variable=geslacht,
            value="M").grid(row=3, column=1)

Radiobutton(root,
            text="V",
            variable=geslacht,
            value="V").grid(row=3, column=2)

Button(root,text='opslaan',command=opslaan).grid(row=4,column=1,columnspan=3)

root.mainloop()