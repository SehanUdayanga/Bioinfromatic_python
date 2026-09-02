try:
    db={"name":"john","age":25}
    key=input("Enter the key")
    print(db[key])
    
    arr = [1,2,3]
    arr[1]
except KeyError:
    print("There is a error key you provided")
except IndexError:
    print("There is a index out of bound error")
except:
    print("Error")
else:
    print("program successful")
finally:
    print("program end")