from extract import get_data
from analyze import add_moving_avg
from transform import clean_data
from visualize import plot_data

df = get_data("AAPL")

df = clean_data(df)
df = add_moving_avg(df)
plot_data(df)