class bankaccount:
    def __init__(self,accountno,balance):
        self.accountno=accountno
        self.balance=balance
    def deposite(self,amount):
        self.balance+=amount
        print(self.balance)
    def withdraw(self,amount):
        self.balance-=amount
        print(self.balance)
class savingsaccount(bankaccount):  #what are the parameters passed inside the parent constructor 
                                    #same type of the parameters will also pass in the child constructor
    def __init__(self,accountno,balance,intrestrate):
        super().__init__(accountno,balance)
        self.intrestrate=intrestrate
    def add_intrestrate(self,time):
        i=(self.balance*time*self.intrestrate)/100
        self.balance+=i
        return i
c1=bankaccount(123,100000)
c1.deposite(2)
c1.withdraw(100)
c2=savingsaccount(123,100000,5)
print(c2.add_intrestrate(3))





#another example 

class employee:
    def __init__(self,emp_id,name,basic_salary,calculate_salary):
        self.emp_id=emp_id
        self.name=name
        self.basic_salary=basic_salary
    def calculate_salary(self):
        pass
class manager(employee):
    
    def __init__(self,emp_id,name,basic_salary,calculate_salary,bonous):
        
        super().__init__(emp_id,name,basic_salary,calculate_salary)
        self.bonous=bonous
        hr=0.2*self.basic_salary
        da=0.3*self.basic_salary
        pf=0.05*self.basic_salary
        print( self.basic_salary+hr+da-pf)
class developer(employee):
    def __init__(self, emp_id, name, basic_salary, calculate_salary,overtime_pay):
        self.overtime_pay=overtime_pay
        super().__init__(emp_id, name, basic_salary, calculate_salary)
        
  
    
        
            
        