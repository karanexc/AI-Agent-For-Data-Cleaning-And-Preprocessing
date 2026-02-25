import pandas as pd
import numpy as np

class DataCleaning:
    def handle_missing_values(self, df, strategy='mean'):
        """Handle missing values in the DataFrame using the specified strategy."""
        if strategy == 'mean':
            df.fillna(df.mean(numeric_only=True), inplace=True)
        elif strategy == 'median':
            df.fillna(df.median(numeric_only=True), inplace=True)
        elif strategy == 'mode':
            df.fillna(df.mode().iloc[0], inplace=True)
        elif strategy == 'drop':
            df.dropna(inplace=True)
        return df
    
    def remove_duplicates(self, df):
        """Remove duplicate rows from the DataFrame."""
        return df.drop_duplicates()
    
    def fix_data_types(self, df):
        """Fix data types of specified columns in the DataFrame."""
        for col in df.columns:
            try:
                df[col] = pd.to_numeric(df[col])
            except ValueError:
                pass  # If conversion fails, keep original data type
        return df
    
    # def clean_data(self, df):
    #     """Applies all cleaning steps to the DataFrame."""
    #     df = self.handle_missing_values(df)
    #     df = self.remove_duplicates(df)
    #     df = self.fix_data_types(df)
    #     return df
    def clean_data(self, df):

        import numpy as np
        import pandas as pd

        df = df.copy()

        # 1️⃣ Remove duplicate rows
        df = df.drop_duplicates()

        # 2️⃣ Strip whitespace from string columns (safe)
        for col in df.select_dtypes(include=["object"]).columns:
            df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

        # 3️⃣ Try auto-converting numeric-like columns
        for col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="ignore")

        # 4️⃣ Handle missing values GENERICALLY
        for col in df.columns:

            if df[col].dtype in ["int64", "float64"]:
                # Numeric → fill with median (more robust than mean)
                df[col] = df[col].fillna(df[col].median())

            else:
                # Categorical → fill with mode
                if df[col].isnull().any():
                    mode = df[col].mode()
                    if not mode.empty:
                        df[col] = df[col].fillna(mode[0])

        # 5️⃣ Detect & handle numeric outliers using IQR (generic)
        numeric_cols = df.select_dtypes(include=["number"]).columns

        for col in numeric_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1

            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR

            median_value = df[col].median()

            df.loc[(df[col] < lower_bound) | (df[col] > upper_bound), col] = median_value

        # 6️⃣ Normalize text capitalization (optional but safe)
        for col in df.select_dtypes(include=["object"]).columns:
            df[col] = df[col].str.title()

        return df