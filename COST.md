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

## Lab 6: LLM Serving Cost

### Benchmark Results

| Environment | Model | Concurrency | TTFT Median (s) | TTFT Worst (s) | Tokens/s | Cost per 1M tokens |
|---|---|---:|---:|---:|---:|---:|
| Laptop (85% GPU / 15% CPU) | qwen3:4b-instruct | 1 | 0.03 | 0.04 | 37.2 | N/A |
| Laptop (85% GPU / 15% CPU) | qwen3:4b-instruct | 4 | 0.10 | 26.61 | 19.6 | N/A |
| Cloud-size (2 vCPU, 4 GiB) | qwen2.5:3b | 1 | 0.55 | 0.69 | 2.0 | $29.86 |
| Cloud-size (2 vCPU, 4 GiB) | qwen2.5:3b | 4 | 64.90 | 72.09 | 3.0 | $20.22 |

Cloud-size endpoint: http://localhost:8003/v1
Container image: ghcr.io/hala7ahmad/ai381_lab3-llm:fdd7b20

The cloud-size benchmark was performed locally using Option B,
with the container limited to 2 vCPUs and 4 GiB of RAM.

The hourly price assumed in the lab instructions for Azure
Container Apps is $0.216.

Cost per million tokens =
(hourly price / (tokens per second * 3600)) * 1,000,000.

The costs above were calculated by the benchmark using
unrounded throughput measurements.

The measured cold-start time until the models endpoint
became available was 5.58 seconds. The initial generation
request also required model loading.

Scaling to zero avoids idle compute charges, but the first
request must wait for the service to start.

The cloud-size CPU configuration was much slower than the
laptop configuration, especially at concurrency 4, where
requests experienced significant waiting time. The two
configurations also use different model sizes.

A hosted API may be cheaper for intermittent workloads when
its effective price per million tokens is lower than the
cost of running a self-hosted server.

Pricing reference:
https://azure.microsoft.com/en-us/pricing/details/container-apps/
