class Solution:
    def simplifyPath(self, path: str) -> str:
        count_period=0
        count_slash=0
        out=""
        for ch in path:
            if ch=='.':
                if count_slash>0:
                    if len(out)==0 or (len(out)>0 and out[-1]!='/'):
                        out+='/'
                    #out+='/'
                    count_slash=0
                count_period+=1
            elif ch=='/':
                if count_period==2:
                    if len(out)-2>=0:
                        truncate=len(out)-2
                        for j in range(len(out)-2, -1, -1):
                            if out[j]=='/':
                                truncate=j
                                break
                        out=out[0:truncate+1]
                    count_period=0
                elif count_period>=3:
                    for j in range(count_period):
                        out+='.'
                    count_period=0
                count_period=0
                count_slash+=1
            else:
                if count_slash>0:
                    if len(out)==0 or (len(out)>0 and out[-1]!='/'):
                        out+='/'
                    count_slash=0
                if count_period>0:
                    for j in range(count_period):
                        out+='.'
                    count_period=0
                out+=ch
        if count_period==1 and out[-1]!='/':
            out+='.'
        elif count_period>2:
            for j in range(count_period):
                out+='.'
        elif count_period==2:
            if len(out)-2>=0:
                truncate=len(out)-2
                for j in range(len(out)-2, -1, -1):
                    if out[j]=='/':
                        truncate=j
                        break
                out=out[0:truncate+1]
            count_period=0

        if len(out)>1 and out[-1]=='/':
            out=out[0:len(out)-1]
        return out
                
                
            



        