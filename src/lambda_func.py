# Creating Lambdas with the Console

import random

def lambda_handler(event, context):
    dice_type = event["dice_type"]
    count = event["dice_count"]
    result = []

    for i in range(count):
        roll = random.randint(1, int(dice_type[1:]))
        result.append(roll)

    return {
        'dice_count': result
    }
