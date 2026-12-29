
invited_names = ["Aang","Zuko","Appa","Katara","Sokka","Momo","Uncle Iroh","Toph"]
tem = f"Dear name \nYou are invited to my birthday this Saturday.\nHope you can make it!\nAngela"
#
# def letter():
#         for i in invited_names:
#             letter = tem.replace("name", i)
#             print(letter)
#
# # with open("/Users/mak/Downloads/Mail Merge Project Start/Output/ReadyToSend/example.txt") as file:
# #     contents= file.read()
# #     print(contents)


file_sample_name = "letter_for_name.txt"

def file_name():
    for i in invited_names:
        letter = tem.replace("name", i)
        x = file_sample_name.replace("name",i)
        with open(x, "w", encoding="utf-8") as file:
            file.write(letter)
file_name()


