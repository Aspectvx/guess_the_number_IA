import random

secret = random.randint(1, 20)
essais = 0

print("🎯 Guess The Number Between 1 and 20")

while True:
    choix = int(input("Your Guess : "))
    essais += 1

    if choix < secret:
        print("📉 Too low")
    elif choix > secret:
        print("📈 Too high")
    else:
        print(f"🎉 Congratulations ! Found in {essais} attempts")
        break