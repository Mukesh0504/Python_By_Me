username = "chaiaurcode"  # global scope


def func():
    # username = "chai"  # local scope
    print(username)


# print(username)
# func()


# global scope can't able to access the local scope
# but local scope can access the global scope


x = 99


def fun2(y):
    z = x + y
    return z


# print(fun2(3))
# ===========================================================


def func3():
    global x  # it is used to make changes to the global variable
    x = 55


# func3()
# print(x)
# ===================================================


def outer():
    x = 100  # if it not available here then the inner funtion used the global variable

    def inner():
        print(x)

    inner()


# outer()
# ============================================================


def outter():
    x = 200

    def innner():
        print(x)

    return innner  # it return the reference of innner fun


res = outter()
res()  # it prints the value & this concept is known as closure

# so "return innner" statement not only returns the reference of fun but also return the associated varible and all. this is also called bag theory.

# =======================================================================
# this is the example of closure

def chaiaurcode(num1):
    def innerchai(x):
        return x**num1

    return innerchai


f = chaiaurcode(2)
g = chaiaurcode(2)

print(f(4))
print(g(5))
