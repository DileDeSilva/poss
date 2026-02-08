class pos:
    def __init__(self):
        self.product=[]
        self.customer=[]
        self.invoice=[]
        self.payment_history=[]

    def product_mgt(id,name,unit_price,qty):
        self.product.append({"id":id,"name":name,"unit_price":unit_price,"quantity":qty})
        return (f"product id {id}, {name}")
    