for i in range(5):
    

 x={
    "what is your name" :  " my name is pythonbot",
    "how are you" : "i m good what about u ",
    "WHAT IS YOUR AGE" : "I M 20 YRS OLD" ,
    "hi" : "hi how are u",
    "whats up" : "i m doing great what about you"
 }  

    
 question= input("ask a question")
 answer=x.get(question,"i am working on your querry and will respond shorttly")

print( answer)
