from square import say_hello
def hello():
    print(say_hello('Joseph'))
hello()

s = "If Comrade Napoleon says it, it must be right."
a = [100, 300, 400]

def foo(args):
    print(f'args = {args}')
    
class Foo:
    pass

if (__name__ == "__main__" ):
    print('executing standalone script')
    print(s)    
    print(a)    
    foo('Jay!') 
    z = Foo()
    print(z)   