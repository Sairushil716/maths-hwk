userint=int(input("Enter your wage."))
tax=0
calctax=0

if userint<20500:
    calctax=userint-20500
    tax=tax+(0.1264*20500)
elif userint>20500 and userint<30500:
    calctax=userint-30500
    tax=tax+(0.19*30500)
elif userint>30500 and userint<50400:
    calctax=userint-30500
    tax=tax+(0.19*30500)
elif userint>50400 and userint<88200:
    calctax=userint-50400
    tax=tax+(0.3025*50400)
elif userint>88200 and userint<150000:
    calctax=userint-88200
    tax=tax+(0.42*88200)
elif userint>150000:
    calctax=userint-30500
    tax=tax+(0.44*userint)


print(tax)