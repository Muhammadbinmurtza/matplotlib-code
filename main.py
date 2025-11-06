import matplotlib.pyplot as plt

# x = [1, 2, 3, 4]
# y = [10, 20, 15, 25]

# plt.plot(x, y)
# plt.show()

x = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
y = [10, 20, 12, 25, 12]

plt.plot(x, y)
plt.title("Daily Sales")
plt.xlabel("Days of the Week")
plt.ylabel("Sales in USD")
plt.show()