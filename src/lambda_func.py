# Creating Lambdas with the Console

import random

def lambda_handler(event, context):
    result = [random.randint(1, 6)]
    return {
        'dice_count': result
    }
