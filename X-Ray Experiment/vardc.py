import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import glob

csv_files = glob.glob(r"C:\Users\denis\Desktop\X-Ray Experiment\Varying DC voltage\*.csv")
background_file = csv_files[0]
csv_files = csv_files[1:]

bg_df = pd.read_csv(background_file)
background_values = bg_df['I_B / nA'].values
background_mean = np.mean(background_values)
background_std = np.std(background_values)
                        
currents_average = []
std = []
for file in csv_files:
    df = pd.read_csv(file)
    
    current_values = df["I_B / nA"].values
    correct_values = current_values - background_mean
    
    average_value = np.mean(correct_values)
    print(average_value)
    currents_average.append(average_value)
    
    stdv = np.sqrt(np.std(correct_values)**2 + background_std**2)
    print(stdv)
    std.append(stdv)
plt.errorbar([600, 550, 500, 450, 400, 350], currents_average, yerr = std, linestyle="None", fmt = "o", color = "blue", ecolor = "red")
plt.xlabel("DC Voltage / V")
plt.ylabel("Current Discharged / nA")
plt.grid()
print(df.columns)
plt.show(block=True)

