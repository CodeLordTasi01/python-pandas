import pandas as pd
data = {
    "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
    "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
    "City" : ['Akbarpur', 'Surat', 'Kanpur', 'Gajner', 'Auraiya','Akbarpur','Kidwai Nagar','Rura'],
    "Mobile No" : [9578963214, 6587416325, 8578963217, 9965478525, 9689546321, 6356849536, 2585634785, 6987456345],
    "Roll No" : [100,101,102,103,104,105, 106, 107],
    "Section" : ["2A","2C","2B","2A",'3A', '4C','3F', '5B'],
    "Grade" : ["First","Second","Third","First",'Second','Fourth','Second','Fifth'],
    "Batch No" : [31, 32, 33, 34,35, 36, 37, 38],
    "CGPA" : [7.88, 7.79, 8.25, 6.1, 7.7, 7.5, 8.2, 6.5]
}
# df = pd.DataFrame(data)
# df.sort_values(by="Name", ascending=False, inplace=True)
# print(df)








import pandas as pd
data = {
    "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
    "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
    "City" : ['Akbarpur', 'Surat', 'Kanpur', 'Gajner', 'Auraiya','Akbarpur','Kidwai Nagar','Rura'],
    "Mobile No" : [9578963214, 6587416325, 8578963217, 9965478525, 9689546321, 6356849536, 2585634785, 6987456345],
    "Roll No" : [100,101,102,103,104,105, 106, 107],
    "Section" : ["2A","2C","2B","2A",'3A', '4C','3F', '5B'],
    "Grade" : ["First","Second","Third","First",'Second','Fourth','Second','Fifth'],
    "Batch No" : [31, 32, 33, 34,35, 36, 37, 38],
    "CGPA" : [7.88, 7.79, 8.25, 6.1, 7.7, 7.5, 8.2, 6.5]
}
# df = pd.DataFrame(data)
# df.sort_values(by=["Name","Age"], ascending=[False, True], inplace=True)
# print(df)









# ####################### Summary ##########################



# import pandas as pd
# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, 23, 25, 28, 23, 25, 24, 28],
#     "Salary" : [50000, 60000, 45000, 52000, 49000, 70000, 48000, 58000],
#     "Performance_Score" : [85, 90, 78, 92, 88, 95, 80, 89]
# }
# df = pd.DataFrame(data)
# avg_salary = df['Salary'].mean()
# print(avg_salary)










####################### Group By ##########################

import pandas as pd
data = {
    "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
    "Age" : [25, 23, 25, 28, 23, 25, 24, 28],
    "Salary" : [50000, 60000, 45000, 52000, 49000, 70000, 48000, 58000],
    "Performance_Score" : [85, 90, 78, 92, 88, 95, 80, 89]
}
df = pd.DataFrame(data)
# grouped = df.groupby('Age')['Salary'].sum()
# print(grouped)

# grouped = df.groupby(['Name','Age'])['Salary'].sum()
# print(grouped)











##################### Merging ######################
# import pandas as pd

# df_Customers = pd.DataFrame({
#     'CustomerID' : [1,2,3,4,5],
#     'Name' : ['Tasleem', 'Sujal', 'Ritesh', 'Vaibhav', 'Suyash']
# })

# df_Orders = pd.DataFrame({
#     'CustomerID' : [1,2,3,5,6],
#     'OrderAmount' : [399, 250, 299, 450, 500]
# })

# df_merged = pd.merge(df_Customers, df_Orders, on="CustomerID", how="inner")
# print(df_merged)

# df_merged = pd.merge(df_Customers, df_Orders, on="CustomerID", how="left")
# print(df_merged)

# df_merged = pd.merge(df_Customers, df_Orders, on="CustomerID", how="right")
# print(df_merged)

# df_merged = pd.merge(df_Customers, df_Orders, on="CustomerID", how="outer")
# print(df_merged)













######################### Concatination ##########################

# import pandas as pd
# df1 = pd.DataFrame({
#     'CustomerID' : [1,2,3,4,5],
#     'Name' : ['Tasleem', 'Sujal', 'Ritesh', 'Vaibhav', 'Suyash']
# })

# df2 = pd.DataFrame({
#     'CustomerID' : [6,7,8,9],
#     'Name' : ['Anshul', 'Anuj', 'Shubham', 'Shyambhavi']
# })

# df_Concat = pd.concat([df1, df2], axis=0, ignore_index=False)
# print(df_Concat)

# df_Concat = pd.concat([df1, df2], axis=1, ignore_index=True)
# print(df_Concat)










