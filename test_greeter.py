from greeter import Greeter


# Test that greet() returns "Good morning, Alice!"
# when the hour is 9 and the user_id is 1 (Alice).
def test_greet_morning(mocker):
    greeter_instance=Greeter()
    mocker.patch.object(greeter_instance,"get_current_hour", return_value=9)
    assert greeter_instance.greet(user_id=1) == "Good morning, Alice!"


# Test that greet() returns "Good afternoon, Bob!"
# when the hour is 14 and the user_id is 2 (Bob).
def test_greet_afternoon(mocker):
    greeter_instance=Greeter()
    mocker.patch.object(greeter_instance,"get_current_hour", return_value=14)
    assert greeter_instance.greet(user_id=2) == "Good afternoon, Bob!"


# Test that greet() returns "Good evening, Guest!"
# when the hour is 21 and the user_id is 99 (unknown user).
def test_greet_evening_unknown_user(mocker):
    greeter_instance=Greeter()
    mocker.patch.object(greeter_instance,"get_current_hour", return_value=21)
    assert greeter_instance.greet(user_id=99) == "Good evening, Guest!"



# Stretch goal
# Add a test that checks greet() still works correctly at
# exactly hour=5 (the boundary between "evening" and "morning").
# What does the greeting say? Is that the right behaviour?
def test_greet_boundary(mocker):
    greeter_instance=Greeter()
    mocker.patch.object(greeter_instance,"get_current_hour",return_value = 5)
    assert greeter_instance.greet(1) == "Good morning, Alice!"