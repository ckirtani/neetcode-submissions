class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]
        path+='/'
        n=len(path)
        curr=""
        
        for ch in path:
            if ch=='/':
                if curr=="..":
                    if len(stack)>0:
                        stack.pop()
                        #stack.pop()
                elif curr!='' and curr!='.':
                    stack.append(curr)
                    #stack.append('/')
                curr=""
            else:
                curr+=ch
        if len(stack)>1 and stack[-1]=='/':
            stack.pop()
        return "/"+"/".join(stack)

        
                
                
            



        