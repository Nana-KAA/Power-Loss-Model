import matplotlib.pyplot as plt

#Note:
#The power delivery architectures:
#Conventioanl data-center power delivery, 48-54 V rack-level power delivery, An advanced architecture using high-efficiency GaN or SiC power conversion
#Will be abbreviated as: Conventional, 48-54, and GaN_SiC respectively


#Adjustable Values:

#Efficiencies
    #Enter four deciaml values for each list (ex: 0.97 = 97% Efficiency)
Efficiencies_Conventional = [0.95, 0.94, 0.92, 0.85]
Efficiencies_48_54 = [0.95, 0.97, 0.95, 0.90]
Efficiencies_GaN_SiC = [0.97, 0.98, 0.97, 0.95]; 

#Specific Chip Power
    #Enter Needed Chip Power
Chip_Power = 0.8


#Functions:

#Calculates total efficiency for a list of efficiencies
def Total_Efficiency(Efficiency_List):
    Total_E = 1
    for num in Efficiency_List:
        Total_E *= num
    return Total_E

#Calculates power loss at each stage of the chain
def Pow_Lost_Chain(Pow_In, T_Efficiency):
    Loss = []
    Pow_current = Pow_In
    for E in T_Efficiency:
        Loss.append(Pow_current * (1-E))
        Pow_current*= E            
    return Loss

#Calculates heat generated at each stage
#Units for Heat: BTU/hr
def Heat_Generated(Pow_Lost):
    return Pow_Lost * 3.412

#Calculates required input power for a desire chip power 
def Input_Pow(Chip_Pow, T_Efficiency):
    return Chip_Pow/T_Efficiency

#Conventional data-center power delivery
Total_E_Conventional = Total_Efficiency(Efficiencies_Conventional)
Input_Pow_Conventional = Input_Pow(Chip_Power, Total_E_Conventional)
Power_Loss_Conventional = Pow_Lost_Chain(Chip_Power, Efficiencies_Conventional)
Heat_Conventional = list(map(Heat_Generated, Power_Loss_Conventional))

#48-54 V rack-level power delivery
Total_E_48_54 = Total_Efficiency(Efficiencies_48_54)
Input_Pow_48_54 = Input_Pow(Chip_Power, Total_E_48_54)
Power_Loss_48_54 = Pow_Lost_Chain(Chip_Power, Efficiencies_48_54)
Heat_48_54 = list(map(Heat_Generated, Power_Loss_48_54))

#Advanced architecture using high-efficiency GaN or SiC power conversion
Total_E_GaN_SiC = Total_Efficiency(Efficiencies_GaN_SiC)
Input_Pow_GaN_SiC = Input_Pow(Chip_Power, Total_E_GaN_SiC)
Power_Loss_GaN_SiC = Pow_Lost_Chain(Chip_Power, Efficiencies_GaN_SiC)
Heat_GaN_SiC = list(map(Heat_Generated, Power_Loss_GaN_SiC))


Pow_Dict = {"Conventional": [Efficiencies_Conventional, Power_Loss_Conventional, Heat_Conventional],
            "48-54 V": [Efficiencies_48_54, Power_Loss_48_54, Heat_48_54], 
            "GaN/SiC": [Efficiencies_GaN_SiC, Power_Loss_GaN_SiC, Heat_GaN_SiC]}
Stages = ["UPS systems", "Rack-level converters", 
          "Board-level Converters", "Package-Level Voltage Regulators"]

#Printing Table

#Header List
print(f"{'Electrical_Delivery_Chain':<35} {'Conventional':<26} {'48-54':<26} {'GaN/SiC':<26}")

labels = ["E:", "PL:", "H:"]
for num1 in range(4):
    print(f"{Stages[num1]:<35}", end = " ")
    for arch in Pow_Dict.keys():
        for num2 in range(3):
            print(f"{labels[num2]} {Pow_Dict[arch][num2][num1]:.2f}", end = " ")
        print(end= "  ")
            
    print()
print("\nTotal Efficiencies: ")
print("--------------------")
print(f"Conventional: {(Total_E_Conventional*100):.2f} %\n48-54 V: {(Total_E_48_54*100):.2f} %\nGaN_SiC: {(Total_E_GaN_SiC*100):.2f} %")             
print("")                                 
print("Input Power Required: ")
print("--------------------")
print(f"Conventional: {(Input_Pow(Chip_Power, Total_E_Conventional)):.2f} W\n48-54 V: {(Input_Pow(Chip_Power, Total_E_48_54)):.2f} W\nGaN_SiC: {(Input_Pow(Chip_Power, Total_E_GaN_SiC)):.2f} W")             
        
#Printing Charts:

Architecture_List = list(Pow_Dict.keys())
Efficiencies_List = [Total_E_Conventional, Total_E_48_54, Total_E_GaN_SiC]
Power_Loss_List = [sum(Power_Loss_Conventional), sum(Power_Loss_48_54), sum(Power_Loss_GaN_SiC)]

fig, (ax1, ax2) = plt.subplots(1,2)

#Total_Efficiencies V. Architecture
Chart1 = ax1.bar(Architecture_List, Efficiencies_List)
ax1.set_title("Total_Efficiencies v. Architecture")
ax1.set_ylabel("Total_Efficiencies")
ax1.bar_label(Chart1, labels = [f"{x*100:.2f}%" for x in Efficiencies_List])

#Total Power_Loss V. Architecture
Chart2 = ax2.bar(Architecture_List, Power_Loss_List)
ax2.set_title("Total Power_Loss v. Architecture")
ax2.set_ylabel("Total Power_Loss")
ax2.bar_label(Chart2)
plt.show()

