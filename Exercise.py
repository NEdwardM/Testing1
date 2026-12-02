
Menu = input("Nama menu: ")
Harga = int(input("Harga per porsi (Rp): "))
Porsi = int(input("Jumlah porsi: "))
Diskon = float(input("Diskon (%): "))

# Menu = "Nasi Goreng"
# Harga = 25000
# Porsi = 3
# Diskon = 10

Subtotal = Harga * Porsi
Diskon_Tot = (Harga * Porsi)*(Diskon/100)
PPN = (Subtotal - Diskon_Tot)*(11/100)
Total = Subtotal - Diskon_Tot + PPN

print(f"""
=== STRUK PEMBELIAN ===
Menu      : {Menu} x{Porsi}
Subtotal  : Rp {Subtotal:,.0f}
Diskon    : Rp {Diskon_Tot:,.0f}
PPN (11%) : Rp {PPN:,.0f}
TOTAL     : Rp {Total:,.0f}

""")
