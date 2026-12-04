text= "python"
print(text.lower())

# 2***************************************************
text="python"
print(text.upper())

# 3*******************************************************
text="python programming"
print(text.capitalize())

# 4**********************************************************
text="python programming"
print(text.title())

# 5*********************************************************
text="python programming"
print(text.swapcase())

# 6*********************************************************
text="python programming is important" 
print(text.find("python"))

# 7**********************************************************
text="i like tea"
new_text=text.replace("tea","coffee")
print(new_text)

# 8**********************************************
language="python programmming"
print(len(language))

# 9******************************************************
s="hello"
s1=s[0::4]
print(s1)

# 10****************************************************
f_name="kumkum"
l_name="kasnia"
full_name=f_name+" "+l_name
print(full_name)

# 11**********************************************************
word="concatenate"
print("cat"in"concatenate")

# 12*****************************************************
sentence="a beatiful girl"
count=sentence.count("a")
print(count)

# 13********************************************************
s="hello"
s1=s[::-1]
print(s1)

# 14*******************************************************
text=" learning python "
print(text.strip())

# 15***********************************************************
fruit=['mango','banana','orange']
print('_'.join(['mango','banana','orange']))

# 16****************************************************************
item="book"
price=250.00
print(f"{item},{price}")

