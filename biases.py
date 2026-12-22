x = 9
target = 27
w = 0.0
learning_rate = 0.004
bias = 0.0

for step in range(10):
    score = w * x + bias
    loss = (score - target) ** 2

    gradient = 2 * (score - target) * x
    bias_gradient = 2 * (score - target)

    w = w - learning_rate * gradient
    bias = bias - learning_rate * bias_gradient
    print(f"step {step}: w = {w:.3f}, bias = {bias:.3f}, loss = {loss:.3f}")