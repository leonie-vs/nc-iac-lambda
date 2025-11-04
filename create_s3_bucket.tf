# Create S3 bucket to store logs of dice roll results

provider "aws" {
    region = "eu-west-2"
}

resource "aws_s3_bucket" "roll_dice_log_bucket" {
  bucket = "roll-dice-log"
}