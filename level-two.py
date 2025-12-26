def toss_bottle():
    return True


def check_bottle():
    return False


def restore_all_cards():
    print('chances restored')


def give_one_card():
    print('the player gives one card to the referee')


chances = 4
has_power_card = True

while chances > 0:
    toss_bottle()
    bottle_upright = check_bottle()

    if bottle_upright:
        restore_all_cards()
        chances = 4
    else:
        if has_power_card:
            chances = 4
            has_power_card = False
        else:
            give_one_card()
            chances -= 1
