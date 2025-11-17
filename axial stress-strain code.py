# Python program to calculate axial stress and strain

# Input parameters
P = float(input("Enter axial load (in N): "))
A = float(input("Enter cross-sectional area (in m^2): "))
L = float(input("Enter original length (in m): "))
E = float(input("Enter Young's modulus (in Pa): "))

# Calculations
stress = P / A
strain = stress / E
elongation = strain * L

# Output results
print("\n--- RESULTS ---")
print(f"Axial Stress = {stress:.4f} Pa")
print(f"Axial Strain = {strain:.6f}")
print(f"Elongation = {elongation:.6f} m")