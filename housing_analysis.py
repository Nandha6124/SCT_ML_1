#!/usr/bin/env python3
"""
HOUSING DATA ANALYSIS - COMPLETE SCRIPT
"""

print("🚀 STARTING HOUSING DATA ANALYSIS...")
print("=" * 50)

# Import libraries
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

print("✅ Libraries imported")

# Load data
print("\n📥 LOADING DATA...")
df = pd.read_csv('test.csv')
print(f"✅ Loaded {df.shape[0]} rows, {df.shape[1]} columns")

# Basic info
print(f"\n📊 BASIC INFO:")
print(f"• Rows: {df.shape[0]}")
print(f"• Columns: {df.shape[1]}")
print(f"• Memory: {df.memory_usage(deep=True).sum() / 1024**2:.1f} MB")

# Show first 2 rows
print("\n👀 FIRST 2 ROWS:")
print(df.head(2))

# Data types
numerical = df.select_dtypes(include=[np.number]).columns
categorical = df.select_dtypes(include=['object']).columns
print(f"\n🔧 DATA TYPES:")
print(f"• Numerical: {len(numerical)} columns")
print(f"• Categorical: {len(categorical)} columns")

# Missing values
print("\n🔍 MISSING VALUES:")
missing = df.isnull().sum()
total_missing = missing.sum()
print(f"• Total missing: {total_missing}")
print(f"• Columns with missing: {len(missing[missing > 0])}")

# Show top 5 missing columns
missing_df = pd.DataFrame({
    'Missing': missing,
    'Percent': (missing / len(df)) * 100
}).sort_values('Missing', ascending=False)
print("\n📋 TOP 5 MISSING COLUMNS:")
print(missing_df.head(5))

# Key statistics
print("\n📈 KEY STATISTICS:")
key_cols = ['LotArea', 'GrLivArea', 'OverallQual', 'YearBuilt', 'YrSold']
for col in key_cols:
    if col in df.columns:
        print(f"• {col}: min={df[col].min()}, max={df[col].max()}, mean={df[col].mean():.1f}")

# Data cleaning
print("\n🛠️  CLEANING DATA...")
df_clean = df.copy()

# Drop columns with >50% missing
cols_to_drop = missing_df[missing_df['Percent'] > 50].index
df_clean = df_clean.drop(columns=cols_to_drop)
print(f"• Dropped {len(cols_to_drop)} columns")

# Fill missing values
for col in df_clean.columns:
    if df_clean[col].isnull().sum() > 0:
        if df_clean[col].dtype in ['int64', 'float64']:
            df_clean[col] = df_clean[col].fillna(df_clean[col].median())
        else:
            df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0] if not df_clean[col].mode().empty else 'Unknown')

print(f"• Remaining missing: {df_clean.isnull().sum().sum()}")

# Create visualizations
print("\n📊 CREATING CHARTS...")
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Plot 1: Living Area
if 'GrLivArea' in df_clean.columns:
    axes[0,0].hist(df_clean['GrLivArea'], bins=20, color='blue', alpha=0.7)
    axes[0,0].set_title('Living Area')
    axes[0,0].set_xlabel('Sq Ft')

# Plot 2: Year Built
if 'YearBuilt' in df_clean.columns:
    axes[0,1].hist(df_clean['YearBuilt'], bins=20, color='green', alpha=0.7)
    axes[0,1].set_title('Year Built')
    axes[0,1].set_xlabel('Year')

# Plot 3: Quality
if 'OverallQual' in df_clean.columns:
    df_clean['OverallQual'].value_counts().sort_index().plot(kind='bar', ax=axes[1,0], color='red')
    axes[1,0].set_title('Quality Rating')
    axes[1,0].set_xlabel('Score')

# Plot 4: Sales by Year
if 'YrSold' in df_clean.columns:
    df_clean['YrSold'].value_counts().sort_index().plot(kind='bar', ax=axes[1,1], color='purple')
    axes[1,1].set_title('Sales by Year')
    axes[1,1].set_xlabel('Year')

plt.tight_layout()
plt.savefig('results.png')
print("✅ Charts saved as 'results.png'")

# Save cleaned data
df_clean.to_csv('cleaned_data.csv', index=False)
print("✅ Cleaned data saved as 'cleaned_data.csv'")

# Summary
print(f"\n🎉 ANALYSIS COMPLETE!")
print(f"• Original: {df.shape[1]} columns")
print(f"• Cleaned: {df_clean.shape[1]} columns")
print(f"• Missing values fixed: {total_missing}")
print(f"• Files created: results.png, cleaned_data.csv")
