import pandas
import numpy     #epsilon = 10-4 # regression linéaire 
import matplotlib

if __name__ == "__main__":
    house_prices_df = pandas.read_csv("prix_maisons.csv")
    x_mean, x_std = house_prices_df["surface"].mean(), house_prices_df["surface"].std()
    y_mean, y_std = house_prices_df["prix"].mean(), house_prices_df["prix"].std()

    house_prices_df["surface"] = (house_prices_df["surface"] - x_mean) / x_std
    house_prices_df["prix"] = (house_prices_df["prix"] - y_mean) / y_std 
    
