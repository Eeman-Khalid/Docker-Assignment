import pickle

# Training data
X = [1, 2, 3, 4, 5]
Y = [2, 4, 6, 8, 10] 

n = len(X)

# calculate mean
x_mean = sum(X) / n
y_mean = sum(Y) / n

# calculate slope (m)
num = 0
den = 0

for i in range(n):
    num += (X[i] - x_mean) * (Y[i] - y_mean)
    den += (X[i] - x_mean) ** 2

m = num / den
c = y_mean - m * x_mean

print("Model trained")
print("m:", m)
print("c:", c)

# save model
with open("model.pkl", "wb") as f:
    pickle.dump((m, c), f)