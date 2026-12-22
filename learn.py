x = 9
target = 27
w = 0.0
learning_rate = 0.004

for step in range(10):
    score = w * x
    loss = (score - target) ** 2
    gradient = 2 * (score - target) * x
    w = w - learning_rate * gradient
    print(f"step {step}: w = {w:.3f}, loss = {loss:.3f}")