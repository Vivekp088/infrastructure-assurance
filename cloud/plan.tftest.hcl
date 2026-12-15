mock_provider "aws" {}

run "private_tiers" {
  command = plan
  assert {
    condition     = aws_subnet.tier["application"].cidr_block == "10.48.10.0/24" && aws_subnet.tier["records"].cidr_block == "10.48.20.0/24"
    error_message = "Unexpected network plan"
  }
  assert {
    condition     = alltrue([for s in aws_subnet.tier : !s.map_public_ip_on_launch])
    error_message = "Unexpected public IP assignment"
  }
}
