# import pandas, matplotlib.pyplot, and seaborn
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# load the excel file 'Dataset.xlsx' into a dataframe called df
df = pd.read_excel('Dataset.xlsx')
# print the shape, column names, and first 5 rows of df
print(df.shape)
print(df.columns)
print(df.head())
# print the data types of each column in df
print(df.dtypes)
# print the count of missing values in each column
print(df.isnull().sum())
# print descriptive statistics (mean, median, std, min, max) for all numeric columns
print(df.describe())
# print the mean, median of TotalPrice and Quantity separately
print("Mean of TotalPrice:", df['TotalPrice'].mean())
print("Median of TotalPrice:", df['TotalPrice'].median())
print("Mean of Quantity:", df['Quantity'].mean())
print("Median of Quantity:", df['Quantity'].median())
# print the value counts of the Product column
print(df['Product'].value_counts())
# print the value counts of the OrderStatus column
print(df['OrderStatus'].value_counts())


# print the value counts of the PaymentMethod column
print(df['PaymentMethod'].value_counts())

# print the value counts of the ReferralSource column
print(df['ReferralSource'].value_counts())


# find outliers in TotalPrice using the IQR method and print how 
# many there are
Q1 = df['TotalPrice'].quantile(0.25)
Q3 = df['TotalPrice'].quantile(0.75)    
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df['TotalPrice'] < lower_bound) | (df['TotalPrice'] > upper_bound)]
print("Number of outliers in TotalPrice:", outliers.shape[0])


# find outliers in UnitPrice using the IQR method and print how many there are
Q1 = df['UnitPrice'].quantile(0.25)
Q3 = df['UnitPrice'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df['UnitPrice'] < lower_bound) | (df['UnitPrice'] > upper_bound)]
print("Number of outliers in UnitPrice:", outliers.shape[0])
# group by Product and calculate total TotalPrice, then sort descending and print
revenue_by_product = df.groupby('Product')['TotalPrice'].sum().sort_values(ascending=False)
print(revenue_by_product)


# group by ReferralSource and calculate mean TotalPrice, then sort descending and print
revenue_by_referral = df.groupby('ReferralSource')['TotalPrice'].mean().sort_values(ascending=False)
print(revenue_by_referral)


# print the correlation matrix for Quantity, UnitPrice, TotalPrice, and ItemsInCart
correlation_matrix = df[['Quantity', 'UnitPrice', 'TotalPrice', 'ItemsInCart']].corr()
print(correlation_matrix)


# plot a bar chart of total revenue by product, save as revenue_by_product.png
plt.figure(figsize=(10,6))
sns.barplot(x=revenue_by_product.index, y=revenue_by_product.values)
plt.xticks(rotation=45)
plt.title('Total Revenue by Product')
plt.xlabel('Product')
plt.ylabel('Total Revenue')
plt.tight_layout()
plt.savefig('revenue_by_product.png')
plt.close()


# plot a bar chart of order status counts, save as order_status.png
order_status_counts = df['OrderStatus'].value_counts()
plt.figure(figsize=(8,5))
sns.barplot(x=order_status_counts.index, y=order_status_counts.values)
plt.title('Order Status Counts')
plt.xlabel('Order Status')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('order_status.png')
plt.close()


# plot a boxplot of TotalPrice to visualize outliers, save as totalprice_boxplot.png
plt.figure(figsize=(8,5))
sns.boxplot(y=df['TotalPrice'])
plt.title('Boxplot of TotalPrice')
plt.ylabel('Total Price')
plt.tight_layout()
plt.savefig('totalprice_boxplot.png')
plt.close()


# plot a bar chart of orders by referral source, save as referral_source.png
referral_counts = df['ReferralSource'].value_counts()
plt.figure(figsize=(8,5))
sns.barplot(x=referral_counts.index, y=referral_counts.values)
plt.title('Orders by Referral Source')
plt.xlabel('Referral Source')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('referral_source.png')
plt.close()


# plot a bar chart of orders by payment method, save as payment_method.png
payment_counts = df['PaymentMethod'].value_counts()
plt.figure(figsize=(8,5))
sns.barplot(x=payment_counts.index, y=payment_counts.values)
plt.title('Orders by Payment Method')
plt.xlabel('Payment Method')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('payment_method.png')
plt.close()



 
