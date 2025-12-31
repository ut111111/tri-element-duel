# Tri elemental duel
# 1) Body I\O
# 2) input output of player and computer -DONE
# 3) Matrix -DONE
# 4) File I\O

from random import randint
from functools import reduce

def body():
    print("welcome to the game")
    score=[0]
    streak=[1]
    while True:
        print(streak)
     
        try:
         inpt_1=int(input(" press 1 to start :  \n press 2 to quit the game : \n press 3 to view high score : \n press 4 to view streak : \n"))



         if inpt_1==1:          
            inpt_2=data()

            if inpt_2==0:
               
               print("Draw")
               streak.append(0)
               score.append(0)


            elif inpt_2==1:
               
               score.append(10)
               streak.append(1)
               print("you win")
               
            
            else:
               score.append(-10)
               streak.append(0)
               print("you loose")
             
         elif inpt_1==3:
            print(reduce(lambda x,y:x+y,score))
         
         elif inpt_1==4:
            if 0 in streak:
               streak.clear()
               print(0)
            else :
               print(reduce(lambda x,y:x+y,streak))
        


         else:
            break
        except:raise ValueError

    
    
def data():
    option_list=["Snake","Water","Gun"]


    '''Player_choice'''
    inpt_player_dummy=int(input("Enter the number \n1) Snake  \n 2) Water  3) Gun \n  "))
    player_index=inpt_player_dummy-1
    player_choice=option_list[player_index]
    print(f"Your choice: {player_choice}")
    
    
    '''Computer_choice'''
    random_index=randint(0,2)
    print(f"computer choice :{option_list[random_index]}")
   
    


    mtrx=[
    
        [0, 1, -1],
        [-1, 0, 1],
        [1, -1, 0]
    ]      
    row=mtrx[player_index]
    row_column=row[random_index]
    return row_column


            
body()         
               
            
        
        

