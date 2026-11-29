from pydantic import BaseModel , ValidationError

class product(BaseModel):
    product_id : int
    name : str
    price : float
    in_stock : bool

raw_data = {
    'product_id' : '50',
    'price' : '199.99',
    'in_stock' : '1'

}

try:
    p1 = product(**raw_data)
except ValidationError as e:
    print(f'Total no of error found: {e.error_count()}')
    for err in e.errors():
        print(f'field :{err['loc']}, type : {err['type']},message : {err['msg']}')

#by Vivek dwivedi
