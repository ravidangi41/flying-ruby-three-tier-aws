# FLYING RUBY — AWS Three-Tier Travel Application

Portfolio implementation based on the supplied instructor Terraform project. The original Terraform root and module layout are retained.

## Architecture
- Networking: VPC, public/private/database subnets, NAT gateway and security groups.
- Web/application tier: Application Load Balancer, launch template and Auto Scaling Group (1–3 EC2 instances).
- Database tier: private RDS MySQL instance.
- App: Flying Ruby travel website and Flask API served on port 8080 by every ASG instance.
- Enquiries: `POST /api/enquiries` writes visitor enquiries into the RDS `enquiries` table.
- Health endpoint: `/health` checks database connectivity.

## Requested settings
- Region: `us-west-2` (Oregon)
- EC2: `t3.micro`
- RDS: `db.t3.micro`
- AMI: Ubuntu 24.04 LTS (Noble)
- Test URL: the ALB DNS output; no custom domain / Route 53 hosted zone is required.

## Important
This is a portfolio/demo implementation, not a production booking platform. It does not take payments or create customer passwords/accounts. Enquiries are stored in RDS; no email delivery service is configured. The database password is a Terraform-managed secret and will appear in Terraform state; protect state and never commit it.

See `FLYING_RUBY_DEPLOYMENT_GUIDE.md` before running Terraform.
