def analyse_marks(marks):
    highest=max(marks)
    lowest=min(marks)
    total=sum(marks)
    average=total/len(marks)
    for mark in marks:
      if mark<50:
        print(marks,"fail")
      else:
        print(marks,"pass")

      return highest,lowest,total,average


print(analyse_marks([78, 45, 82, 39, 67, 50, 91]))