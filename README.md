Exercise 4 Report: Data-driven Robust Optimization Using
Cluster-Based Uncertainty Sets
1. Objective
The objective of Task 4 is to construct a data-driven uncertainty set for customer
demands using the clustering results obtained in Task 3 and then formulate a robust
optimization version of the facility location model under that uncertainty. In this work,
demand uncertainty is represented by cluster-wise box uncertainty sets (lower and
upper bounds) derived from observed scenarios, and the robust model protects the
decision against the worst-case demand realization inside the constructed uncertainty set.
2. Data Used and Meaning of the Scenario Matrix
The dataset used in Tasks 3 is a scenario matrix of size 60×20. Each row represents a
scenario (a possible joint demand realization across all customers). Each column
represents one customer’s demand across the 60 scenarios. Therefore, each row is a 20-
dimensional demand vector:
The goal of clustering in Task 3 was to group similar demand scenarios together and
remove abnormal scenarios (noise). These outputs are reused in Task 4 to construct
structured uncertainty sets.
3. Outputs Imported from Task 3
Task 3 produced two key outputs used here:
• DBSCAN noise detection: Some scenarios were identified as noise (outliers) and
excluded from uncertainty construction.
• K-Means clustering: The remaining non-noise scenarios were partitioned into K
clusters.
In this dataset, DBSCAN labeled 15 scenarios as noise, leaving 45 scenarios for
clustering and uncertainty construction. K-Means produced K = 3 clusters, each
containing 15 scenarios.

4. Constructing Cluster-Based Box Uncertainty Sets
Let 𝐾 be the set of clusters, and let 𝐷! denote the set of scenarios assigned to cluster k∈K.
For each customer 𝑗, the lower bound and upper bound in cluster 𝐾 are defined.

This yields a box uncertainty set for each cluster.

Finally, the overall uncertainty set is taken as the union of the cluster boxes.


Important interpretation:
• We do not build one interval per customer across all scenarios directly.
• Instead, we build one box per cluster, each box containing 20 intervals (one per
customer).
• Then the uncertainty set is the union of these boxes, so robust protection must
consider worst-case behavior across clusters.

5. Uncertainty Bounds Table
Table 1 reports the constructed uncertainty bounds for each cluster 𝒌 and each customer
𝒋. The lower bound is
_
𝑑"
! and the upper bound is 𝑑"
!
_These values are computed from
the non-noise scenarios only.

6. Robust Optimization Model and Integration with Clustering
Robust optimization is used when model parameters are uncertain but belong to a known
uncertainty set. Instead of optimizing performance for one estimated demand vector, the
robust approach optimizes decisions to perform well under the worst-case demand
inside the uncertainty set.
Here, clustering provides a data-driven way to build the uncertainty set:
• DBSCAN removes abnormal demand scenarios (noise) that would distort bounds.
• K-Means groups remaining scenarios into clusters.
• For each cluster, a box set 𝑈! is formed using min/max bounds.
• The final uncertainty set is the union 𝑈 = ∪! 𝑈!
.
Thus, robust optimization is integrated by replacing the uncertain demand-dependent part
of the objective with the worst-case value over U, which, for a union of sets, becomes
the maximum worst-case across clusters.

7. Robust Counterpart Formulation
Assume the deterministic facility location model includes a demand-dependent
transportation cost term. A generic robust objective can be written as:
Because U is a union of cluster boxes, the robust worst-case can be enforced by
introducing an auxiliary variable zzz representing the worst-case transportation cost:
and adding one constraint per cluster:
Reasoning: For box uncertainty sets, when cost coefficients are nonnegative, the worst-
case cost occurs at the upper bound of each uncertain component, hence 𝑑"
!
_ appears in
the robust constraints.
8. Deliverables Summary
This submission includes:
1. A cluster-based uncertainty set construction:
• cluster-wise min/max bounds (_
𝑑"
!
, 𝑑"
!
_)
• uncertainty boxes 𝑈!
• overall uncertainty set 𝑈 = ∪! 𝑈!
2. The complete uncertainty bounds table generated from Task 3 outputs:
• task4_uncertainty_boxes_long.csv
3. A robust optimization formulation:
• robust objective with worst-case demand
• robust counterpart using auxiliary variable z
• one robust constraint per cluster
9. Conclusion
Clustering provides a data-driven structure for uncertainty: instead of using a single
global interval per customer, the method constructs multiple scenario-consistent boxes
that reflect distinct demand regimes. The robust counterpart then protects facility location
decisions against worst-case demand across these regimes, improving reliability under
uncertainty.
