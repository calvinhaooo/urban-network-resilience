# Urban Network Resilience under Telecom Failures

## Overview

Modern cities rely on tightly coupled infrastructure systems, where urban services increasingly depend on telecommunications networks. Understanding how failures in communication infrastructure affect urban systems is critical for designing resilient cities.

This project analyzes the resilience of Delft’s urban road network using real-world OpenStreetMap data. It extends the analysis by introducing a telecom access layer and studying how failures in this layer propagate to the urban infrastructure.

---

## Problem Statement

We aim to answer the following questions:

- How resilient is an urban road network to node failures?
- Which nodes are structurally critical for maintaining connectivity?
- How do failures in a telecom layer impact the urban infrastructure?
- Does the system exhibit threshold or cascading failure behavior?

---

## Data

The urban network is constructed from:

- **Source**: OpenStreetMap
- **Location**: Delft, Netherlands
- **Nodes**: Road intersections
- **Edges**: Road segments
- **Edge weights**: Physical distance (meters)

---

## Methodology

### 1. Network Construction

The urban road network is modeled as a graph:

- Nodes represent intersections
- Edges represent road connections
- Edge weights represent distance

---

### 2. Centrality Analysis

We compute:

- Degree centrality (local connectivity)
- Betweenness centrality (bridging importance)
- Closeness centrality (global accessibility)

These metrics are combined into an overall importance score to identify critical nodes.

---

### 3. Failure Simulation (Urban Only)

Two failure strategies are evaluated:

- **Random node removal**
- **Targeted removal of high-centrality nodes**

We measure:

- Largest connected component ratio

---

### 4. Interdependent Network Modeling

To reflect telecom-urban coupling:

- A telecom layer is introduced by selecting representative telecom sites from urban nodes
- Each urban node is assigned to its nearest telecom site
- This creates a dependency relationship:

---

### 5. Telecom Failure Propagation

We simulate telecom failures:

- Telecom nodes fail sequentially
- All dependent urban nodes are removed
- The impact is measured on the urban network

---

## Results

### Urban Network Resilience

- The network is **robust to random failures**
- The network is **highly vulnerable to targeted removal of critical nodes**

At ~10% node removal:

- Random failure → ~86% connectivity remains
- Targeted failure → ~35% connectivity remains

---

### Interdependent System Behavior

When introducing the telecom layer:

- Initial failures have limited impact due to redundancy
- A **critical threshold (~20–30 telecom failures)** is observed
- Beyond this point, the network experiences **rapid degradation**
- The system exhibits **cascading failure behavior**

---

## Key Insights

- A small subset of nodes plays a disproportionate role in maintaining connectivity
- Urban systems are resilient to random disruptions but vulnerable to structured attacks
- Interdependencies introduce non-linear failure dynamics
- Telecom infrastructure is a critical dependency for urban connectivity

---

## How to Run

### 1. Install dependencies

```bash
uv sync
``` 

```
PYTHONPATH=src uv run python scripts/01_download_network.py

PYTHONPATH=src uv run python scripts/02_compute_centrality.py

PYTHONPATH=src uv run python scripts/03_run_failure_experiment.py

PYTHONPATH=src uv run python scripts/05_build_interdependent_layer.py

PYTHONPATH=src uv run python scripts/06_run_interdependency_experiment.py
```

---
## Tech Stack


* Python
* NetworkX
* OSMnx
* Pandas
* Matplotlib