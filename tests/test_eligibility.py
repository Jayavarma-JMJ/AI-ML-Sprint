import pytest

import insurance.eligibility as ins
from insurance.eligibility import InvalidAge, InvalidHistory, InvalidSI


def test_str():
    with pytest.raises(InvalidHistory):
        ins.process_alcohol("Nil")

    with pytest.raises(InvalidSI):
        ins.process_si("yes")

    with pytest.raises(InvalidAge):
        ins.process_age("seventy two")

    with pytest.raises(InvalidAge):
            ins.process_age("151")
    
    with pytest.raises(InvalidAge):
                ins.process_age("-1")

def test_int():
    assert ins.eligible_age_check(25) == True
    assert ins.eligible_age_check(61) == False

    with pytest.raises(AttributeError):
        ins.process_age(27)

    with pytest.raises(AttributeError):
            ins.process_si(27)

def test_int_str():
    assert ins.process_age("50 years ") == 50
    assert ins.process_age("  20 ys ") == 20
    assert ins.process_age(" 21  yrs ") == 21

def test_age_si():
    # parameters are (age, si)
    assert ins.eligible_si_check(25,50) == True
    assert ins.eligible_si_check(20,25) == True
    assert ins.eligible_si_check(58,50) == False
    assert ins.eligible_si_check(0,50) == True
    assert ins.eligible_si_check(47,1) == True
    assert ins.eligible_si_check(31,50) == False
