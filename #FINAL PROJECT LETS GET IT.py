#FINAL PROJECT LETS GET IT 
#GroupName= Dynamic Duo
#GroupMembers= Mthandazo Moyo, William Cheryy


#Module1: Employee infomation 
#Member: Mthandazo 
def input_employee_infom():
    print("--- Enter Employee Information ---")
#employee information 

    first_name= input("Enter your first name: ")
    last_name= input ("Enter your last name: ")
    id_num= input("Enter your employee ID number: ")

#payrate
    while True: 
        try:
            pay_rate=float(input("Enter your hourly pay rate in ($): "))
            if pay_rate >0:
                break
            else:
                print("Error: payrate cant be negetative")
        except ValueError:
            print("Number invalid, enter something valid")
        

#hours worked 

    while True:
        try:
            hours=float(input("Enter your hours worked this week: "))
            if hours < 0:
                print("Error: hours worked cannot be under 0. Please try again.")
            elif hours> 80:
                print("Caution:We discourage working over 80 hours!: ")
                print("Please verify your hours")
                confirm=input("Is the number of hours correct? (Y/N)")
                if confirm == "Y":
                    break
            else:
                break
        except ValueError:    #is incase the synax we put in is wrong
            print("Please enter a valid number of hours.")

#Dependents
    while True:
        try:
            dependents=int(input("Enter the number of dependents: "))
            if dependents < 0:
                print(" You cant select a number of dependents under 0. Please try again")
            else:
                break
        except ValueError:  #is incase the synax we put in is wrong
            print(" Please enter a valid number of dependents")

# Employee data 
    employee = {
        'first_name': first_name,
        'last_name': last_name,
        'id_num': id_num,
        'dependents': dependents,
        'hours': hours,
        'pay_rate': pay_rate
    }
    
    return employee
 
#### MODULE 2: Calculations 
#Member: Mthandazo 

#calculations 

def calculate_gross_pay(hours,pay_rate):
    regular_hours_limit=40
    if hours <= regular_hours_limit:
        gross_pay = hours * pay_rate
        overtime_hours= 0
        regular_hours = hours 
    
    else: 
        regular_hours = regular_hours_limit
        overtime_hours=hours-regular_hours_limit
        regular_pay=regular_hours_limit*pay_rate
        overtime_pay = overtime_hours * (pay_rate *1.5)
        gross_pay = regular_pay + overtime_pay

    return gross_pay,regular_hours,overtime_hours

def calculate_taxes(gross_pay):
# calculates state and federal taxes

    state_tax_rate = gross_pay * 0.056
    federal_tax_rate = gross_pay * 0.079
    total_tax_rate = state_tax_rate + federal_tax_rate

    #Net pay 
    net_pay = gross_pay - total_tax_rate

    return state_tax_rate, federal_tax_rate, total_tax_rate, net_pay 


#MODULE 3 Output and display
#Member: Mthandazo 
#Payroll display
def display_payroll(employee): 
    """Displays payroll information on screen"""
    
    print(f"\n--- PAYROLL RESULTS ---")
    print(f"Name: {employee['first_name']} {employee['last_name']}")
    print(f"ID: {employee['id_num']}")
    print(f"Dependents: {employee['dependents']}")
    print(f"\nHours:")
    print(f"  Regular: {employee['regular_hours']}")
    print(f"  Overtime: {employee['overtime_hours']}")
    print(f"  Pay Rate: ${employee['pay_rate']}")
    print(f"\nPay:")
    print(f"  Gross Pay: ${employee['gross_pay']:.2f}")
    print(f"  State Tax: ${employee['state_tax']:.2f}")
    print(f"  Federal Tax: ${employee['federal_tax']:.2f}")
    print(f"  NET PAY: ${employee['net_pay']:.2f}")

#Function 2

def save_to_file(employee_list):

    file = open("payroll_results.txt", "w")
    file.write("PAYROLL REPORT\n\n")
    file.write("="*50+"\n\n")
    
    for emp in employee_list:
        file.write(f"Name: {emp['first_name']} {emp['last_name']}\n") 
        file.write(f"ID: {emp['id_num']}\n")  
        file.write(f"Dependents: {emp['dependents']}\n") 
        file.write(f"Hours: {emp['hours']}\n")
        file.write(f"Pay Rate: ${emp['pay_rate']:.2f}\n")  
        file.write(f"Gross Pay: ${emp['gross_pay']:.2f}\n")
        file.write(f"State Tax: ${emp['state_tax']:.2f}\n")
        file.write(f"Federal Tax: ${emp['federal_tax']:.2f}\n")
        file.write(f"Net Pay: ${emp['net_pay']:.2f}\n\n")
      
    file.close()
    print("\nResults saved to payroll_results.txt")

##Extra module 
#Member: Mthandazo 

def main():
    print("="*50)
    print("DYNAMIC DUO PAYROLL")
    employee_list=[]

# process employees
    while True: 
        print(len(employee_list))
    #Module 1 information 
        employee=input_employee_infom()

#Module 2 information
        gross_pay, regular_hours,overtime_hours= calculate_gross_pay(
            employee['hours'], 
            employee['pay_rate']    
        )

    #calculate tax
        state_tax, federal_tax, total_tax, net_pay=calculate_taxes(gross_pay)

    #calculated values 
        employee['regular_hours']= regular_hours
        employee['overtime_hours']=overtime_hours
        employee['gross_pay']=gross_pay
        employee['state_tax']=state_tax
        employee['federal_tax']=federal_tax
        employee['total_tax']=total_tax
        employee['net_pay']=net_pay

    #module 3 information 
        display_payroll(employee)
        employee_list.append(employee)

    #redo 
        another=input(" Would you like to add another employee? (Y/N):")
        if another== "N" or another== "n":
            break

    #save results 
    save_to_file(employee_list)

    #end 
    print("Total employees:",len(employee_list))
    print("Thank you for using Dynamic Duo Payroll")
    
if __name__=="__main__":
    main()




    










