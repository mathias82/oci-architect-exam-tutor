# Source hierarchy and verification

Checked 2026-12-13 using public search and official pages. Prefer MyLearn for exam objectives/scope and OCI product documentation for behavior; do not treat public guide claims as official exam guarantees. Some conceptual summaries require additional direct documentation checks when used in new questions. Never use Oracle Cloud@Customer docs for public OCI unless explicit.

## Exam / study structure
- [Official Oracle MyLearn path](https://learn.oracle.com/ols/learning-path/become-an-oci-architect-associate/163512/162234) — current listing should be reopened for question count, duration and pass score; no unverified threshold claimed here.
- [Oracle official OCI skill](https://github.com/oracle/skills/blob/main/oci/SKILL.md) — inspected routing for IAM, networking Terraform, OKE, Functions, security zones and databases. Adapt scoped source routing, not deployment workflows.
- [Independent 2026 study guide](https://cterpening.github.io/certification-study-library/guides/1Z0-1072-26-oracle-cloud-infrastructure-architect-associate/) — inspected; explicitly AI-assisted and human review pending. Useful for domain-oriented objectives, hands-on reasoning and design checks; not an authority for answer keys.

## Verified high-priority decisions (public OCI)
| Topic | Official source |
|---|---|
| Instance-pool one policy/config type, metrics, cooldown, schedules | [Autoscaling](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/autoscalinginstancepools.htm) |
| Auth tokens | [Working with auth tokens](https://docs.oracle.com/en-us/iaas/Content/Identity/access/working-with-auth-tokens.htm) |
| Downward policy inheritance, attachment | [How policies work](https://docs.oracle.com/en-us/iaas/Content/Identity/Concepts/policies.htm) |
| Default vs additional domain replication | [Replicating identity domains](https://docs.oracle.com/en-us/iaas/Content/Identity/domains/to-manage-regions-for-domains.htm) |
| File Storage security layers | [Security layers](https://docs.oracle.com/en-us/iaas/Content/File/Concepts/securitylayers.htm) |
| Export controls | [Creating an export](https://docs.oracle.com/en-us/iaas/Content/File/Tasks/create-export.htm) |
| Packet-level security | [Security rules](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/securityrules.htm) |
| VTAP | [VTAP](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/vtap.htm) |
| Clones | [Cloning a block volume](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/cloningavolume.htm) |
| Backup schedules, group policy exception | [Backup policies](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/schedulingvolumebackups.htm); [scheduled group-specific rules](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Scheduled_Backups.htm) |
| Performance, sequential I/O | [Block volume performance](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumeperformance.htm), [Lower Cost](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumelowercost.htm) |
| Tiering | [Storage tiers](https://docs.oracle.com/en-us/iaas/Content/Object/Concepts/understandingstoragetiers.htm) |
| Retention / versioning / multipart | [Retention rules](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingretentionrules.htm) |

## Volume-focused source routing
- [Overview of Block Volume](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm): attachment modes, access types and replication.
- [Volume groups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups.htm): scope, size limits, consistency and group operations.
- [Online resizing](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/update-online-resize-block-boot-volume.htm): device expansion and guest follow-up.
- [Detailed volume question bank](volume-intensive.md): per-question links for backup recovery, replication, activation and autotuning.
- Supplemental Linux: [GNU Coreutils](https://gnu.org/software/coreutils/manual/coreutils.pdf), file space usage chapter (`df`, `du`); [lsof manual](https://man7.org/linux/man-pages/man8/lsof.8.html). These are not verified Oracle exam objectives.

## Additional lookup index
Search the [OCI documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm) by product plus exact feature: instance principals, policy reference, quotas, NAT gateway, service gateway, DRG route tables, local peering, private IP addresses, FastConnect BGP, DNS resolvers, Network Visualizer, OS Management Hub, volume groups, Object Storage PAR and versioning. Check source region, date, service type, and relevant constraints. If documentation contradicts a study resource, explain the distinction and use current explicit behavior; if unresolved, void the question.

## Important documentation nuances
- Autoscaling: "one or more policies" broadly true; metric-based permits one policy; schedule-based permits multiple, never mixed in a configuration.
- File Storage: Current public OCI documentation describes five access-control layers including NFSv3 Kerberos security; traditional UNIX-authenticated NFS questions may ask specifically for four applicable controls. Do not imply that Kerberos is absent from current OCI.
- File Storage: stateful ingress alone is conditional on existing topology, permissions and routes; stateful does not grant NFS read-only. Explicitly paired stateless rules can also support NFS.
- Block performance: Lower Cost recommended for large sequential I/O, but actual performance requirements can justify higher tiers.
- Backup policies: Silver schedule confirmed in public OCI; Cloud@Customer policy content differs. Scheduled groups need custom policy despite generic wording in docs.
- Auto-tiering: eligible >1 MiB objects move according to access/storage criteria, not immediately just because size exceeds threshold.
