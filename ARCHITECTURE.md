# WorkFlowX architecture

## Business flow
Employee submits request -> Workflow Engine -> Rules Engine -> Task Service -> Approval Service -> Workflow Engine -> Request status update.
Audit and Notification services receive events during execution. Reporting aggregates request and task data.

## Service ports
- identity-service: 8001
- organization-service: 8002
- workflow-definition-service: 8003
- request-service: 8004
- workflow-engine: 8005
- rules-engine: 8006
- task-service: 8007
- approval-service: 8008
- document-service: 8009
- notification-service: 8010
- audit-service: 8011
- reporting-service: 8012

## Communication
- Browser -> Request Service / Workflow Engine / Task Service / Approval Service / Reporting Service.
- Workflow Engine -> Request, Rules, Task, Audit and Notification services over HTTP.
- Approval Service -> Workflow Engine over HTTP.
- Reporting Service -> Request and Task services over HTTP.

## Production evolution
- Replace in-memory state with PostgreSQL and service-owned persistence.
- Use SQS with outbox/idempotent consumers for asynchronous events.
- Use API Gateway or AWS Load Balancer Controller + Ingress.
- Store documents in S3 using pre-signed URLs.
- Use IAM roles for service accounts, Kubernetes RBAC, Secrets Manager and TLS.
- Use Terraform for VPC, EKS, ECR, RDS and related infrastructure.
