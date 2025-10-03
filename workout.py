'''def read():
    venue_list=[]
    #open("venue.txt","x")
    f=open("venue.txt","w")
    f.write("halla,500,100")
    
    with open ("venue.txt","r")as f:
        for line in f:
            line=line.strip().split(",")
            if len(line)>=3:
                dic={}
                dic["name"]=line[0]
                dic["num"]=line[1]
                dic["cost"]=line[2]
                venue_list.append(dic)
    return venue_list
venues=read()
print(venues)
'''

