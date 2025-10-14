def convert_temperature(value, unit):
    if unit.upper() == 'C' :
        return (value * 9/5) + 32
    elif unit.upper() == 'F':
        return (value - 32) * 5/9
    else:
        raise ValueError("Unit Harus 'C' atau 'F' ")
    
print("========== konfersi suhu ==========")
try :
    input_suhu = float(input("Masukkan Nilai Suhu:"))
    unit = input("Masukkan satuan suhu ('C' untuk Celcius):")
    konversi = convert_temperature(input_suhu, unit)
    if unit.upper() == 'C':
        print(f"{input_suhu}C = {konversi: 2f} F")
    elif unit.upper() == 'F':
        print(f"{input_suhu}C = {konversi: 2f} C")
    else:
        print("Satuan tidak dikenal.")
except ValueError as e:

    print("Terjadi kesalahan:", e)

#2
area_circle =lambda r:3.14159*(r**2)
print("==========Menghitung Luas Lingkaran==========")
try:
    radius=float(input("Masukkan jari-jari lingkaran"))
    area= area_circle(radius)
    print(f"Luas lingkaran dengan jari-jari {radius}adalah:{area:.2f}")

except ValueError:
    print("Input tidak valid.Harap masukkan angka.")