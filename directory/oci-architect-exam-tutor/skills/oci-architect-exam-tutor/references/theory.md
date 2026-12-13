# Exam concepts, contrasts and traps

Scope: IAM, network, compute and storage, secure/scalable/cost-aware architecture. Verify product-specific limits using sources.md before quizzing. Use the current official learning path and sources.md to confirm coverage.

## IAM and governance

| Concept | Select when | Avoid confusing with |
|---|---|---|
| Tenancy / compartments | Resource hierarchy; organize, delegate policy and budget | Compartment is not inherently a region or network boundary; resource belongs to one compartment at a time |
| Identity domain | User/group lifecycle and authentication | Compartment controls resources, not domain replication |
| Dynamic group + policy / instance principal | Compute needs API access without stored user secrets | Matching rule alone does not grant permissions |
| API signing key | OCI signed REST API requests | SSH key for OS login; auth token for compatible third-party API |
| Auth token | Non-signature third-party API authentication | No signing key pair; at most two per user; verify lifecycle from docs |
| inspect / read / use / manage | Increasing service-specific access | Inspect usually list metadata; read adds viewing; use is operational; manage includes creation/deletion where applicable. Check resource-specific permissions |
| Quotas / service limits / budgets | Admin allocates consumption / Oracle capacity ceilings / cost tracking alerts | Budget notification does not block new resources; quota zero restricts allocation, not IAM authorization |
| Cloud Guard / Security Zones / Vault | Detect and respond / preventive guardrails / keys and secrets | Cloud Guard is not a replacement for preventive security policies; key permissions separate from service data |

- IAM policies add grants. A condition excluding deletion limits that statement, not another independently granting deletion. Policy scope includes descendants, never parent or siblings. Attachment determines who administers policy. Default domain replicates across tenancy subscribed regions; nondefault domains must be explicitly replicated to needed regions, and permissions still matter.
- Example: Allow group NetworkAdmins to manage virtual-network-family in compartment Engineering. Grants management in Engineering descendants, not root.
- Policy syntax: subject, verb, resource type, location, optional condition. Qualify identity domain where applicable. For cross-tenancy relationships, evaluate both sides' authorization.
- Confidential computing protects data in use, complementing encryption at rest and in transit. Vault handles key management; do not equate data decryption permission with ability to administer master keys.

## Networking

| Requirement | OCI choice | Key qualification |
|---|---|---|
| Public internet inbound/outbound | Internet gateway (IGW) | Public subnet, public IP, appropriate route and rules |
| Private instance initiates external internet | NAT gateway | Return traffic permitted; unsolicited inbound is not |
| Private access to supported Oracle services | Service gateway | Route to supported service CIDR label, proper IAM; not arbitrary internet |
| Hybrid/private routing hub | DRG | Attach networks and build route distribution/import/export and return routes |
| Same-region private VCN connectivity | LPG or common DRG | No overlapping CIDRs; cross-tenancy authorization where relevant |
| Cross-region VCN | DRG remote peering | Routing and security both sides; non-overlap |
| Dedicated private connectivity to on-prem | FastConnect | BGP exchanges routes, private circuit is not itself IPsec encryption |
| Encrypted site-to-site connectivity | IPSec VPN via DRG | Two tunnels per connection; dynamic BGP or static routing as supported |

- VCN is regional; subnets can be regional or AD-specific. IPv4 CIDR /16 through /30 for VCN (verify current bounds for question). A subnet inherits no permission merely because routing exists. Longest matching prefix wins; absent an applicable external route, no gateway fallback. For hub-and-spoke verify DRG route tables and both directions; local peering via LPG does not automatically provide transitive routing.
- NSG attaches to chosen VNICs/resources; security list applies to subnet VNICs, with multiple lists allowed. Rules are additive allow rules; a missing rule is not an explicit deny that overrides another allow. Stateful rules track connection and permit replies; stateless rules require explicit return-path permission. If traffic matches stateful and stateless rules, verify precedence; avoid ambiguous mixed-rule questions. Default security list SSH rule is not a ping rule.
- Secondary private IPs can be assigned to eligible VNICs after launch. Public IP may map to private IP on an eligible public subnet. Differentiate ephemeral vs reserved public IP lifecycle and secondary private IP failover. Do not assume extra private IP at launch.
- Load Balancer: HTTP/HTTPS content/host/path routing, TLS termination or TCP as supported. Network Load Balancer: flow-based L3/L4 distribution, high throughput and source preservation configurations; not HTTP path routing. Public or private front ends are possible. Backends can be private.
- DNS traffic steering: geolocation = client location; IP prefix = client subnet; ASN = autonomous system; failover = health; load distribution = weighted balancing. Private DNS resolver listening endpoint accepts queries; forwarding endpoint sends toward other resolvers.
- VTAP mirrors selected traffic for analysis, with capture filter, supported NLB target. Flow Logs show flow records, not packet payload; Network Visualizer depicts topology; Network Path Analyzer tests modeled reachability rather than mirroring packets.

## Compute and availability

| Choice | Use |
|---|---|
| VM flexible shape | Independently size CPU/memory within shape constraints |
| Bare metal | Hardware isolation/direct access |
| On-demand | Normal pay-as-used capacity |
| Preemptible | Interruptible retryable batch; not guaranteed availability |
| Reserved capacity | Reserve availability of capacity, not the same as discount commitment |
| Dedicated VM host | Host-level isolation for multiple eligible VMs |
| Instance configuration / pool | Template / fleet managed together |
| Autoscaling | Change fleet size/lifecycle based on selected metrics or Quartz schedule |

- One autoscaling configuration per pool; exactly one metric-based policy OR multiple schedule-based policies (up to 50 as current docs); cannot combine metric and schedule policies within one config. Monitoring supplies metrics; LB optional. CPU or memory depends on bottleneck. Metric averaging/cooldown avoid thrashing. Schedule uses UTC Quartz cron, target is absolute pool size, not increment; requires separate scale-in schedule. Scaling in terminates instances; schedule stop retains instance state, not same as scaling in.
- AD is physically separated availability domain; FD separates hardware failure groups within AD. Use multiple FDs within single-AD regions; across ADs where available and regional failover if required. Scale horizontal replicas and externalize state; load balancer doesn't make data tier durable.
- OS Management Hub coordinates operating-system update management. Boot volume can be preserved at termination and reused subject to compatible images/shapes; it can join volume groups. Do not confuse boot disk persistence with ephemeral local NVMe.

## Storage

| Service | Access pattern | Good fit |
|---|---|---|
| Object Storage | API-based objects, regional | Backups, logs, artifacts, media |
| Block Volume | Persistent block device | Database disks, VM filesystems; not managed shared POSIX |
| File Storage | Managed shared NFS file system | Concurrent POSIX-compatible access across compute clients |
| Local NVMe | Host-local high performance | Temporary caches/scratch, protect durable data elsewhere |

| Object tier | Access | Main distinction |
|---|---|---|
| Standard | Immediate, frequent | Default hot tier |
| Infrequent Access | Immediate, rare | Retrieval and minimum-duration considerations |
| Archive | Restore before read | Cold retention; not instant retrieval |

- Auto-tiering monitors eligible objects larger than 1 MiB, Standard to IA based on access patterns; does not auto-archive; eligibility and lifecycle conflicts apply. Explicit lifecycle rules can move to Archive or expire eligible objects.
- Versioning preserves replaced/deleted object versions; not immutability. Bucket retention prevents protected overwrite/delete; time-bound starts from each object's last modification time; indefinite until rule removed, subject to locks. Active retention and enabled versioning cannot coexist. Uncommitted multipart uploads are not protected; lifecycle can change tier but not delete protected objects. PAR gives time-limited access, treat as bearer secret and scope carefully; public bucket is much broader. Replication is not the same as retention or independent backup.
- Backup vs clone: backup is recoverable point-in-time data in managed Object Storage; clone is direct, independently usable disk copy. Volume group operations coordinate point-in-time copies across volumes; application-consistent data may require quiescing. For scheduled volume group backups use a custom policy, not Oracle predefined.
- Oracle-defined public OCI backup schedules: Bronze monthly/12 months plus annual/5 years; Silver adds weekly/4 weeks; Gold adds daily/7 days. Predefined schedules incremental; custom schedules support full if required and cross-region copy. Don't substitute Cloud@Customer documentation.
- Block performance: Lower Cost 0 VPU/GB (large sequential I/O, price-conscious); Balanced 10 default; Higher 20; Ultra High 30+ (check attachment and shape). Capacity, IOPS, size and throughput are different bottlenecks. Lower Cost is a *recommendation* for certain sequential workloads, not universally highest throughput.
- File Storage layers for traditional NFSv3 UNIX authentication: IAM controls management APIs, network rules allow NFS connectivity, export options restrict clients (RO/RW/root squash), and UNIX permissions govern UID/GID/file actions. Current Oracle documentation also lists a separate NFSv3 Kerberos security layer for Kerberos-enabled configurations; distinguish a scenario asking for the four traditional controls from a question about every documented layer. Mount target is network endpoint; export path remote, mount point local. Diagnose route and port reachability before permissions. Stateful ingress alone may be enough only given appropriate client path and other rules; stateless paired rules can work as well.

### Block Volume decision traps

| Requirement | Decision / distinction |
|---|---|
| Attaching a volume | Select the instance's AD; compartments are not ADs. Choose iSCSI or supported paravirtualized attachment. |
| Shared block writes | Shareable read/write plus a cluster-aware solution; raw shared disks are not managed NFS. |
| Larger guest filesystem | Increase provisioned volume size, rescan and extend required guest storage layers; changing VPU is not resizing. In-place cloud shrink is not supported. |
| Local independent copy | Direct clone, within same region, AD and tenancy; permitted cross-compartment copies need authorization. No continuing synchronization. |
| Retained recovery point | Restore any suitable completed full or incremental backup. OCI manages dependency handling; no manual replay chain required. |
| Multiple disks at one recovery point | Volume group backup or clone; crash consistency does not guarantee application consistency. Check current member count and total capacity. |
| Regional DR | Asynchronous replication plus activation of a destination replica; retain historical backups independently. Activate a replica group together for its coordinated point. |
| Changing I/O needs | Performance-based autotuning reacts to observed I/O within configured bounds; detached autotuning responds to attachment state. |
| Linux validation (supplemental) | The df utility reports filesystem capacity and usage; du estimates a directory tree's allocated disk use. The inode-reporting mode of df measures inode usage. An unlinked file held open can continue consuming capacity; open-file inspection can identify such files. |

Use Volume Intensive (volume-intensive.md) for questions with descriptive source citations, including optional Linux troubleshooting. Do not rely on uncertain exact limits or treat this study material as proof of official exam weighting.

## Architecture synthesis

- RTO is tolerated recovery time; RPO is tolerated loss window. HA is availability; backup protects recovery; cross-region copies improve regional DR but don't guarantee RPO.
- Least privilege + private subnets + service gateway for Oracle services + NAT only if external egress required. Route, packet rules, IAM and application authorization are separate gates.
- Use Monitoring metrics/alarms, Logging for records, Audit for control-plane activity, Events for event-driven reactions; verify supported events and services before testing. Enable budget alerts, compartment quotas and rightsize capacity; avoid trade-off-free distractors.
- Supplemental topics: OKE managed Kubernetes, Functions event-driven code, Resource Manager Terraform, registry container images, database service selection. Check official MyLearn path for exact scope; do not inflate supplemental topics into exam weights.
