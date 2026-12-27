
def calculate_payroll(employees):

    names = []
    basics = []
    allowances = []
    deductions = []
    taxes = []
    nets = []

    rows = []

    # Calculate salary for each employee
    for employee in employees:

        name = employee["name"].strip().title()
        basic = float(employee["basic"])
        allowance = float(employee["allowance"])
        deduction = float(employee["deduction"])

        # Salary calculations
        gross = basic + allowance
        taxable = gross - deduction

        # Tax brackets (same as original code)
        if taxable <= 500:
            rate = 0
        elif taxable <= 1000:
            rate = 0.05
        elif taxable <= 2000:
            rate = 0.10
        else:
            rate = 0.15

        tax = taxable * rate
        net = taxable - tax

        # Store data in lists
        names.append(name)
        basics.append(basic)
        allowances.append(allowance)
        deductions.append(deduction)
        taxes.append(tax)
        nets.append(net)

    # Create payroll report
    for i in range(len(names)):

        rows.append({
            "Name": names[i],
            "Basic": basics[i],
            "Allow.": allowances[i],
            "Deduct.": deductions[i],
            "Tax": taxes[i],
            "Net": nets[i]
        })

    # Calculate total payroll
    total_net = 0

    for i in range(len(names)):
        total_net += nets[i]

    average_net = total_net / len(names)

    # Find highest paid employee
    highest = max(nets)
    index = nets.index(highest)

    highest_name = names[index]

    return rows, total_net, average_net, highest_name, highest
