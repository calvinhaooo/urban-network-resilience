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
  