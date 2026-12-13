# Source hierarchy and verification

Source topics were checked on 13 December 2026. This directory edition contains descriptive citations and bundled study material, not external resources. Oracle MyLearn defines exam scope; Oracle product documentation defines service behavior. Independent study guides are supplementary. Do not score questions if the answer is not established by the bundled material. Public OCI and Oracle Cloud@Customer can differ.

## Exam / study structure
- Oracle MyLearn: Become an OCI Architect Associate — the official curriculum is authoritative; this study aid does not assert a current question count, duration or passing score.
- Oracle OCI Agent Skill project — inspected routing for IAM, networking Terraform, OKE, Functions, security zones and databases. The study material draws only on educational service categories.
- Certification Study Library: OCI Architect Associate study guide — inspected; explicitly AI-assisted and human review pending. Useful for domain-oriented objectives, hands-on reasoning and design checks; not an authority for answer keys.

## Verified high-priority decisions (public OCI)
| Topic | Official source |
|---|---|
| Instance-pool one policy/config type, metrics, cooldown, schedules | Oracle documentation: Autoscaling instance pools |
| Auth tokens | Oracle documentation: Working with auth tokens |
| Downward policy inheritance, attachment | Oracle documentation: How IAM policies work |
| Default vs additional domain replication | Oracle documentation: Managing identity domain regions |
| File Storage security layers | Oracle documentation: File Storage security layers |
| Export controls | Oracle documentation: Creating an export |
| Packet-level security | Oracle documentation: Security rules |
| VTAP | Oracle documentation: Virtual Test Access Point |
| Clones | Oracle documentation: Cloning a volume |
| Backup schedules, group policy exception | Oracle documentation: Scheduling volume backups; Oracle documentation: Scheduled volume group backups |
| Performance, sequential I/O | Oracle documentation: Block volume performance, Oracle documentation: Lower Cost performance |
| Tiering | Oracle documentation: Understanding Object Storage tiers |
| Retention / versioning / multipart | Oracle documentation: Using retention rules |

## Volume-focused source routing
- Oracle documentation: Block Volume overview: attachment modes, access types and replication.
- Oracle documentation: Volume groups: scope, size limits, consistency and group operations.
- Oracle documentation: Online resizing of block and boot volumes: device expansion and guest follow-up.
- Detailed volume question bank (volume-intensive.md): per-question source topics for backup recovery, replication, activation and autotuning.
- Supplemental Linux: GNU Coreutils Reference Manual, file space usage chapter (`df`, `du`); Linux lsof reference manual. These are not verified Oracle exam objectives.

## Additional lookup index
Relevant Oracle documentation topics include instance principals, policy reference, quotas, NAT gateway, service gateway, DRG route tables, local peering, private IP addresses, FastConnect BGP, DNS resolvers, Network Visualizer, OS Management Hub, volume groups, Object Storage PAR and versioning. Distinguish region, service type, and relevant constraints. If source summaries conflict, explain the distinction and void any question that cannot be resolved from the bundled material.

## Important documentation nuances
- Autoscaling: "one or more policies" broadly true; metric-based permits one policy; schedule-based permits multiple, never mixed in a configuration.
- File Storage: Current public OCI documentation describes five access-control layers including NFSv3 Kerberos security; traditional UNIX-authenticated NFS questions may ask specifically for four applicable controls. Do not imply that Kerberos is absent from current OCI.
- File Storage: stateful ingress alone is conditional on existing topology, permissions and routes; stateful does not grant NFS read-only. Explicitly paired stateless rules can also support NFS.
- Block performance: Lower Cost recommended for large sequential I/O, but actual performance requirements can justify higher tiers.
- Backup policies: Silver schedule confirmed in public OCI; Cloud@Customer policy content differs. Scheduled groups need custom policy despite generic wording in docs.
- Auto-tiering: eligible >1 MiB objects move according to access/storage criteria, not immediately just because size exceeds threshold.
