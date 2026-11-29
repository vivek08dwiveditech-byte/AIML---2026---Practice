def full_name(first_name:str,last_name:str) -> str:
    return first_name.title() + " " + last_name.title()

print(full_name('Vivek','Dwivedi'))

def add (a:int,b:int) -> int:
    return a + b
print(add(20,50))

def two_num(a:int,b:str) -> str:
    return a+b
print(two_num('25','Ram'))

"""
Types of typehint
1.str
2.int
3.bool
4.float
5.bytes

"""
def get_item(item_a:str,item_b:int,item_c:float,item_d:bool,item_e:bytes):
    return item_a,item_b,item_c,item_d,item_e
print(get_item('Vivek',31,71.5,True,b'D'))

from typing import Any

def fun(a:Any):
    return a
print(fun(2.3))

def generic_type(item_a:list[str],item_b:tuple[int,int,int],item_c:set[bytes],item_d:dict[str,str]):
    return item_a,item_b,item_c,item_d
print(generic_type(['Vivek'],(31,54,98),{b'a'},{'age','31'}))

#union

def name(info:str|int):
    return info
print(name(25))
    

from collections.abc import Iterable
def test(item:Iterable[int]):
    for i in item:
        print(i)
test([25])