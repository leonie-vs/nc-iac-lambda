resource "aws_lambda_function" "roll_dice" {
    function_name = "roll_dice"
    filename = "lambda.zip"
    handler = "src.lambda_func.lambda_handler"
    runtime = "python3.13"
    role = aws_iam_role.lambda_roll_dice.arn
}

