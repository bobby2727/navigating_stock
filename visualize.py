import matplotlib.pyplot as plt 

def plot_data(df):
    plt.figure(figsize=(10, 5))
    plt.plot(df["Close"], label="Price")
    plt.plot(df['MA50'], label="MA50")
    plt.legend()
    plt.show()