def solution(instructions):
    acc = 2026
    for line in instructions:
        instruction = line.split()
        left,sign,right = instruction[2],instruction[3],instruction[4]
        
        if "if"in instruction:
            #Parse Condition
            condition, value =instruction[-2], instruction[-1]
            match condition:
                case ">":
                    if acc < int(value):
                        continue
                case "<":
                    if acc > int(value):
                        continue
        if left == "acc":
            match sign:
                case "+":
                    acc += int(right)
                    continue
                case "-":
                    acc -= int(right)
                    continue
        elif right == "acc":
            match sign:
                case "+":
                    acc += int(right)
                    continue
                case "-":
                    acc = int(left) - acc
                    continue
            
       
    return acc
        
    
    

with open("input.txt","r") as file:
    instructions = []
    for line in file:
        instructions.append(line.strip())
print(solution(instructions))