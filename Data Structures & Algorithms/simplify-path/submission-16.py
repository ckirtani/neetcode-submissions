class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]
        path+='/'
        n=len(path)
        curr=""
        
        for ch in path:
            if len(stack)==0:
                stack.append(ch)
            elif ch=='/':
                if curr=="..":
                    if len(stack)>1:
                        stack.pop()
                        while stack[-1]!='/':
                            stack.pop()
                elif curr!='' and curr!='.':
                    for t in curr:
                        stack.append(t)
                    stack.append('/')
                curr=""
            else:
                curr+=ch
        if len(stack)>1 and stack[-1]=='/':
            stack.pop()
        return "".join(stack)

        
                
                
            



        