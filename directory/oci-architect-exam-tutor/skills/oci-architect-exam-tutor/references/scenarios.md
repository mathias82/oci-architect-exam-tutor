# Original scenario seeds (not official exam questions)

Use these 50 independent original items for drill or as templates. Keep the answers hidden. These stored answer positions are diversified, not a sequence to memorize. For every live attempt, independently shuffle all options, remap the entire correct set and explanation letters, and freeze that mapping until grading. For each new session rotate these seeds and generate distinct unseen scenarios from the theory (with current docs checks); don't count repeated seeds as unseen readiness evidence. All explanations are in English. The seed key notes are compact starting points: the tutor must expand them into an individual, substantive correct/incorrect rationale for EVERY displayed option, including all unselected distractors, following the mandatory feedback contract in SKILL.md. "Choose N" means exact selection.

## Contents

- IAM/governance (S01–S06)
- Networking (S07–S17)
- Compute and operations (S18–S22)
- Storage (S23–S34)
- Integrated and additional design (S35–S50)

## IAM/governance
### S01 — IAM scope (Choose TWO)
Root has siblings Dev and Prod. Dev contains Test. A group can manage virtual-network-family in Dev only. Which resources are within its authorized scope?
A. Dev VCNs
B. Prod VCNs
C. Test VCNs
D. Root VCNs
Key: A,C. D/B are outside the downward scope. A is named scope; C inherits it. Clue: hierarchy flows down only.

### S02 — IAM additive policies (Choose ONE)
A group can manage volumes in tenancy via one policy. A second policy allows manage volumes in Dev except VOLUME_DELETE. Can the group delete a Dev volume?
A. No, the more specific condition overrides
B. No, OCI requires a deny policy first
C. Yes, the first policy independently grants it
D. Only if a quota is unset
Key: C. A misreads additive grants; B is not how these allow statements work; D is allocation, not authorization.

### S03 — Secretless service calls (Choose TWO)
A VM job needs to list files in a private Object Storage bucket without long-lived user credentials. What is the IAM pattern?
A. Least-privilege policy for the dynamic group
B. Dynamic group matching the VM
C. Add SSH public key to bucket
D. Store admin API key in its image
Key: A,B. B identifies workload, A authorizes it. C is unrelated; D violates the credential constraint.

### S04 — Domain region (Choose ONE)
A tenancy subscribes to Ashburn and Frankfurt; a custom engineering identity domain exists only in Ashburn. Users have appropriate resource policies but cannot operate on Frankfurt OCI resources. What should be changed?
A. Configure NAT
B. Replicate the domain to Frankfurt
C. Move the Frankfurt VCN to root
D. Convert users to default domain admins
Key: B. C/A do not solve IAM replication; D is unnecessary privilege escalation.

### S05 — Cost governance (Choose TWO)
A sandbox needs an email when monthly spend exceeds a target, and must prohibit new GPU allocation.
A. Auth token
B. Security list
C. Zero applicable GPU quota
D. Budget with alert
Key: C,D. D alerts, C caps allocation; B is traffic filtering, A authentication.

### S06 — Authentication methods (Choose ONE)
A vendor integration supports basic token-based registry authentication but cannot implement OCI request signing. Which credential fits?
A. Instance SSH key
B. Auth token
C. VCN OCID
D. API signing private key
Key: B. D requires signing; A is OS login; C only identifies a resource.

## Networking
### S07 — Gateway selection (Choose TWO)
A private VM must access Object Storage without public internet routing and also fetch patches from a public vendor host. Which paths are needed?
A. IGW alone without public IP
B. Service gateway with appropriate service route
C. LPG to the internet
D. NAT gateway with internet route
Key: B,D. B isolates supported OCI service traffic; D handles external egress with replies. A does not give private IP internet access; C is VCN peering.

### S08 — Return path (Choose TWO)
Two private VCNs connect via a DRG. Forward route exists. Destination subnet has only stateless ingress TCP 443. The source outbound rule is stateful; destination cannot respond. What must be verified?
A. A pre-authenticated request
B. Return route from destination to source
C. Destination stateless egress rule permitting response traffic
D. A public IP for every host
Key: B,C. Routing and stateless reply permission are distinct. D/A do not enable this private TCP flow.

### S09 — Longest prefix (Choose ONE)
A private subnet route table has a default route to NAT and a more specific private network prefix of length 16 to a DRG. The VM connects to a destination matching both entries. Which route is selected?
A. Service gateway
B. NAT because it is default
C. Both simultaneously
D. DRG because /16 is more specific
Key: D. B is less specific, C not ordinary longest-prefix routing, A no matching rule.

### S10 — Missing route (Choose ONE)
A private subnet has a service gateway route only for supported Oracle services. Its VM tries a public non-Oracle endpoint. No other applicable route exists.
A. DRG chosen automatically
B. Service gateway forwards arbitrary public traffic
C. Traffic dropped
D. IGW inferred automatically
Key: C. D/B/A are unsupported fallback assumptions.

### S11 — Private peering (Choose TWO)
Two departments in the same region have nonoverlapping VCNs and need private traffic without sending it through on-premises. Which two options fit if routes and authorization are configured?
A. Separate NAT gateways
B. Public IPs through IGW
C. Shared DRG
D. LPG peering
Key: C,D. A gives outbound internet; B violates private path.

### S12 — Hybrid design (Choose ONE)
Financial workloads require encrypted IP traffic between on-premises and OCI over public network connectivity. Which solution directly meets that requirement?
A. Service gateway
B. Site-to-Site VPN using IPSec
C. FastConnect private circuit alone with no encryption arrangement
D. Private DNS
Key: B. C is dedicated routing, not encryption on its own; A accesses OCI service endpoints; D resolves names.

### S13 — App-aware filtering (Choose ONE)
Three app VNICs and two unrelated VNICs share one subnet. A firewall permission should apply to the app VNICs only.
A. DRG route table
B. Subnet-wide security list
C. NSG containing the app VNICs
D. DNS steering
Key: C. B covers subnet VNICs; A routing; D endpoint selection.

### S14 — Load balancing (Choose ONE)
An API gateway-like front end must direct /orders to one backend set and /payments to another based on HTTP path. Which OCI service feature?
A. Load Balancer HTTP routing policy
B. Network Load Balancer flow hashing
C. DNS geolocation
D. NAT
Key: A. B does not parse HTTP path; D outbound translation; C DNS has no HTTP request path.

### S15 — DNS across networks (Choose TWO)
An OCI resolver in VCN A must query private records served in VCN B. Assuming routing and rules are set, what endpoints are needed?
A. Listening endpoint in B
B. Archive bucket
C. IGW in both networks
D. Forwarding endpoint in A
Key: A,D. D sends DNS queries; A receives. C isn't required for private connectivity; B unrelated.

### S16 — Packet observation (Choose ONE)
Security analysts need mirrored packets from a supported VTAP source delivered to a supported collection target. Which is the relevant OCI target according to the current OCI documentation?
A. DNS resolver
B. Network Load Balancer
C. Network Visualizer
D. Vault
Key: B. C displays topology; A DNS; D key management.

### S17 — Diagnosis (Choose ONE)
A network lead needs a diagram of deployed VCN and subnet relationships rather than individual connection records. Which tool?
A. OS Management Hub
B. Object lifecycle policy
C. Flow Logs
D. Network Visualizer
Key: D. C logs flows, B object administration, A patching.

## Compute and operations
### S18 — Autoscaling types (Choose ONE)
A fleet has metric-based autoscaling configured. Admin wants to add scheduled size policies into that same configuration. Which is true?
A. Add schedules alongside metric policy
B. Choose metric mode or schedule mode; one configuration per pool
C. Add a load balancer and both modes become valid
D. Create another config for same pool
Key: B. A mixes mutually exclusive policy types; D violates one-per-pool; C LB does not change constraint.

### S19 — Scheduled scaling (Choose TWO)
A weekday policy sets a pool to 12 at 07:00 UTC; off-hours must restore size 4. Which statements hold?
A. Target 12 means add 12 instances
B. Target is 12 total
C. Separate scale-in schedule is required to automatically return to 4
D. Initial size automatically resets it each evening
Key: B,C. A is increment confusion; D assumes nonexistent reset.

### S20 — Capacity and performance (Choose ONE)
A nightly analytics batch checkpoints progress and may be interrupted, prioritizing compute cost. Which capacity option fits?
A. Capacity reservation as required
B. Dedicated VM host
C. Preemptible
D. Always-on bare metal
Key: C. B/A/D may be appropriate elsewhere but don't match interruption-tolerant cost objective.

### S21 — Metric (Choose ONE)
An application has 25% CPU and 95% memory use; throughput degrades from GC pressure. Fleet scales by CPU only. Best next adjustment?
A. Switch scale-out metric to memory where supported
B. Add archive storage
C. Replace DRG
D. Increase CPU threshold further
Key: A. A aligns with measured bottleneck; D delays scale; B/C unrelated.

### S22 — HA (Choose ONE)
The region has one AD and a three-node stateless service. Requirement is reduce single hardware-group outage impact without changing region.
A. Reserve capacity only
B. Spread replicas across fault domains and use LB
C. Place all replicas on same host
D. Use three buckets
Key: B. C concentrates failure; D data storage unrelated; A doesn't distribute existing replicas.

## Storage
### S23 — Object access (Choose ONE)
A content bucket serves many frequent low-latency reads. Which storage tier is the best conventional fit?
A. Boot volume
B. Archive
C. Infrequent Access
D. Standard
Key: D. B needs restore, C immediate but optimized for rare reads, A not object tier.

### S24 — Auto-tiering (Choose TWO)
Standard bucket holds 20 MiB logs whose access frequency drops unpredictably. Which are true?
A. Auto-tiering monitors access patterns
B. Auto-tiering is configured per object only
C. Auto-tiering immediately moves all 20 MiB objects to Archive
D. Eligible cold objects move to Infrequent Access
Key: A,D. C is wrong tier/eligibility; B is bucket-level.

### S25 — Retention timing (Choose TWO)
A bucket gains an unlocked 12-month time-bound rule today. Object Alpha was modified 15 months ago; Beta 5 months ago. No other constraints.
A. Alpha has already met duration
B. All objects expire as soon as rule exists
C. Beta remains protected ~7 months
D. Both acquire new full 12-month retention
Key: A,C. D ignores last modified; B confuses retention with lifecycle expiration.

### S26 — Retention versus versioning (Choose ONE)
A bucket has enabled versioning. A compliance team wants to add active retention without changing versioning state. What is valid?
A. Use multipart upload to bypass retention for committed data
B. Both supported without changes
C. Enabled versioning conflicts with active retention; plan a compatible configuration
D. Move bucket to public access
Key: C. B conflicts; A is not legitimate retention control; D unsafe and unrelated.

### S27 — Temporary sharing (Choose ONE)
A contractor needs read access to just one private object for 48 hours with no IAM account. Which is appropriately scoped?
A. Object-specific expiring read PAR
B. Give access to VCN
C. Share admin API key
D. Make bucket public
Key: A. D/C too broad; B doesn't authorize object API access. Treat the pre-authenticated request as a bearer credential.

### S28 — Backup and clones (Choose TWO)
QA needs a separate usable point-in-time copy of a live database disk without the backup-and-restore workflow. Which statements are accurate?
A. A clone is necessarily an Object Storage backup
B. Source modifications after clone automatically appear in it
C. Cloning can also operate on volume groups
D. Clone directly copies source volume
Key: C,D. B false point-in-time semantics; A conflates backup and clone.

### S29 — Predefined backup policies (Choose ONE)
A volume requires weekly recovery points kept four weeks, monthly retained 12 months, annual retained 5 years; daily points unnecessary. Which smallest matching predefined policy?
A. Bronze
B. Silver
C. Platinum
D. Gold
Key: B. Bronze lacks weekly; Gold exceeds required cadence; Platinum isn't predefined in public OCI.

### S30 — Volume group backup (Choose ONE)
Application spans several block and boot volumes. The architect needs scheduling with configurable retention and automated region copy. What should be selected?
A. Object PAR
B. VTAP
C. Oracle-defined Silver on volume group
D. User-defined backup policy for volume group, with copy configured
Key: D. C not supported for scheduled group backup; A/B unrelated.

### S31 — Block sizing (Choose ONE)
An archive-log processor performs large sequential reads; high random IOPS not needed. It meets measured throughput on 0-VPU storage and cost is paramount.
A. Ultra High regardless of measurement
B. Higher Performance
C. File Storage solely for IOPS
D. Lower Cost
Key: D. A/B overprovision absent need; C changes access model. Lower Cost is not universally highest throughput.

### S32 — File access isolation (Choose TWO)
Two sets of clients use same File Storage export. Analytics clients should have read-only NFS access, while editors write, with network connectivity already healthy. What should be checked?
A. Object versioning
B. NFS export options by client CIDR
C. File UNIX permissions/UIDs
D. IGW
Key: B,C. B enforces export access; C governs file access subject to RO. D/A unrelated.

### S33 — FSS diagnosis (Choose ONE)
Client has valid export and UNIX permissions but TCP connectivity to mount target fails; subnet ACL lacks response rule for stateless traffic. Best action?
A. Repair route/NSG/security-list connectivity including required return path
B. Change local mount directory name
C. Change IAM read to manage
D. Add bucket retention
Key: A. C doesn't affect NFS packets; B not network; D unrelated.

### S34 — Filesystem terminology (Choose ONE)
An NFS client accesses an exported shared directory through a mount target and exposes it in a local directory named team. What is that local directory?
A. Export path
B. Mount target
C. Object namespace
D. Mount point path
Key: D. B is the network endpoint; A is the remote shared directory; C object storage.

## Integrated design
### S35 — Private application (Choose THREE)
App instances must be nonpublic, call Object Storage without user secrets or public internet, and expose HTTPS via a public application LB. Which choices support that?
A. Private app subnet with appropriate backend rules
B. Shared administrator auth token
C. Service gateway and correct service route
D. Dynamic group and least-privilege object policy
E. Public IP on every app VM
Key: A,C,D. A allows private backends, C private API path, D workload authorization. E violates nonpublic design; B credential risk.

### S36 — DR (Choose TWO)
A regional outage recovery plan targets <=30 minutes of data loss and <=2 hours to restore service. Which actions support evaluating these requirements?
A. Assume a local clone is cross-region DR
B. Measure backup/replication lag against 30-minute RPO
C. Test end-to-end regional recovery against 2-hour RTO
D. Assume a load balancer protects data against every regional outage
Key: B,C. D is not data recovery, A may share region failure; verify independence and recovery tests.

### S37 — DNS steering (Choose ONE)
A global storefront has healthy regional endpoints. Users must be directed to endpoints based on their geographic location, not company ASN or IP prefix.
A. Geolocation steering
B. ASN steering
C. NFS export options
D. NAT
Key: A. B routes by network autonomous system; D address translation; C file access.

### S38 — Security rules (Choose TWO)
A subnet has two security lists; one allows HTTPS ingress. An app VNIC also belongs to an NSG with no HTTPS rule. No other blocking control is present. Which statements are true?
A. Multiple lists can be applied to a subnet
B. Security rules provide additive allows
C. Missing NSG HTTPS rule overrides security list allow
D. NSGs always affect every VNIC in the subnet
Key: A,B. C assumes deny precedence; D applies subnet-level semantics to an NSG.

### S39 — Public address mapping (Choose TWO)
A VM is running in a public subnet. Architect wants add another private IP later and map a public IP where eligible.
A. All instances automatically receive secondary private IP at creation
B. Add a secondary private IP on an eligible existing VNIC
C. VM needs replacement to obtain any secondary private IP
D. Assign public IP to an eligible private IP
Key: B,D. C and A false: secondary address is separately configured.

### S40 — Boot volume (Choose TWO)
An old VM must be terminated but its operating-system data kept for a replacement compatible instance. Which are true?
A. Preserve boot volume on termination
B. Terminating a VM always deletes its boot volume
C. Only the exact original shape is universally required for boot reuse
D. Boot volume can be included with other volumes in a volume group
Key: A,D. B ignores preserve option; C overstates compatibility requirements.

### S41 — Versioning (Choose ONE)
A team uploads new content under the same object key into an enabled-versioning bucket. They need the prior version available separately.
A. Old data held only in temporary multipart parts
B. Upload rejected by versioning
C. Prior version retained, new current version created
D. Prior version forcibly moved to Archive bucket
Key: C. D/B/A misdescribe object versioning.

### S42 — NFS controls (Choose FOUR)
A File Storage threat model includes control-plane authorization, TCP connection reachability, export-level access, and file permissions. Which four controls fit?
A. IAM policy
B. UNIX file permissions
C. Object lifecycle
D. NFS export options
E. DNS geolocation
F. Network security rules
Key: A,B,D,F. E is traffic steering, C object data lifecycle; the four selected layers act on distinct gates.

### S43 — Security posture (Choose ONE)
A sensitive compartment must reject prohibited insecure resource configurations at creation, rather than merely report them afterward.
A. Security Zones appropriate recipe
B. Budget alert
C. Flow Logs alone
D. PAR
Key: A. A enforces applicable guardrails; B cost, C record, D object access.

### S44 — Patch management (Choose ONE)
Several supported Oracle Linux VMs need coordinated OS security patch management with centralized inventory. Which service is intended?
A. OS Management Hub
B. Registry
C. Networking
D. Object archive
Key: A. B container images, C packet connectivity, D cold storage.

### S45 — VCN reachability (Choose TWO)
Two same-region VCNs have identical overlapping IPv4 CIDRs and teams want conventional direct local peering. What should architect prioritize?
A. Assume a service gateway automatically connects VCNs
B. Ensure proper route and security configuration after peering
C. Use IGW to legally bypass overlap while retaining private peering
D. Resolve overlap through addressing redesign before peering
Key: B,D. C is public connectivity not private peering; A only supported Oracle services.

### S46 — Routing versus authorization (Choose ONE)
A VM has service gateway connectivity to Object Storage and receives an authorization error from the API. No network timeouts occur. Which next investigation is most relevant?
A. Replace service gateway with public IP
B. Change DNS geolocation
C. Increase block volume VPUs
D. Dynamic-group matching and bucket/object IAM permissions
Key: D. A abandons private path without solving authorization; B/C unrelated.

### S47 — Cost and availability (Choose ONE)
A production service must not be interrupted due to reclaimed preemptible capacity. Which capacity choice should not be relied on as its only fleet type?
A. Preemptible
B. Reserved capacity where requirements justify it
C. On-demand
D. Dedicated host when required
Key: A. Reclaimable instances fail constraint; C/B/D don't have that defining preemptible behavior, though each still needs HA.

### S48 — Confidential data (Choose ONE)
A team already encrypts storage and TLS traffic. It additionally wants hardware-backed protections for sensitive data during processing on supported compute shapes.
A. Capacity quota
B. Confidential computing
C. Object tier change
D. DNS steering
Key: B. B protects in-use data. C storage cost, D routing by DNS, A allocation.

### S49 — Multipart and retention (Choose ONE)
A failed multipart upload remains uncommitted in a bucket with an active retention rule. Which statement best describes that incomplete upload?
A. Retention prevents removal of all uncommitted parts forever
B. Failed upload automatically activates versioning
C. Uncommitted uploads are not protected by retention
D. Multipart upload creates an NFS export
Key: C. A overextends retention to incomplete objects; D/B unrelated.

### S50 — Least privilege and visibility (Choose ONE)
Operations staff only need to list resources in a compartment, not see sensitive configuration or modify anything. What should architect do first?
A. Grant manage all-resources in tenancy
B. Grant Vault key management
C. Evaluate inspect on the narrow required resource family and compartment against the permission reference
D. Assign domain admin to everyone
Key: C. A/D/B exceed scope and don't express least privilege; inspect details depend on resource type.
