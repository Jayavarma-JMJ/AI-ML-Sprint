"""Module to practice Set operations on policy benefits"""

base = {"Name": "Base", "Covers": {"Hospitalization"}}
base_extended = {"Name": "Base Extended", "Covers": {"Hospitalization", "Daycare"}}
gold = {"Name": "Gold", "Covers" : {"Hospitalization", "Daycare", "Health Checkup"}}
platinum = {"Name": "Platinum", "Covers" : {"Hospitalization", "Daycare", "Health Checkup", "Overseas"}}

# Dicts(mutable) cannot be keys in sets{}/dicts{}. Hence using tuple below
policies = (base, base_extended, gold, platinum)

maternity = {"Name": "Maternity Add-On", "Covers": {"Maternity"}}
accident = {"Name": "Accident care Add-On", "Covers": {"Accident Care"}}
restoration = {"Name": "SI restoration Add-On", "Covers": {"SI restoration"}}

add_ons = (maternity, accident, restoration)

# for policy in policies:
#     print(f"{policy["Name"]} policy covers {", ".join(policy["Covers"])}")


# gold_mat_benefits_only_list = gold["Covers"] | maternity["Covers"]
# print(f"Gold + Maternity covers {", ".join(gold_mat_benefits_only_list)}")

# selected_options = (platinum, accident)
# print(f"{" + ".join(option["Name"] for option in selected_options)}")

# print(f"{sorted(platinum['Covers'] | accident["Covers"] | maternity['Covers'])}")

base_e_mat = base_extended["Covers"] | maternity["Covers"] 
gold_acci = gold["Covers"] | accident["Covers"]
print(f"A is {base_e_mat}")
print(f"B is {gold_acci}")
print(f"Union A|B is {base_e_mat | gold_acci}")
print(f"Difference A-B is {base_e_mat - gold_acci}")
print(f"Difference B-A is {gold_acci - base_e_mat}")
print(f"Intersection A&B is {base_e_mat & gold_acci}")
print(f"Symmetric Difference A^B is {base_e_mat ^ gold_acci}")