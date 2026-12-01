mark=int(input("inter you mark:"))
if mark>0 and mark<100:
    print("valid")
    if mark>=50:
       print("pass")
    else:
       print("fail")
    if mark<100 and mark>80:
        print("A")
    elif mark>70 and mark<79:
        print("B")
    elif mark>60 and mark<69:
        print("C")
    else:
        print("D")
else:
    print("invalid")
