from dataclasses import dataclass, field


class Policy:
    def __init__(self, insurer, policy_name, si, is_optional: str, deductible):
        self._insurer = insurer
        self._policy_name = policy_name
        self._si = sorted(si)
        self._isoptional_deductible = is_optional
        self._deductible = deductible

    def __str__ (self):
        return f"{self._insurer} sells {self._policy_name} with sum insured ranging from {self._si[0]}L to {self._si[-1]}L with {self._isoptional_deductible} deductible of {self._deductible}"

@dataclass
class PolicyDataClass:
    _insurer: str
    _policy_name : str
    _si : list[int] = field(default_factory= lambda: [1, 2])
    _isoptional_deductible : str = "Optional"
    _deductible : str = "50K"

    def __str__ (self):
        return f"{self._insurer} sells {self._policy_name} with sum insured ranging from {self._si[0]}L to {self._si[-1]}L with {self._isoptional_deductible} deductible of {self._deductible}"

    def __post_init__ (self):
        self._si = sorted(self._si)


policy_a = Policy("ABC Insurance", "Total Care", [10,2,5,1,15,20,25,50],"Compulsory", "1L")
print(policy_a)
print(policy_a.__repr__())

policy_b = PolicyDataClass("ABC Insurance", "Total Care", _isoptional_deductible = "Compulsory")
print(policy_b)
print(policy_b.__repr__())