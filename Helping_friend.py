def after_tax(num_of_hours, hourly, tax):
    total_amount = num_of_hours * hourly
    in_hand = total_amount * (1 - tax)
    return in_hand

# Let's call the function
friend_receives = after_tax(48, 15, 0.12)
print(friend_receives)
