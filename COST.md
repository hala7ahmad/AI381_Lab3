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
