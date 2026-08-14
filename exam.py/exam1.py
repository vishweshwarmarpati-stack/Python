import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("/Users/vr/Downloads/set-2_ECommerce_Sales_Dataset.csv")

# 1)
print("DATA SET:")
print(df)
print("First 10 rows:")
print(df.head(10))
print("Last 5 rows:")
print(df.tail())
print("Shape of the DATASET:")
print(df.shape)

#2)
print("INFORMATION :")
print(df.info())


#3)
gender_counts = df['Gender'].value_counts()

print("Customer Distribution by Gender:")
print(gender_counts)

if gender_counts.iloc[0] > gender_counts.iloc[1]:
    print("Female has more customers.")
else:
    print("Male has more customers.")


#4)
product_counts=df['ProductCategory'].value_counts()
print(product_counts)
print("Maximum Orders:",product_counts.max())


#5)
print("Missing Values from Each Column:")
print(df.isnull().sum())

total_missing = df.isna().sum().sum()
print("Total missing values:", total_missing)



#6)
duplicates_count = df.duplicated().sum()
print("Number of duplicate rows:", duplicates_count)
df = df.drop_duplicates()
updated_row_count = len(df)
print("Updated number of rows:", updated_row_count)

#7)
df['NetAmount']=df['Quantity']*df['Price']
print("Net Amount:")
print(df[["OrderID","NetAmount"]].head(10))


                          





#8)
"""df['AgeVerdict']=pd.cut(
    df['Age'],
    bins=[0,25,45,float('inf')],
    labels=['Young','Adult','Senior'],
    right=True
    )
print(df)"""




#9)
"""category_counts = df['ProductCategory'].value_counts()
plt.figure(figsize=(10, 6))  
plt.bar(category_counts.index, category_counts.values, color='skyblue')

plt.xlabel('ProductCategory')
plt.ylabel('Number of Orders')
plt.title('Order Count by Product Category')


plt.xticks(rotation=45, ha='right') 


plt.tight_layout()  
plt.show()"""

#11)
print("MEDIAN")
print(df['CustomerRating'].fillna(df["CustomerRating"].median()))


















