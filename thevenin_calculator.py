print("Thevenin's Theorem Calculator")

Vth = float(input("Enter Thevenin voltage Vth (V): "))
Rth = float(input("Enter Thevenin resistance Rth (ohms): "))
RL = float(input("Enter load resistance RL (ohms): "))

if Rth < 0:
    print("Thevenin resistance cannot be negative.")
elif RL <= 0:
    print("Load resistance must be greater than zero.")
else:
    IL = Vth / (Rth + RL)
    VL = IL * RL

    print(f"\nThevenin Voltage (Vth) = {Vth:.2f} V")
    print(f"Thevenin Resistance (Rth) = {Rth:.2f} ohms")
    print(f"Load Resistance (RL) = {RL:.2f} ohms")
    print(f"Load Current (IL) = {IL:.2f} A")
    print(f"Load Voltage (VL) = {VL:.2f} V")

    print("\nThevenin equivalent circuit calculated successfully.")
