print(" Human Randomness Checker")
print("Enter numbers between 1-9 (type Q to finish)\n")

sequence = []

while True:
    user = input("Enter number (1-9): ").upper()
    if user == 'Q':
        break
    if not user.isdigit() or not (1 <= int(user) <= 9):
        print("Invalid input.")
        continue
    sequence.append(int(user))

if len(sequence) < 5:
    print("\nNot enough data to analyze randomness.")
    exit()

repeats = 0
alternates = 0

for i in range(1, len(sequence)):
    if sequence[i] == sequence[i-1]:
        repeats += 1
    if abs(sequence[i] - sequence[i-1]) == 1:
        alternates += 1

freq = {}
for num in sequence:
    freq[num] = freq.get(num, 0) + 1

most_used = max(freq, key=freq.get)

randomness_score = max(
    0,
    100 - (repeats * 10 + alternates * 5 + (freq[most_used] * 2))
)

print("\n Analysis Result")
print("-------------------")
print(f"Total Inputs       : {len(sequence)}")
print(f"Repeated Numbers   : {repeats}")
print(f"Alternating Bias   : {alternates}")
print(f"Most Used Number   : {most_used}")
print(f"\n Randomness Score: {randomness_score}/100")

if randomness_score > 70:
    print(" Verdict: Surprisingly random!")
elif randomness_score > 40:
    print(" Verdict: Some human bias detected.")
else:
    print(" Verdict: Very predictable human pattern.")
