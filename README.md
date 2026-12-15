# Three-Tier Application Deployment Using Ansible

## Project Overview

Automated deployment of a three-tier application
on AWS EC2 using Ansible with WSL Ubuntu as
the control node.

## Architecture

```text
             WSL Ubuntu
          (Ansible Control Node)
                  |
                  | SSH
                  |
        -----------------------
        |          |          |
        v          v          v
     Web EC2    App EC2     DB EC2
      Nginx      Flask     PostgreSQL
       :80       :5000       :5432

Application Traffic:

User
 |
 v
Nginx Web Server
 |
 v
Flask Application Server
 |
 v
PostgreSQL Database
```

## Technologies Used

- AWS EC2
- Ubuntu
- WSL
- Ansible
- Nginx
- Python Flask
- Gunicorn
- PostgreSQL
- Git and GitHub

## Inventory

Three EC2 instances:

- webserver: Nginx
- appserver: Flask
- dbserver: PostgreSQL

## Ansible Roles

### Web Role
Installs Nginx and configures reverse proxy.

### App Role
Installs Python dependencies and deploys Flask.

### DB Role
Installs PostgreSQL and configures the database.

## Project Structure

- ansible.cfg
- inventory/hosts.ini
- inventory/group_vars/
- inventory/host_vars/
- roles/web/
- roles/app/
- roles/db/
- site.yml

## Deployment Steps

1. Create three Ubuntu EC2 instances.
2. Configure AWS Security Groups.
3. Install Ansible in WSL.
4. Configure passwordless SSH.
5. Create Ansible inventory.
6. Configure variables and roles.
7. Execute the playbook.

```bash
ansible all -m ping
ansible-playbook site.yml --syntax-check
ansible-playbook site.yml
```

## Validation

Check Nginx:

```bash
ansible web -a "systemctl is-active nginx" -b
```

Check Flask:

```bash
ansible app -a "systemctl is-active flask-app" -b
```

Check PostgreSQL:

```bash
ansible db -a "systemctl is-active postgresql" -b
```

Test application:

http://WEB_PUBLIC_IP

Test database connectivity:

http://WEB_PUBLIC_IP/health

## Result

The three-tier application was deployed
using reusable Ansible roles.
