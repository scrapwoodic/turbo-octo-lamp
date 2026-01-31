with open("D:/filehandling.txt",'w') as ssm:
    print("hello")
    ssm.write("Sarnendu mahapatara singha")
    ssm.close()

with open("D:/filehandling.txt",'a') as ssm:
    ssm.write("Neeraj the great")
    ssm.close()

with open("D:/filehandling.txt",'r') as ssm:
    print(ssm.read())
    ssm.close()

with open("D:/filehandling.txt",'w+') as ssm:
    print(ssm.read())
    ssm.close()

with open("D:/filehandling.txt",'r+') as ssm:
    print(ssm.read())
    ssm.close()