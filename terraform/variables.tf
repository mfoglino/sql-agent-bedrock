variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "aws_profile" {
  description = "AWS CLI profile"
  type        = string
  default     = "caylent-dev-test"
}

variable "project_name" {
  description = "Project name for resource tagging"
  type        = string
  default     = "sql-agent-bedrock"
}
