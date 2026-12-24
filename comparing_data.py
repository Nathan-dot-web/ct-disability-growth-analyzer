import pandas as pd
import matplotlib.pyplot as plt


# Read the CSV file and extract the row corresponding to Autism
disability_df = pd.read_csv('PrimaryDisability.csv', skiprows=4, engine='python', encoding='latin1')
years=['2021-2022', '2022-2023', '2023-2024', '2024-2025', '2025-2026']
try:
    print("\nFor each press Enter to continue...\n\n\n")
    
    line1 = input("Hey there! Welcome to the Disability Growth Analyzer!\n\n This tool allows you to analyze the growth of specific disabilities over time based on the data provided in the PrimaryDisability.csv file.\n")
    line2 =input("You can enter a specific disability and a timeline to see how the cases have grown over that period! \n\nYou can also compare two disabilities if you wish... \n\nLet's get started!\n")
    line3 =input(f"The available disabilities in the dataset are: {disability_df['Disability'].values}")
except Exception as e:
    print(f"An error occurred: {e}")

def get_disability_growth(column, row):

    disability_row = disability_df[disability_df[column] == row].iloc[0]
    counts=[int(disability_row.iloc[2]), int(disability_row.iloc[5]), int(disability_row.iloc[8]), int(disability_row.iloc[11]), int(disability_row.iloc[14])
]
    # Calculate the total growth percentage
    total_growth=(counts[years.index(time_end)]-counts[years.index(time_start)])/counts[years.index(time_start)]*100
    sliced_counts = counts[years.index(time_start):years.index(time_end)+1]
    sliced_years = years[years.index(time_start):years.index(time_end)+1]
    return total_growth, sliced_counts, sliced_years

#Looping throguh user input until valid disability and timeline are provided
while True:
    try:
        disability_input = input("Enter which specific disability you want to analyze (e.g., Autism, All Disabilities): ")
        time_start = input("Enter the timeline you want to analyze from (e.g., 2021-2022): ")
        time_end = input("Enter the timeline you want to analyze to (e.g., 2025-2026): ")
        if disability_input not in disability_df['Disability'].values:
            raise ValueError(f"{disability_input} is not a valid disability. Please enter a valid disability.")
        elif  time_start not in years or time_end not in years:
            raise ValueError(f"Invalid timeline. Please enter a valid timeline from {years}.") 
        #Checking if user wants to compare the disability against another disability
        compare = input("Do you want to compare this disability against another disability? (y/n): ")
        if compare.lower() == 'y':
            comparison_input = input(f"Enter which specific disability you want to compare {disability_input} against (e.g., Autism, All Disabilities): ")
            
            if comparison_input not in disability_df['Disability'].values:
                raise ValueError(f"{comparison_input} is not a valid disability. Please enter a valid disability.")
            # Storing executed function values into variables
            total_growth, sliced_counts, sliced_years = get_disability_growth('Disability', disability_input)
            print(f"\nFrom {time_start} to {time_end}, {disability_input} cases grew by {total_growth:.2f}%")
            plt.plot(sliced_years, sliced_counts, marker='o', label=disability_input)

        # Only unpack and plot the second disability if the user chose 'y'
        if compare.lower() == 'y':
            comp_growth, comp_counts, comp_years = get_disability_growth('Disability', comparison_input)
            print(f"From {time_start} to {time_end}, {comparison_input} cases grew by {comp_growth:.2f}%")
            plt.plot(comp_years, comp_counts, marker='o', label=comparison_input)
            plt.title(f'{disability_input} vs. {comparison_input} Cases ({time_start} to {time_end})')
            plt.xlabel('Year')
            plt.ylabel('Count')
            plt.legend()
            plt.show()
            break
        elif compare.lower() == 'n':
            acceptance=input("Ok no comparison will be made...\n")
            print(f"\nFrom {time_start} to {time_end}, {disability_input} cases grew by {total_growth:.2f}%")
            plt.plot(sliced_years, sliced_counts, marker='o', label=disability_input)

            break
        else:
            plt.title(f'{disability_input} Cases ({time_start} to {time_end})')

            plt.xlabel('Year')
            plt.ylabel('Count')
            plt.legend()
            plt.show()
        
    except ValueError as e:
        print(e)