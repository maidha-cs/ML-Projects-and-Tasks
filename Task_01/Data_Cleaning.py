import pandas as pd
Data = { ' Name' :[ 'Maidha' , 'Ftaima' , ' Surhan '] , 'Score':[80 , None, 76]}
# Data frame ka use kar ka rows or col mein chg kiya
df  = pd.DataFrame(Data)
print(df)
# us sa maloom kiyaa ka kanha space hai kia value nh hai
print(df.isnull() .sum())
# us sa hum score ka maen maloom kar ka null space ko fill kareon gaa
df['Score'] = df['Score'].fillna(df['Score'].mean())
print(df)