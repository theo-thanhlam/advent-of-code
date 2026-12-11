import time
def solution(seed, start, length)->str:
    size = 1
    idx = 0
    
    while len(seed)< start+length:
       window = seed[idx:size+idx]
       seed += window[::-1]
       size+= 1
       idx += 1
       
    return seed[start-1:start-1+length]
        
        
    

with open('input.txt','r') as file:
    lines = file.readlines()
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])
    print(solution(seed,start,length))
    
