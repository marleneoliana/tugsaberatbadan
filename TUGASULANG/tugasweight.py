#HEADER
print(f"── ⟢・⸝⸝ FIND YOUR IDEAL WEIGHT ── ⟢ ・⸝⸝")
print(f"•······•••○FILL THE FORM BELLOW○•••······•")

#VARIABLE
Nama    =     input(" Full Name          : ")
Height  = int(input(" Height(cm)         : "))
Weight  = int(input(" Current weight(kg) : "))

#PROCESS
Weight1         = (Height - 100)
Weight2         = Weight1 - (10%Weight1)

#OUTPUT
print(f"------------------------------------------------------------------------------------------------------------------")
print(f"Hello {Nama}, thank you for using our service")
print(f"currently your weight is {Weight}kg, with height {Height} cm")
print(f"According to the calculation your ideal weight is {Weight2}")

#PLUSS
print("Let's see if you're current weight is ideal-----------------------------------------------------------------------")
if Weight > Weight2 :
    print("You're overweight TnT")
elif Weight < Weight2 :
    print("You're underweight TnT")
else:
    print("You're Just right with your current height!!! >U<")

print(f"----------------------------------------------------------------------------------------------------------------")