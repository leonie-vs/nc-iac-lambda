resource "aws_iam_role" "lambda_roll_dice" {
  name = "roll_dice_lambda_role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "lambda.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_policy" "lambda_s3_logs" {
  name   = "roll_dice_s3_logs_policy"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:PutObject"]
      Resource = "arn:aws:s3:::roll-dice-log/*"
    }]
  })
}

resource "aws_iam_policy" "lambda_s3_read" {
  name   = "roll_dice_s3_read_policy"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = "arn:aws:s3:::roll-dice-log/*"
    }]
  })
}

resource "aws_iam_role_policy_attachment" "lambda_attach_write_policy" {
  role       = aws_iam_role.lambda_roll_dice.name
  policy_arn = aws_iam_policy.lambda_s3_logs.arn
}

resource "aws_iam_role_policy_attachment" "lambda_attach_cloudwatch" {
  role       = aws_iam_role.lambda_roll_dice.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_iam_role_policy_attachment" "lambda_attach_read_policy" {
  role       = aws_iam_role.lambda_roll_dice.name
  policy_arn = aws_iam_policy.lambda_s3_read.arn
}