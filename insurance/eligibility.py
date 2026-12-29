"""Module checks for Health Insurance eligibility"""
import sys


class InvalidHistory(Exception):
    pass

class InvalidAge(Exception):
    pass

class InvalidSI(Exception):
    pass

max_age = 60
max_si = 50
valid_SI = {1,2,5,10,15,25,50}

# SI eligiblility per age bracker. AGE_TIERS = ((min_age, max_age, eligible_si))
AGE_TIERS = (
    (0, 30, 50),
    (31, 45, 25),
    (46, 60, 10)
)

def main():
    try:
        age = process_age(input("Age (in yrs): "))
        alcoholic = process_alcohol(input("Alcoholic [y/n]: "))
        req_si = process_si(input("Coverage required(in Lakhs: 1,2,5,10,15,25,50): "))
    except (InvalidAge, InvalidHistory, InvalidSI) as e:
        print(f"{e}")
        sys.exit()
   
    if eligibility_check(age, alcoholic, req_si):
        print("You are eligible")
    else:
        print("Not eligible for insurance")
    

def eligibility_check(age: int, alcoholism: str, si: int) -> bool:
    if alcoholic_check(alcoholism):
        return False
    if not eligible_age_check(age):
        return False
    if not eligible_si_check(age, si):
        return False
    
    return True

def process_age(age: str) -> int:
    try:
        age = int(age.lower().strip(" years"))
    except ValueError:
        raise InvalidAge("Please enter valid Age")
    if age < 0 or age > 150:
        raise InvalidAge("Please enter valid Age")
    return age


def eligible_age_check(age: int) -> bool:
    """ Processes Returns int age and bool eligibility"""
    if 0 <= age <= max_age:
        return True
    elif age > max_age:
        print("Age limit exceeded")
        return False
        

def process_alcohol(alcoholism: str) -> str:
    alcoholism = alcoholism.strip().lower()
    if alcoholism not in {"y", "yes", "n", "no"}:
        raise InvalidHistory("Enter a valid response for 'Alcoholism'")
    return alcoholism

def alcoholic_check(alcoholism: str) -> bool:
    """Returns True if the person is alcoholic"""
    if alcoholism in {"y", "yes"}:
        print("Alcoholism is not covered")
        return True
    if alcoholism in {"n", "no"}:
        return False

def process_si(si: str) -> int:
    try:
        si = int(si.lower().strip(" lakhs"))
    except ValueError:
        raise InvalidSI("Please enter valid SI")
    if si not in valid_SI:
            raise InvalidSI("Please enter valid SI")
    
    return si

def eligible_si_check(age: int, si: int) -> bool:
    """ Check age and SI combination. Returns bool"""
    for min_age, max_age, eligible_si in AGE_TIERS:
        if min_age <= age <= max_age and si <= eligible_si:
            return True
        
    print("Requested SI is not possible for current age")
    return False
        

if __name__ == "__main__":
    main()