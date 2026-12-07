from PyQt5.uic import *
from PyQt5.QtWidgets import *
from numpy import array
M1=array([[str()]*30]*30)
M2=array([[str()]*30]*30)
T1=array([str()]*30)
T2=array([str()]*30)
def afficher():
    r1=win.r1.isChecked()
    r2=win.r2.isChecked()
    if (r1==False and r2==False) :
        QMessageBox.critical(win,"erreur","Veuillez choisir le fichier a afficher")
    elif (r1) :
        f=open("source.txt","r")
        ch=f.readline().rstrip()
        while (ch!="") :
            win.lw.addItem(ch)
            ch=f.readline().rstrip()
        f.close()
    elif (r2):
        ft=open("resultat.txt","r")
        ch=ft.readline().rstrip()
        while (ch!="") :
            win.lw.addItem(ch)
            ch=ft.readline().rstrip()
        ft.close()
 
    
def cryptage():
    c1=win.c1.text()
    c2=win.c2.text()
    if (c1.isdecimal()==False or len(c1)<2 or len(c1)>8):
        QMessageBox.critical(win,"erreur","chaque cle doit contenir entre 2 et 8 chiffres")
    elif (c2.isdecimal()==False or len(c2)<2 or len(c2)>8):
        QMessageBox.critical(win,"erreur","chaque cle doit contenir entre 2 et 8 chiffres")
    elif (PGCD(len(c1),len(c2))!=1) :
        QMessageBox.critical(win,"erreur","Les longuers des deux cles doivent etre deux entiers premiers entre eux")
    else :
        f=open("source.txt","r")
        ft=open("resultat.txt","a")
        ch=f.readline().rstrip()
        while (ch!=""):
            x=chiffrer(ch,c1,c2)
            ft.write(x+"\n")
            ch=f.readline().rstrip()
        ft.close()
        f.close()
        QMessageBox.information(win,"Succes","Le fichier a ete chiffre avec succes")
        
def chiffrer(ch,c1,c2) :
    for j in range (len(c1)) :
        M1[0,j]=c1[j]
    x=0
    i=len(ch)//len(c1)
    while (len(ch)<i*len(c1)) :
        ch=ch+" "
    remplir(M1,ch,i,len(c1))
    Tri(M1,i,len(c1))
    chf=""
    for j in range(len(c1)) :
        for h in range (i) :
            chf=chf+M1[h,j]
    l=etape2(chf,c2)
    return l

def etape2(ch,c2) :
    for j in range (len(c2)) :
        M2[0,j]=c2[j]
    x=0
    i=len(ch)//len(c2)
    while (len(ch)<i*len(c2)) :
        ch=ch+" "
    remplir(M2,ch,i,len(c2))
    Tri(M1,i,len(c2))
    chf=""
    for j in range(len(c2)) :
        for h in range (i) :
            chf=chf+M2[h,j]
    return chf
    
def Tri(M1,l,c):
    b=False
    while (b==False) :
        b=True
        for j in range (c) :
            if (M1[0,j]>M1[0,j+1]) :
                b=False
                Transfer(M1,l,j)
    
def Transfer(M1,l,c):
    for i in range (l) :
        T1[i]=M1[i,c]
        T2[i]=M1[i,c+1]
    for i in range (l):
        M1[i,c+1]=T1[i]
        M1[i,c]=T2[i]
    
def remplir(M1,ch,l,c) :
    k=0
    for i in range (1,l) :
        for j in range (c) :
            M1[i,j]=ch[k]
            k=k+1
    
        
    
        
        
def PGCD(a,b):
    if (b==0):
        return a
    else :
        return PGCD(b,a%b)
    
    

app = QApplication([])
win = loadUi ("C:/Users/ali/Desktop/25R/interface.ui")
win.show()
win.afficher.clicked.connect ( afficher)
win.chiffrer.clicked.connect ( cryptage )

app.exec_()