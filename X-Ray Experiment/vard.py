import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import glob

csv_files = glob.glob(r"C:\Users\denis\Desktop\X-Ray Experiment\Varying DC voltage\*.csv")

background_file = csv_files[0]
curcsv_files = glob.glob(r"C:\Users\denis\Desktop\X-Ray Experiment\Varying Distance\*.csv")

bg_df = pd.read_csv(background_file)
background_values = bg_df['I_B / nA'].values
background_mean = np.mean(background_values)
background_std = np.std(background_values)
                        
currents_average = []
std = []
for file in curcsv_files:
    df = pd.read_csv(file)
    
    current_values = df["I_B / nA"].values
    correct_values = current_values - background_mean
    
    average_value = np.mean(correct_values)
    print(average_value)
    currents_average.append(average_value)
    
    stdv = np.sqrt(np.std(correct_values)**2 + background_std**2)
    print(stdv)
    std.append(stdv)
plt.errorbar([1/(12.5)**2, 1/(15.0)**2, 1/(17.5)**2, 1/(20.0)**2, 1/(22.5)**2, 1/(25)**2, 1/(27.5)**2, 1/(30)**2, 1/(32.5)**2], currents_average, yerr = std, linestyle = "None", fmt="o", color = "blue", ecolor = "red")
plt.xlabel("1/r^2")
plt.ylabel("Current Discharged / nA")
plt.grid()
print(df.columns)
plt.show(block=True)