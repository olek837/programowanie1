import matplotlib.pyplot as plt

studenci = ["Kowalski", "Nowak", "Wisniewska"]
oceny = [4.0, 3.5, 5.0]
plt.bar(studenci, oceny)
plt.title("Wyniki egzaminu")
plt.xlabel("Student")
plt.ylabel("Ocena")
plt.ylim(0, 5.5)
plt.grid(axis="y", alpha=0.3)
plt.savefig("oceny.png")
plt.show()
