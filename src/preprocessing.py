from sklearn.model_selection import train_test_split
def split(df): return train_test_split(df.drop(columns=["clv"]),df["clv"],test_size=.25,random_state=42)
