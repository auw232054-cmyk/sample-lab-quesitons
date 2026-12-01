def student_result(name, *marks):
    
    if  marks==():
        print("mark is not provided")
        return
    total=0
    total=sum(marks)
    average=total/len(marks)
    if average<50:
        status='faile'
    else:
        status='pass'
    
    return {'name':name,
            'total':total,
            'average':average,
            'status':status
            }

print(student_result('mina',100,98,100))
