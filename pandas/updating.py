# import pandas as pd
# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
#     "Salary" : [50000, 60000, 45000, 52000, 49000, 70000, 48000, 58000],
#     "Performing_Score" : [85, 90, 78, 92, 88, 95, 80, 89]
# }
# df = pd.DataFrame(data)

# df.loc[0, 'Salary'] = 55000
# print(df)






# import pandas as pd
# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
#     "Salary" : [50000, 60000, 45000, 52000, 49000, 70000, 48000, 58000],
#     "Performing_Score" : [85, 90, 78, 92, 88, 95, 80, 89]
# }
# df = pd.DataFrame(data)
# df['Salary'] = df['Salary'] * 1.05
# print(df)









####################### Removing Data ###################

# import pandas as pd
# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
#     "Salary" : [50000, 60000, 45000, 52000, 49000, 70000, 48000, 58000],
#     "Performance_Score" : [85, 90, 78, 92, 88, 95, 80, 89]
# }
# df = pd.DataFrame(data)
# print(df)
# df.drop(columns=["Performance_Score"], inplace=True)
# print(df)











################## Handling Missing Data ##################
# import pandas as pd
# data = {
#     "Name" : ['Tasleem', None, 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, None, 27, 28, 26, 30, 22, 40],
#     "Salary" : [50000, None, 45000, 52000, 49000, 70000, 48000, 58000],
#     "Performance_Score" : [85, None, 78, 92, 88, 95, 80, 89]
# }
# df = pd.DataFrame(data)
# print(df.isnull())
# print(df.isnull().sum())









# import pandas as pd
# data = {
#     "Name" : ['Tasleem', None, 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, None, 27, 28, 26, 30, 22, 40],
#     "Salary" : [50000, None, 45000, 52000, 49000, 70000, 48000, 58000],
#     "Performance_Score" : [85, None, 78, 92, 88, 95, 80, 89]
# }
# df = pd.DataFrame(data)
# print(df)
# df.dropna(axis=0, inplace=True)
# print(df)









# import pandas as pd
# data = {
#     "Name" : ['Tasleem', None, 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, None, 27, 28, 26, 30, 22, 40],
#     "Salary" : [50000, None, 45000, 52000, 49000, 70000, 48000, 58000],
#     "Performance_Score" : [85, None, 78, 92, 88, 95, 80, 89]
# }
# df = pd.DataFrame(data)
# print(df)
# df.fillna(0, inplace=True)
# df.loc[1, 'Salary'] = 50000
# df['Age'].fillna(df['Age'].mean(), inplace=True)
# df["Salary"].fillna(df['Salary'].mean(), inplace=True)
# print(df)









############### Interpolation #############
# Missing value mein estimation value fill kar sakte hain
 
# import pandas as pd
# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, None, 27, 28, 26, 30, 22, 40],
#     "Salary" : [50000, None, 45000, 52000, 49000, 70000, 48000, 58000],
#     "Performance_Score" : [85, None, 78, 92, 88, 95, 80, 89]
# }
# df = pd.DataFrame(data)
# #linear, polynomial, time
# # df.interpolate(method="linear", axis=0, inplace=True)
# # print(df)








# linear
# import pandas as pd
# data = {
#     "Time" : [1,2,3,4,5],
#     "Value" : [10, None, 30, None, 50]
# }
# df = pd.DataFrame(data)
# print('Before Interpolation')
# print(df)

# df['Value'] = df['Value'].interpolate(method="linear")
# print('After Interpolation')
# print(df)












