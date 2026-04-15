output "agent_role_arn" {
  description = "IAM role ARN for the SQL agent"
  value       = aws_iam_role.sql_agent.arn
}

output "aws_region" {
  description = "AWS region"
  value       = data.aws_region.current.name
}
