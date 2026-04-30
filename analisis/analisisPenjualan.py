import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import datetime as dt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# ======================
# LOAD DATA
# ======================
sns.set(style="whitegrid")
df = pd.read_csv('data_praktikum_analisis.csv')

# ======================
# DATA WRANGLING
# ======================
df = df.dropna()
df = df[df['Price_Per_Unit'] > 0]
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# ======================
# TAMBAHAN 1: HEATMAP
# ======================
corr = df[['Total_Sales','Ad_Budget','Quantity','Price_Per_Unit']].corr()

plt.figure()
sns.heatmap(corr, annot=True)
plt.title("Heatmap Korelasi")
plt.show()

# ======================
# 1. PRODUK UNDERPERFORMER
# ======================
avg_price = df['Price_Per_Unit'].mean()

high_price = df[df['Price_Per_Unit'] > avg_price]

underperform = high_price.groupby('Product_Category')['Quantity'].sum().sort_values().head()

print("\n=== PRODUK UNDERPERFORMER ===")
print(underperform)

# SCATTER PLOT
plt.figure()
sns.scatterplot(x=df['Price_Per_Unit'], y=df['Quantity'])
plt.xlabel('Price_Per_Unit')
plt.ylabel('Quantity')
plt.title('Harga vs Quantity')
plt.show()

# ======================
# 2. RFM ANALYSIS
# ======================
snapshot_date = df['Order_Date'].max() + dt.timedelta(days=1)

rfm = df.groupby('CustomerID').agg({
    'Order_Date': lambda x: (snapshot_date - x.max()).days,
    'Order_ID': 'count',
    'Total_Sales': 'sum'
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

print("\n=== RFM ===")
print(rfm.head())

# TAMBAHAN 2: VISUAL RFM
plt.figure()
sns.scatterplot(data=rfm, x='Frequency', y='Monetary')
plt.title("Segmentasi Pelanggan (RFM)")
plt.xlabel("Frequency")
plt.ylabel("Monetary")
plt.show()

# ======================
# 3. KONTRIBUSI KATEGORI
# ======================
kategori = df.groupby('Product_Category').agg({
    'Total_Sales': 'sum',
    'Ad_Budget': 'sum'
})

kategori['Efisiensi'] = kategori['Total_Sales'] / kategori['Ad_Budget']
kategori = kategori.sort_values('Efisiensi')

print("\n=== EFISIENSI KATEGORI ===")
print(kategori)

# BAR CHART
plt.figure()
plt.barh(kategori.index, kategori['Efisiensi'])
plt.xlabel('Efisiensi')
plt.ylabel('Product_Category')
plt.title('Efisiensi Kategori Produk')
plt.show()

# ======================
# 4. UJI HIPOTESIS
# ======================
median_ads = df['Ad_Budget'].median()

high_ads = df[df['Ad_Budget'] > median_ads]
low_ads = df[df['Ad_Budget'] <= median_ads]

print("\n=== UJI HIPOTESIS ===")
print("Iklan Tinggi:", high_ads['Total_Sales'].mean())
print("Iklan Rendah:", low_ads['Total_Sales'].mean())

# TAMBAHAN 3: VISUAL UJI HIPOTESIS
plt.figure()
sns.barplot(
    x=['Iklan Rendah', 'Iklan Tinggi'],
    y=[low_ads['Total_Sales'].mean(), high_ads['Total_Sales'].mean()]
)
plt.title("Perbandingan Rata-rata Penjualan")
plt.ylabel("Total_Sales")
plt.show()

# ======================
# 5. RFM SCORING
# ======================
rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])

rfm['RFM_Group'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)

print("\n=== RFM GROUP ===")
print(rfm.head())

# ======================
# 6. REGRESI LINEAR
# ======================
X = df[['Ad_Budget']]
y = df['Total_Sales']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print("\n=== REGRESI ===")
print("Koefisien:", model.coef_[0])
print("R2 Score:", model.score(X_test, y_test))