output "cluster_name"  { value = module.eks.cluster_name }
output "ecr_urls"      { value = { for k, v in aws_ecr_repository.svc : k => v.repository_url } }
output "db_endpoint"   { value = module.rds.db_instance_address }
output "kubeconfig_cmd" { value = "aws eks update-kubeconfig --name ${module.eks.cluster_name} --region ${var.region}" }
