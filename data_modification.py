import pandas as pd
import matplotlib.pyplot as plt
# import plotly.graph_objects as go
# import seaborn as sns
# import numpy as np

csv_filename = 'Konovod_20250514.csv'
df = pd.read_csv(csv_filename, sep=';')

# # # print(df)
# print(df.columns)
# # # # print(df.columns.str)

# print(df.info())

# # # print(df.isnull().sum())

# print(df['Cond_D1'])

# # # print(df['Cond_D1'].describe(include='all'))

# print(df.head(7))

df.columns = df.columns.str.strip()

df['TimeDelta'] = pd.to_timedelta(df['Time'])

# # # # # Convert the 'Time' column (HH:MM:SS) to a timedelta
df['TimeDelta'] = pd.to_timedelta(df['Time'])

# # # # # Ensure data is sorted by time
df.sort_values('TimeDelta', inplace=True)

# # # # # Create a continuous timeline 'Time_abs' in minutes using the formula:
# # # # # (current time - first time) in days * 1440
# # # # # Method 1: subtract the first element as a reference
base = df['TimeDelta'].iloc[0]
df['Time_abs'] = ((df['TimeDelta'] - base) / pd.Timedelta(days=1)) * 1440
df['Time_abs'] = df['Time_abs'].astype(float)

# # # # # print(df['Time_abs'])

groups = {
    'Conductivity': [col for col in df.columns if 'Cond' in col],
    'Temperature': [col for col in df.columns if 'Temp' in col],
    'pH': [col for col in df.columns if 'pH' in col],
    'Flow': [col for col in df.columns if 'Flow' in col],
    'Pressure': [col for col in df.columns if 'Press' in col],
    'Frequency': [col for col in df.columns if 'Freq' in col],
    'Voltage': [col for col in df.columns if 'U' in col],
    'Current': [col for col in df.columns if 'I' in col]
}

# # print(groups)

for group_name, cols in groups.items():
    plt.figure(figsize=(12, 6))
    for col in cols:
        plt.scatter(df['Time_abs'], df[col], label=col)
    plt.title(f'Trend: {group_name}')
    plt.xlabel('Time_abs [min]')
    plt.ylabel(group_name)
    plt.legend(loc='upper right')
    plt.grid(True)
    plt.tight_layout()
    plt.show()


# cond_cols = [col for col in df.columns if 'Cond' in col]


# plt.figure(figsize=(12, 6))
# for col in cond_cols:
#     plt.scatter(df['Time_abs'], df[col], label=col)

# plt.title('Trend vodivosti (Conductivity)')
# plt.xlabel('Time_abs [min]')
# plt.ylabel('Vodivost [mS/cm]')
# plt.legend(loc='upper right')
# plt.grid(True)
# plt.tight_layout()
# plt.show()


# fig = go.Figure()

# for col in cond_cols:
#     fig.add_trace(go.Scatter(x=df['Time_abs'], y=df[col], mode='lines', name=col))

# fig.update_layout(
#     title='Interaktivní trend vodivosti',
#     xaxis_title='Time_abs [min]',
#     yaxis_title='Vodivost [mS/cm]',
#     template='plotly_white',
#     legend_title='Senzory'
# )

# fig.show()


# df1 = df.loc[322:346]

# plt.figure(figsize=(12, 4))
# plt.scatter(df1['Time_abs'], df1['I2'], label='(proud)')
# plt.xlabel('Time_abs [min]')
# plt.ylabel('proud [A]')
# plt.title('indexy 322 až 346')
# plt.grid(True)
# plt.legend()
# plt.tight_layout()

