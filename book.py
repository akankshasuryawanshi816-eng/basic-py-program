books=[]
while True:
    c=input("1.add 2.view 3.exit:")
    if c=="1": books.append(input("books:"))
    elif c=="2": print(books)
    else: break
