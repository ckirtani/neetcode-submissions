class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]
        n=len(path)
        i=0

        while i<n:
            if path[i]=='/':
                if len(stack)==0 or (len(stack)>0 and stack[-1]!='/'):
                    stack.append(path[i])
            elif path[i]=='.' and stack[-1]=='/':
                ct=0
                while i<n and path[i]=='.':
                    ct+=1
                    i+=1
                if (i<n and path[i]!='/') or ct>=3:
                    for j in range(ct):
                        stack.append('.')
                    if i<n:
                        stack.append(path[i])
                elif ct==2:
                    if len(stack)>1:
                        stack.pop()
                        while(stack[-1]!='/'):
                            stack.pop()
            else:
                stack.append(path[i])
            i+=1
        if len(stack)>1 and stack[-1]=='/':
            stack.pop()
        return "".join(stack)

        
                
                
            



        