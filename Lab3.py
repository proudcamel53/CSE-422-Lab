#task1
input_file=open("input.txt","r")
output_file=open("output.txt","w")
pool=input_file.readline().strip().split(",")
target_sequence=input_file.readline().strip()
temp_studentID=input_file.readline().split()
studentID=[]
for i in temp_studentID:
    studentID.append(int(i)) #converting studentID to integers
weights=[]
i=len(target_sequence)
while i>0:
    weights.append(int(studentID[len(studentID)-i])) # in the first iteration if len(studentID) is 8 and len(target_sequence) is 4, then studentID[8-4]=studentID[4] will be appended to weights
    i-=1
def utility(gene,target_sequence,weights):
    utility =0
    for i in range(len(gene)):
        if i<=len(target_sequence)-1: #if len(gene) and len(target_sequence) are equal, then this condition will be true for all i
            utility-=weights[i]*abs(ord(gene[i])-ord(target_sequence[i]))
        else: 
            utility-=ord(gene[i])#if len(gene) is greater then 1, then we are using the simplified version of 1*(abs(ord(gene[i])-0)
    return utility
def minimax(pool,gene,depth,maximizing,alpha,beta):
    if pool==[]:
        return utility(gene,target_sequence,weights),gene
    if maximizing:
        max_utility=float('-inf')
        best_gene=""
        for i in range(len(pool)):
            temp=pool.copy() #creating copy of pool to avoid changing the original pool 
            temp.pop(i) #removing the i-th element from the pool
            new_gene=gene+pool[i]
            gene_utility,candidate_sequene=minimax(temp,new_gene,depth+1,False,alpha,beta)
            if gene_utility>max_utility: 
                max_utility=gene_utility
                best_gene=candidate_sequene
            alpha=max(alpha,gene_utility)
            if alpha>=beta:
                break
        return max_utility,best_gene
    else:
        min_utility=float('inf')
        best_gene=""
        for i in range(len(pool)):            
            temp=pool.copy() #creating copy of pool to avoid changing the original pool
            temp.pop(i) #removing the i-th element from the pool
            new_gene=gene+pool[i]
            gene_utility,candidate_sequene=minimax(temp,new_gene,depth+1,True,alpha,beta)          
            if gene_utility<min_utility: 
                min_utility=gene_utility   
                best_gene=candidate_sequene
            beta=min(beta,gene_utility)
            if alpha>=beta:
                break
        return min_utility,best_gene
best_utility,best_sequence=minimax(pool,"",0,True,float('-inf'),float('inf'))
output_file.write(f"Best gene sequence generated:{best_sequence}\n")
output_file.write(f"Utility score:{best_utility}")




#Task2
input_file=open("input.txt","r")
output_file=open("output.txt","w")
pool=input_file.readline().strip().split(",")
pool.append("S")  # Adding the booster factor 'S' to the pool
target_sequence=input_file.readline().strip()
temp_studentID=input_file.readline().strip().split()
studentID=[]
for i in temp_studentID:
    studentID.append(int(i)) #converting studentID to integers
weights=[]
i=len(target_sequence)
while i>0:
    weights.append(int(studentID[len(studentID)-i])) # in the first iteration if len(studentID) is 8 and len(target_sequence) is 4, then studentID[8-4]=studentID[4] will be appended to weights
    i-=1
def utility(gene,target_sequence,weights):
    utility=0
    for i in range(len(gene)):
            if i<=len(target_sequence)-1: #if len(gene) and len(target_sequence) are equal, then this condition will be true for all i
                utility-=weights[i]*abs(ord(gene[i])-ord(target_sequence[i]))           
            else: 
                utility-=ord(gene[i])#if len(gene) is greater then 1, then we are using the simplified version of 1*(abs(ord(gene[i])-0)
    return utility
def booster_utility(gene,target_sequence,weights,studentID,booster_index):
    booster_utility=0
    new_weights=weights.copy()
    for i in range(booster_index,len(new_weights)): #Loops through weights, from the index whre "S" was found
        if len(studentID)>=2: #checking if studentID has at least 2 digits
            new_weights[i]*=int(str(studentID[0])+str(studentID[1]))/100 #new_weights[i] is multiplied by the first 2 digit of studentID / 100
    #same as the utility function
    for i in range(len(gene)):
        if i<=len(target_sequence)-1:
            booster_utility-=new_weights[i]*abs(ord(gene[i])-ord(target_sequence[i]))
        else:
            booster_utility-=ord(gene[i])
    return booster_utility    
def booster_minimax(pool,gene,depth,maximizing,alpha,beta,flag=False,booster_index=None):
    if pool==[]:
        if flag: #If flag is true meaning "S" was found 
            return booster_utility(gene,target_sequence,weights,studentID,booster_index),gene 
        else: # If flag is false meaning "S" was not found
            return utility(gene,target_sequence,weights),gene
    if maximizing:
        max_utility=float('-inf')
        best_gene=""
        for i in range(len(pool)):
            temp=pool.copy() #creating copy of pool to avoid changing the original pool 
            temp.pop(i) #removing the i-th element from the pool
            new_gene=gene+pool[i] #saving the gene sequence along the way to the terminal point 
            temp_flag=flag 
            temp_index=booster_index
            if pool[i]=="S":
                temp_index=len(gene) # the len of gene should be the index where s was found
                temp_flag=True
            gene_utility,candidate_sequene=booster_minimax(temp,new_gene,depth+1,False,alpha,beta,temp_flag,temp_index)
            if gene_utility>max_utility: 
                max_utility=gene_utility
                best_gene=candidate_sequene
            alpha=max(alpha,gene_utility)
            if alpha>=beta:
                break
        return max_utility,best_gene
    else:
        min_utility=float('inf')
        best_gene=""
        for i in range(len(pool)):            
            temp=pool.copy() #creating copy of pool to avoid changing the original pool
            temp.pop(i) #removing the i-th element from the pool
            new_gene=gene+pool[i]
            temp_flag=flag
            temp_index=booster_index
            if pool[i]=="S":
                temp_index=None # not updating because player 2 does not use the booster factor
                temp_flag=False 
            gene_utility,candidate_sequene=booster_minimax(temp,new_gene,depth+1,True,alpha,beta,temp_flag,temp_index)     
            if gene_utility<min_utility: 
                min_utility=gene_utility   
                best_gene=candidate_sequene
            beta=min(beta,gene_utility)
            if alpha>=beta:
                break
        return min_utility,best_gene
pool1=pool.copy()
pool1.remove("S") 
utility_score,gene_sequence=booster_minimax(pool1,"",0,True,float('-inf'),float('inf'))  
booster_utility_score,booster_gene_sequence=booster_minimax(pool,"",0,True,float('-inf'),float('inf'))
print(utility_score,booster_utility_score)
if utility_score>booster_utility_score: 
    output_file.write("NO\n")
    output_file.write(f"With special nucleotide\n")
    output_file.write(f"Best gene sequence generated:{booster_gene_sequence}\n")
    output_file.write(f"Utility score:{booster_utility_score}")
else:
    output_file.write("YES\n")
    output_file.write(f"With special nucleotide\n")
    output_file.write(f"Best gene sequence generated:{booster_gene_sequence}\n")
    output_file.write(f"Utility score:{booster_utility_score}")

