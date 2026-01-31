import pandas as pd
dataset= {
    "Name":["Tom","bob","Joy","Mary"],
    "Reg no" :[20,30,40,50],
    "Section" :['A','B','C','D'] 
}
df = pd.DataFrame(dataset)
print(type(df))
df.to_csv("D:/newcsv.csv",index=False)




