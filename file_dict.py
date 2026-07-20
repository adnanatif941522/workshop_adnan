fp=open("element.txt","r")
fp.write("I am a Python Trainer with experience in teaching beginners as well as advanced learners. I specialize in Python programming, object-oriented programming (OOP), data structures and algorithms (DSA), web development using Django and Flask, automation, data analysis, and API development. I am passionate about helping students and professionals build strong programming skills through practical, hands-on learning. I also provide training on real-world projects, interview preparation, coding best practices, and career guidance in software development. My goal is to make programming simple, engaging, and industry-relevant for every learner.")

fp.seek(0)
x=fp.readlines()
print(x)

dict={}
for i in x:
    element=i.split()
    for j in element:
        dict[j]
