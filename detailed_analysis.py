#!/usr/bin/env python3
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

print("📊 DETAILED ANALYSIS OF CLEANED DATA")
print("=" * 40)

# Load cleaned data
df = pd.read_csv('cleaned_data.csv')

# 1. Basic overview
print(f"\n📋 DATASET OVERVIEW:")
print(f"• Rows: {df.shape[0]}")
print(f"• Columns: {df.shape[1]}")
print(f"• Total cells: {df.shape[0] * df.shape[1]}")
print(f"• Missing values: {df.isnull().sum().sum()}")

# 2. Data types breakdown
print(f"\n🔧 DATA TYPES BREAKDOWN:")
dtype_counts = df.dtypes.value_counts()
for dtype, count in dtype_counts.items():
    print(f"• {dtype}: {count} columns")

# 3. Key numerical insights
print(f"\n📈 KEY NUMERICAL INSIGHTS:")
numerical = df.select_dtypes(include=[np.number])
if not numerical.empty:
    print(f"• Numerical columns: {len(numerical.columns)}")
    key_num_cols = ['GrLivArea', 'OverallQual', 'YearBuilt', 'YrSold', 'SalePrice' if 'SalePrice' in df.columns else 'LotArea']
    for col in key_num_cols:
        if col in numerical.columns:
            print(f"  {col}: mean={numerical[col].mean():.1f}, std={numerical[col].std():.1f}")

# 4. Key categorical insights
print(f"\n🏷️  KEY CATEGORICAL INSIGHTS:")
categorical = df.select_dtypes(include=['object'])
if not categorical.empty:
    print(f"• Categorical columns: {len(categorical.columns)}")
    key_cat_cols = ['MSZoning', 'Neighborhood', 'HouseStyle', 'SaleCondition']
    for col in key_cat_cols:
        if col in categorical.columns:
            unique_vals = categorical[col].nunique()
            print(f"  {col}: {unique_vals} unique values")

# 5. Create additional visualizations
print(f"\n🎨 CREATING DETAILED VISUALIZATIONS...")
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Price distribution (if available)
if 'SalePrice' in df.columns:
    axes[0,0].hist(df['SalePrice'], bins=30, color='green', alpha=0.7, edgecolor='black')
    axes[0,0].set_title('Sale Price Distribution', fontweight='bold')
    axes[0,0].set_xlabel('Sale Price')
    axes[0,0].set_ylabel('Frequency')
else:
    axes[0,0].hist(df['GrLivArea'], bins=30, color='blue', alpha=0.7, edgecolor='black')
    axes[0,0].set_title('Living Area Distribution', fontweight='bold')
    axes[0,0].set_xlabel('Square Feet')
    axes[0,0].set_ylabel('Frequency')

# Year built vs quality
if 'YearBuilt' in df.columns and 'OverallQual' in df.columns:
    df.groupby('YearBuilt')['OverallQual'].mean().plot(ax=axes[0,1], color='red')
    axes[0,1].set_title('Average Quality by Year Built', fontweight='bold')
    axes[0,1].set_xlabel('Year Built')
    axes[0,1].set_ylabel('Average Quality')

# Sales by month
if 'MoSold' in df.columns:
    df['MoSold'].value_counts().sort_index().plot(kind='bar', ax=axes[1,0], color='orange')
    axes[1,0].set_title('Sales by Month', fontweight='bold')
    axes[1,0].set_xlabel('Month')
    axes[1,0].set_ylabel('Number of Sales')

# Neighborhood analysis (top 10)
if 'Neighborhood' in df.columns:
    df['Neighborhood'].value_counts().head(10).plot(kind='bar', ax=axes[1,1], color='purple')
    axes[1,1].set_title('Top 10 Neighborhoods', fontweight='bold')
    axes[1,1].set_xlabel('Neighborhood')
    axes[1,1].set_ylabel('Number of Houses')

plt.tight_layout()
plt.savefig('detailed_analysis.png', dpi=150, bbox_inches='tight')
print("✅ Detailed visualizations saved as 'detailed_analysis.png'")

print(f"\n🎉 DETAILED ANALYSIS COMPLETE!")
print(f"📁 Files created: detailed_analysis.png")
