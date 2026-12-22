total = 0
scores = [80, 95, 70, 91]
for score in scores:
    total = total + score
average = total / len(scores)
print(f"The average score is {average:.2f}")