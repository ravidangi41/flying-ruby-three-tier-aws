✈️ Flying Ruby – AWS Three-Tier Travel Application

Explore India. Discover the World.

Flying Ruby is a cloud-hosted travel website project built using AWS, Terraform, Python Flask, and MySQL. The project demonstrates how to provision and deploy a three-tier cloud architecture using Infrastructure as Code (IaC).

This project is based on the original three-tier Terraform architecture provided by my instructor, which I customized and extended into a travel application.

---

🌍 Project Overview

Flying Ruby is a travel agency website concept designed to showcase travel destinations across India and around the world.

The project combines a responsive travel website with an AWS infrastructure deployment, demonstrating practical skills in cloud infrastructure, automation, networking, and application deployment.

🏗️ AWS Architecture

The infrastructure follows a three-tier architecture:

1. Networking Layer

- Amazon VPC
- Public and Private Subnets
- Database Subnets
- Internet Gateway
- NAT Gateway
- Route Tables
- Security Groups

2. Application Layer

- Application Load Balancer (ALB)
- EC2 Launch Template
- Auto Scaling Group
- Ubuntu 24.04 LTS
- Amazon EC2 T3 Micro
- Python Flask Application
- Cloud-init for automated instance configuration

3. Database Layer

- Amazon RDS
- MySQL 8.0
- DB T3 Micro
- Private database subnet configuration
- Travel enquiry database

🛠️ Technology Stack

Category| Technologies
Cloud Platform| AWS
Infrastructure as Code| Terraform
Operating System| Ubuntu 24.04 LTS
Compute| Amazon EC2
Load Balancing| Application Load Balancer
Scaling| Auto Scaling Group
Database| Amazon RDS MySQL
Backend| Python, Flask
Frontend| HTML, CSS, JavaScript
Automation| Cloud-init
Version Control| Git & GitHub

⚙️ Key Implementation Highlights

- Provisioned AWS infrastructure using reusable Terraform modules.
- Configured VPC networking with public, private, and database subnets.
- Deployed an internet-facing Application Load Balancer.
- Configured an EC2 Launch Template and Auto Scaling Group.
- Automated application setup using cloud-init.
- Configured a private RDS MySQL database.
- Implemented a Flask API for travel enquiry handling.
- Used an AWS ALB DNS endpoint to access the deployed website.

📁 Project Structure

flying-ruby-3-tier/
│
├── application/
│   └── brand.txt
│
├── modules/
│   ├── networking/
│   │   ├── main.tf
│   │   ├── outputs.tf
│   │   └── variables.tf
│   │
│   ├── autoscaling/
│   │   ├── app.py
│   │   ├── cloud_config.yaml
│   │   ├── main.tf
│   │   ├── outputs.tf
│   │   ├── variables.tf
│   │   └── frontend/
│   │       ├── index.html
│   │       ├── styles.css
│   │       └── app.js
│   │
│   └── database/
│       ├── main.tf
│       ├── outputs.tf
│       └── variables.tf
│
├── main.tf
├── providers.tf
├── variables.tf
├── outputs.tf
├── versions.tf
├── terraform.tfvars
├── README.md
└── FLYING_RUBY_DEPLOYMENT_GUIDE.md

🚀 Deployment Steps

Prerequisites

- AWS Account
- AWS CLI
- Terraform
- Git

Initialize Terraform

terraform init

Format Terraform files

terraform fmt -recursive

Validate configuration

terraform validate

Review infrastructure plan

terraform plan

Deploy infrastructure

terraform apply

Get Application Load Balancer DNS

terraform output lb_dns_name

Open the resulting ALB DNS address in your browser.

📍 Deployment Configuration

Configuration| Value
AWS Region| US West (Oregon) – us-west-2
AMI| Ubuntu 24.04 LTS
EC2 Instance| t3.micro
RDS Instance| db.t3.micro
Database Engine| MySQL 8.0
Auto Scaling| Minimum 1, Maximum 3
Application Port| 8080
ALB Listener| HTTP – Port 80

📸 Project Screenshots

Screenshots to be added:

- Flying Ruby Homepage
- Travel Enquiry Page
- AWS VPC Architecture
- EC2 Instance
- Auto Scaling Group
- Application Load Balancer
- Healthy Target Group
- RDS MySQL Database
- Terraform Apply Output

🔍 Current Project Status

- AWS infrastructure deployment completed successfully.
- Application Load Balancer is active.
- EC2 instance is running.
- Auto Scaling Group is configured.
- Target Group health check has shown a healthy target.
- RDS MySQL instance is available.
- Travel enquiry form/API integration is implemented and currently undergoing further end-to-end troubleshooting.

💰 Cost Management

This project uses AWS resources that may incur charges, including NAT Gateway, Application Load Balancer, EC2, RDS, storage, and data transfer.

After completing the demonstration, the infrastructure should be destroyed to avoid unnecessary costs.

terraform plan -destroy
terraform destroy

Always review the destroy plan before confirming.

🎯 Learning Outcomes

Through this project, I gained practical experience in:

- AWS infrastructure provisioning
- Terraform modules and resource dependencies
- Three-tier cloud architecture
- VPC networking and security groups
- EC2 and Auto Scaling
- Application Load Balancer configuration
- RDS database deployment
- Cloud-init automation
- Application deployment and troubleshooting
- Git and GitHub project management

🙏 Acknowledgement

Special thanks to my instructor for providing the original three-tier Terraform architecture and guiding me through practical AWS and DevOps implementation.

This project is my customized learning and portfolio implementation.

---

Project: Flying Ruby – AWS Three-Tier Travel Application
Cloud: Amazon Web Services
IaC: Terraform
Region: us-west-2
Status: Portfolio Project – Ongoing Improvements
