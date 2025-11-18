# Strain Gage Output Voltage Calculation - Wheatstone Bridge Single Strain Gauge Configuration

def get_resistor_range(label):
    value = float(input(f"{label} value: "))
    tolerance = float(input(f"{label} tolerance in %: "))
    r_min = value - 0.01 * tolerance * value
    r_max = value + 0.01 * tolerance * value
    print(f"{label} = [{r_min:.3f} ; {r_max:.3f}]")
    return r_min, r_max

# Get resistor values and tolerances
r1_min, r1_max = get_resistor_range("R1")
r2_min, r2_max = get_resistor_range("R2")
r3_min, r3_max = get_resistor_range("R3")
rsg_min, rsg_max = get_resistor_range("R_SG")

# Get input voltage
Vin = float(input("Vin value: "))

# Voltage divider calculations
Vout1_1 = Vin * (1 / ((r1_min / r2_max) + 1))
Vout1_2 = Vin * (1 / ((r1_max / r2_min) + 1))

Voutsg_1 = Vin * (1 / ((rsg_min / r3_max) + 1))
Voutsg_2 = Vin * (1 / ((rsg_max / r3_min) + 1))

print("\nPossible output voltage values (Vout):")
v = [Vout1_1, Vout1_2, Voutsg_1, Voutsg_2]
print([f"{val:.5f} V" for val in v])

# Calculate possible voltage differences
V1 = Vout1_1 - Voutsg_1
V2 = Vout1_1 - Voutsg_2
V3 = Vout1_2 - Voutsg_1
V4 = Vout1_2 - Voutsg_2

V_differences = [V1, V2, V3, V4]
print("\nPossible voltage differences:")
print([f"{val:.5f} V" for val in V_differences])

# Find maximum voltage difference
max_output_voltage = max(V_differences)
print(f"\nThe maximum output voltage will be {max_output_voltage:.5f} V")
