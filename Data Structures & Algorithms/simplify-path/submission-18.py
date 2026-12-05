class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]
        path+='/'
        curr=""
        
        for ch in path:
            if ch=='/':
                if curr=="..":
                    if len(stack)>0:
                        stack.pop()
                elif curr!='' and curr!='.':
                    stack.append(curr)
                curr=""
            else:
                curr+=ch
        return "/"+"/".join(stack)

        
                
                
            



        