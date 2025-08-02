import tkinter as tk

window = tk.Tk()
window.title("BMI Hesaplama")
window.minsize(width=300, height=350)

# Kilo girişi
entry_kilo = tk.Entry()
entry_kilo.pack(pady=10)  # 10 piksel boşluk

# Boy girişi
entry_boy = tk.Entry()
entry_boy.pack(pady=10)  # 10 piksel boşluk
my_label = tk.Label(fg="black",font=12)
def entry_hesapla():
    try:
        a = float(entry_kilo.get())
        b = float(entry_boy.get())
        c = a / (b * b)
        if c < 18.5:
            sonuc = "Zayıf"

        elif 18.5 <= c <= 24.9:
            sonuc = "Normal"
        elif 25 <= c < 30:
            sonuc = "Kilolu"
        elif 30 <= c < 35:
            sonuc = "Obez"
        else:
            sonuc = "Morbid Obez"
    except ValueError:
        sonuc = "Lütfen geçerli sayılar girin."

    my_label.config(text=sonuc)

my_label.pack()
# Hesapla butonu, text girişlerinden sonra ve boşlukla yerleştirildi
my_button = tk.Button(text="Hesapla", width=15, height=2, command=entry_hesapla)
my_button.pack(pady=20)  # Butonun üstüne ve altına boşluk eklendi

window.mainloop()
