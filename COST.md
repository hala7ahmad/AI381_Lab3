# Infrastructure Cost Analysis

## Overview
This document compares the estimated infrastructure costs of deploying the Churn Prediction API using Azure Kubernetes Service (AKS) and Azure Container Apps.

## Deployment Options

| Cost Component | Azure Kubernetes Service (AKS) | Azure Container Apps |
|---|---|---|
| Compute | Kubernetes worker nodes | Consumption-based compute |
| Scaling | Horizontal Pod Autoscaler | Automatic scaling |
| Monitoring | Prometheus and Grafana | Azure Monitor |
| Management | Higher operational overhead | Lower operational overhead |
| Best Use Case | Complex production workloads | Small and medium APIs |

## Cost Considerations

AKS requires worker nodes and ongoing infrastructure management. Costs depend on node size, number of nodes, storage, networking, and monitoring.

Azure Container Apps uses consumption-based pricing. Costs depend on CPU, memory, requests, and application activity.

## Cost Optimization

- Use HPA to adjust replicas based on CPU utilization.
- Set minimum and maximum replica limits.
- Monitor CPU and memory utilization.
- Configure resource requests and limits.
- Reduce unnecessary monitoring retention.
- Avoid unused infrastructure resources.

## Conclusion

AKS provides greater control and flexibility for Kubernetes deployments but requires more operational management.

Azure Container Apps offers simpler deployment and potentially lower operational overhead.

Actual costs depend on the Azure region, resource configuration, and usage duration. Final estimates should be verified using the official Azure Pricing Calculator.

## Estimated Monthly Cost (USD)

Assumptions: East US, pay-as-you-go, 730 hours/month.
Container Apps: 0.5 vCPU, 1 GiB RAM, 50 active replica-hours
and 100,000 requests/month, scaling to zero when idle.

| Component | AKS | Container Apps |
|---|---:|---:|
| Compute (2 D4as v5 nodes for AKS) | $251.12 | $0.00 |
| Storage (2 standard SSDs) | $19.20 | $0.00 |
| Standard Load Balancer (10 GB processed) | $18.30 | $0.00 |
| Public IP addresses | $7.30 | $0.00 |
| Monitoring (within assumed free allowance) | $0.00 | $0.00 |
| Estimated monthly total | $295.92 | $0.00 |

AKS is preferable when full Kubernetes control is required.
Container Apps is preferable for small, intermittent workloads
because it can scale to zero.
AKS may be more suitable for consistently busy workloads.

These are illustrative estimates, excluding taxes, additional
egress, disk transactions, and usage beyond free allowances.

Pricing calculator: https://azure.microsoft.com/en-us/pricing/calculator/
