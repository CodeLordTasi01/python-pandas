# import pandas as pd

# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
#     "City" : ['Akbarpur', 'Surat', 'Kanpur', 'Gajner', 'Auraiya','Akbarpur','Kidwai Nagar','Rura'],
#     "Mobile No" : [9578963214, 6587416325, 8578963217, 9965478525, 9689546321, 6356849536, 2585634785, 6987456345],
#     "Roll No" : [100,101,102,103,104,105, 106, 107],
#     "Section" : ["2A","2C","2B","2A",'3A', '4C','3F', '5B'],
#     "Grade" : ["First","Second","Third","First",'Second','Fourth','Second','Fifth'],
#     "Batch No" : [31, 32, 33, 34,35, 36, 37, 38],
#     "CGPA" : [7.88, 7.79, 8.25, 6.1, 7.7, 7.5, 8.2, 6.5]
# }

# df = pd.DataFrame(data)
# print(df)

# df.to_csv("output.csv", index = False)
# df.to_excel("output.xlsx", index = False)
# df.to_json("output.json", index = False)





# Head (n) // first n number of rows return karega
# tail bydefault last ke 5 rows return karega
# Head and tail method
# import pandas as pd
# df = pd.read_json("output.json")
# print("Display 7 rows of first : ")
# print(df.head(7))
# print("Display 6 rows of last : ")
# print(df.tail(6))





# import pandas as pd
# df = pd.read_excel("output.xlsx")
# print("Display 7 rows of first : ")
# print(df.head(7))
# print("Display 6 rows of last : ")
# print(df.tail(6))





# import pandas as pd
# df = pd.read_csv("output.csv")
# print("Display 7 rows of first : ")
# print(df.head(7))
# print("Display 6 rows of last : ")
# print(df.tail(6))






# import pandas as pd
# df = pd.read_csv("output.csv")
# print("Display 5 rows of first : ")
# print(df.head()) #jab (n) nahin dete hain to by default 5 starting row show karne ke liye
# print("Display 5 rows of last : ")
# print(df.tail()) #last se rows show karne ke liye






# # Info method
# import pandas as pd
# df = pd.read_csv("output.csv")
# print("Displaying the info of the data set : ")
# print(df.info())




# import pandas as pd
# df = pd.read_excel("output.xlsx")
# print(df.info())







# Describe Method 
# import pandas as pd

# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
#     "City" : ['Akbarpur', 'Surat', 'Kanpur', 'Gajner', 'Auraiya','Akbarpur','Kidwai Nagar','Rura'],
#     "Mobile No" : [9578963214, 6587416325, 8578963217, 9965478525, 9689546321, 6356849536, 2585634785, 6987456345],
#     "Roll No" : [100,101,102,103,104,105, 106, 107],
#     "Section" : ["2A","2C","2B","2A",'3A', '4C','3F', '5B'],
#     "Grade" : ["First","Second","Third","First",'Second','Fourth','Second','Fifth'],
#     "Batch No" : [31, 32, 33, 34,35, 36, 37, 38],
#     "CGPA" : [7.88, 7.79, 8.25, 6.1, 7.7, 7.5, 8.2, 6.5]
# }

# df = pd.DataFrame(data)
# print("Sample of data frame : ")
# print(df)

# print("\nDescriptive Data Frame : ")
# print(df.describe())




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
# print("Actual Data Sets : ")
# print(df)

# print("shapes : ")
# print(df.shape)

# print("Column Name : ")
# print(df.columns)






# import pandas as pd
# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
#     "City" : ['Akbarpur', 'Surat', 'Kanpur', 'Gajner', 'Auraiya','Akbarpur','Kidwai Nagar','Rura'],
#     "Mobile No" : [9578963214, 6587416325, 8578963217, 9965478525, 9689546321, 6356849536, 2585634785, 6987456345],
#     "Roll No" : [100,101,102,103,104,105, 106, 107],
#     "Section" : ["2A","2C","2B","2A",'3A', '4C','3F', '5B'],
#     "Grade" : ["First","Second","Third","First",'Second','Fourth','Second','Fifth'],
#     "Batch No" : [31, 32, 33, 34,35, 36, 37, 38],
#     "CGPA" : [7.88, 7.79, 8.25, 6.1, 7.7, 7.5, 8.2, 6.5]
# }
# df = pd.DataFrame(data)
# column = df["Name"]
# column = df["Name"] + " - " + df["Age"].astype(str)
# print(column)

# filtered_Rows = df[df["Age"] < 30]
# print(filtered_Rows)





# import pandas as pd
# df = pd.read_csv("output.csv")
# column = df["Name"]
# print(column)

# filtered_Rows = df[df["Age"] < 30]
# print(filtered_Rows)






# import pandas as pd
# df = pd.read_csv("output.csv")
# filtered_Rows = df[(df["Age"] < 30) & (df["CGPA"] > 8)]
# print(filtered_Rows)






################# Advance Pandas ######################

# import pandas as pd
# data = {
#     "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
#     "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
#     "City" : ['Akbarpur', 'Surat', 'Kanpur', 'Gajner', 'Auraiya','Akbarpur','Kidwai Nagar','Rura'],
#     "Mobile No" : [9578963214, 6587416325, 8578963217, 9965478525, 9689546321, 6356849536, 2585634785, 6987456345],
#     "Roll No" : [100,101,102,103,104,105, 106, 107],
#     "Section" : ["2A","2C","2B","2A",'3A', '4C','3F', '5B'],
#     "Grade" : ["First","Second","Third","First",'Second','Fourth','Second','Fifth'],
#     "Batch No" : [31, 32, 33, 34,35, 36, 37, 38],
#     "CGPA" : [7.88, 7.79, 8.25, 6.1, 7.7, 7.5, 8.2, 6.5]
# }
# df = pd.DataFrame(data)
# print(df)

# df["Selection"] = [True, True, False, True, False, False, True, True]
# print("After Adding Column : ")
# print(df)







import pandas as pd
data = {
    "Name" : ['Tasleem', 'Sujal', 'Vaibhav', 'Suyash','Ritesh','Harsh','Shyambhavi','Anshul'],
    "Age" : [25, 23, 27, 28, 26, 30, 22, 40],
    "Salary" : [50000, 60000, 45000, 52000, 49000, 70000, 48000, 58000],
    "Performing_Score" : [85, 90, 78, 92, 88, 95, 80, 89]
}
df = pd.DataFrame(data)
# print(df)
# print("\n")
# df["Bonus"] = df['Salary'] * 0.1
# print(df)



#using insert()

#kis index me karna hai, column name kya hai, data kya hai
# df.insert(0, "Employee ID", [10,20,30,40,50,60,70,80])
# print(df)