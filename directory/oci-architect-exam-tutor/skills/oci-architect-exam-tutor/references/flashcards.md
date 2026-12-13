# Active-recall flashcards

Ask the prompt first; reveal answer only after attempt. Tag by weakness and use intervals in SKILL.md. Use card IDs for a local study log.

| ID | Prompt | Answer / decisive clue |
|---|---|---|
| F01 | What credential for third-party APIs that cannot sign OCI requests? | Auth token; at most two per user, unlike signing key pair. |
| F02 | What two IAM steps let a VM call Object Storage without user credentials? | Dynamic group matching the VM and policy granting the group needed access; use instance principal authentication. |
| F03 | Engineering → Apps → Prod: whom does Engineering-scoped policy cover? | Engineering, Apps, Prod; not root or peer compartments. |
| F04 | Can an exclusion on one allow policy revoke another independent allow? | No; IAM grants are additive. |
| F05 | Why does a custom domain's user fail in a subscribed region? | Explicit domain replication may be missing; permissions also required. |
| F06 | Can a compartment contain resources in different regions? | Yes; logical grouping not geographic isolation. |
| F07 | How do Set, Unset, Zero differ? | Set caps quota; Unset removes constraint; Zero allows no new allocation of that quota resource. |
| F08 | Budget vs compartment quota? | Budget alerts; quota limits allocation. |
| F09 | Inspect vs read? | Inspect lists/limited metadata; read typically gives resource details. Check resource type. |
| F10 | FastConnect routing protocol? | BGP; IPSec encrypts VPN. Private connectivity is not automatically encrypted. |
| F11 | Same-region private VCN connectivity? | LPG or shared DRG, nonoverlapping CIDRs and route/authorization. |
| F12 | NAT vs Service Gateway? | NAT external outbound internet with replies; SGW supported Oracle services privately. |
| F13 | What makes IGW public access possible? | Public IP, reachable public subnet, matching route and allow rules. |
| F14 | No matching external route? | Drop; no automatic fallback. |
| F15 | NSG vs security list? | Selected VNICs vs all subnet VNICs; subnet can have several lists. |
| F16 | Do default SSH rules imply ping is allowed? | No, ICMP echo rules distinct. |
| F17 | Stateful vs stateless? | Tracked replies allowed vs explicit reverse path. |
| F18 | Which supported load-balancing target receives mirrored VTAP traffic? | Network Load Balancer; mirror packets, not topology. |
| F19 | Diagram vs flow records? | Network Visualizer vs VCN Flow Logs. |
| F20 | Can a launched VM get additional private IPs? | Yes on primary or secondary VNIC subject to limits. |
| F21 | Resolver endpoint receiving queries? | Listening; forwarding sends queries. |
| F22 | DNS route by user geography? | Geolocation; not ASN or IP-prefix. |
| F23 | Route by HTTP path? | Application Load Balancer, not NLB. |
| F24 | One pool, how many configs and policy types? | One config; one metric policy OR multiple scheduled policies. |
| F25 | Schedule sets size 12 Monday 08:00; when does it return automatically? | Never unless another change/policy; target absolute, UTC schedule. |
| F26 | Memory bottleneck drives scale by what? | Memory utilization, not CPU. |
| F27 | Interruptible periodic batch? | Preemptible, if retryable. |
| F28 | OCI service for OS patch coordination? | OS Management Hub. |
| F29 | Delete compute but keep OS data? | Preserve boot volume; reuse compatibility applies. |
| F30 | Direct point-in-time volume without restore? | Clone. Groups can be cloned too. |
| F31 | Bronze, Silver, Gold difference? | Bronze monthly + yearly; Silver adds weekly; Gold adds daily. |
| F32 | Scheduled volume group backup? | Custom backup policy; not predefined Oracle policy. |
| F33 | Default block performance? | Balanced 10 VPU/GB. |
| F34 | Large sequential logs without high IOPS requirement? | Consider Lower Cost; verify actual throughput. |
| F35 | Multiple hosts require shared POSIX filesystem? | File Storage NFS. |
| F36 | Four access layers of FSS? | IAM, network, NFS export, UNIX permissions. |
| F37 | Client cannot establish NFS connection; grant IAM? | Diagnose routes and network rules first. |
| F38 | Remote NFS path vs local directory? | Export path vs mount point; mount target is endpoint. |
| F39 | Auto-tiering moves eligible objects where? | Standard to IA according to access; not Archive. |
| F40 | Hot frequent reads? | Standard; IA also immediate but optimized for rare access. |
| F41 | Retention configured where and in what types? | Bucket; indefinite and time-bound. |
| F42 | 12-month retention, object modified 3 months ago? | 9 months remaining. |
| F43 | Same-key upload to versioned bucket? | New current version; prior version remains. |
| F44 | Retention and enabled versioning simultaneously? | No; retention can be used with suspended versioning subject to restrictions. |
| F45 | Are unfinished multipart uploads protected by retention? | No, uncommitted parts can be removed. |
| F46 | Temporary third-party object access without IAM user? | Scoped expiring PAR access. |
| F47 | Confidential computing protects which phase? | Data in use. |
| F48 | RPO vs RTO? | Data-loss window vs time to recover. |
| F49 | Cloud Guard vs Security Zones? | Detect/respond vs enforce preventive constraints. |
| F50 | Vault key access automatically grants object data access? | No; operations and data access need their own IAM grants. |
