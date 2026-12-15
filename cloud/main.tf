terraform {
  required_version = ">= 1.7.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

resource "aws_vpc" "lab" {
  cidr_block = "10.48.0.0/16"
  tags       = { Name = "assurance-lab" }
}

resource "aws_subnet" "tier" {
  for_each                = { application = 10, records = 20 }
  vpc_id                  = aws_vpc.lab.id
  cidr_block              = cidrsubnet(aws_vpc.lab.cidr_block, 8, each.value)
  map_public_ip_on_launch = false
  tags                    = { Name = each.key }
}
