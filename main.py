
#Övning 1:

print("Hello world")
print("This program was made by Alborz")

#övning 3:

biljettpris = int (100)  # biljettpris
pengar_i_fickan = int (200)  # pengar på kontot
pengar_kvar= pengar_i_fickan - biljettpris # pengarna på kontot minus biljettpris
print("Belopp kvar efter betelat biljett= " + str (pengar_kvar) + " kronor" )
varje_person= pengar_kvar / 2   # pengar kvar delad mellan 2 personer
print("Varje person får" , varje_person, "kronor")

#Övning 4 1a + 1b:

saldo_kontot= int ( input("ange_saldo_på_kontot") )
biljettpriset= int ( input("ange_biljettpris") )
result= saldo_kontot - biljettpriset
print("Du kommer att ha =" + str (result) + "kronor kvar på saldot")

#Övning 4 2a:

jackans_pris= int (2000)
rea_procent= int (75.0) #motsvarar 75%
reapris= jackans_pris * rea_procent / 100
slut_pris= jackans_pris - reapris
print(f"Du kommer att få betala {slut_pris} kronor efter att reapriset har dragits av")

#Övning 4 2b:

valfri_procent= int (input ("skriv in valfri procentsats på rean:"))  #här ska man ange valfri procentsats
reapris= jackans_pris * valfri_procent / 100
priset= jackans_pris - reapris
print(f"Jackanspris kommer att vara {priset} kronor efter att reapriset har dragits av")










