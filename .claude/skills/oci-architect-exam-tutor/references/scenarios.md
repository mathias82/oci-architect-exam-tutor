# Original scenario seeds (not official exam questions)

Use these 50 independent original items for drill or as templates. Keep the answers hidden. For each new session rotate these seeds and generate distinct unseen scenarios from the theory (with current docs checks); don't count repeated seeds as unseen readiness evidence. All explanations are in English. "Choose N" means exact selection.

## Contents

- IAM/governance (S01–S06)
- Networking (S07–S17)
- Compute and operations (S18–S22)
- Storage (S23–S34)
- Integrated and additional design (S35–S50)

## IAM/governance
### S01 — IAM scope (Choose TWO)
Root has siblings Dev and Prod. Dev contains Test. A group can manage virtual-network-family in Dev only. Which resources are within its authorized scope?
A. Root VCNs
B. Dev VCNs
C. Prod VCNs
D. Test VCNs
Key: B,D. A/C are outside the downward scope. B is named scope; D inherits it. Clue: hierarchy flows down only.

### S02 — IAM additive policies (Choose ONE)
A group can manage volumes in tenancy via one policy. A second policy allows manage volumes in Dev except VOLUME_DELETE. Can the group delete a Dev volume?
A. No, the more specific condition overrides
B. Yes, the first policy independently grants it
C. No, OCI requires a deny policy first
D. Only if a quota is unset
Key: B. A misreads additive grants; C is not how these allow statements work; D is allocation, not authorization.

### S03 — Secretless service calls (Choose TWO)
A VM job needs to list files in a private Object Storage bucket without long-lived user credentials. What is the IAM pattern?
A. Dynamic group matching the VM
B. Add SSH public key to bucket
C. Least-privilege policy for the dynamic group
D. Store admin API key in its image
Key: A,C. A identifies workload, C authorizes it. B is unrelated; D violates the credential constraint.

### S04 — Domain region (Choose ONE)
A tenancy subscribes to Ashburn and Frankfurt; a custom engineering identity domain exists only in Ashburn. Users have appropriate resource policies but cannot operate on Frankfurt OCI resources. What should be changed?
A. Replicate the domain to Frankfurt
B. Move the Frankfurt VCN to root
C. Configure NAT
D. Convert users to default domain admins
Key: A. B/C do not solve IAM replication; D is unnecessary privilege escalation.

### S05 — Cost governance (Choose TWO)
A sandbox needs an email when monthly spend exceeds a target, and must prohibit new GPU allocation.
A. Budget with alert
B. Zero applicable GPU quota
C. Security list
D. Auth token
Key: A,B. A alerts, B caps allocation; C is traffic filtering, D authentication.

### S06 — Authentication methods (Choose ONE)
A vendor integration supports basic token-based registry authentication but cannot implement OCI request signing. Which credential fits?
A. API signing private key
B. Auth token
C. Instance SSH key
D. VCN OCID
Key: B. A requires signing; C is OS login; D only identifies a resource.

## Networking
### S07 — Gateway selection (Choose TWO)
A private VM must access Object Storage without public internet routing and also fetch patches from a public vendor host. Which paths are needed?
A. Service gateway with appropriate service route
B. NAT gateway with internet route
C. IGW alone without public IP
D. LPG to the internet
Key: A,B. A isolates supported OCI service traffic; B handles external egress with replies. C does not give private IP internet access; D is VCN peering.

### S08 — Return path (Choose TWO)
Two private VCNs connect via a DRG. Forward route exists. Destination subnet has only stateless ingress TCP 443. The source outbound rule is stateful; destination cannot respond. What must be verified?
A. Return route from destination to source
B. Destination stateless egress rule permitting response traffic
C. A public IP for every host
D. A PAR URL
Key: A,B. Routing and stateless reply permission are distinct. C/D do not enable this private TCP flow.

### S09 — Longest prefix (Choose ONE)
A private subnet route table has 0.0.0.0/0 → NAT and 10.40.0.0/16 → DRG. The VM connects to 10.40.1.5. Which route is selected?
A. NAT because it is default
B. DRG because /16 is more specific
C. Both simultaneously
D. Service gateway
Key: B. A is less specific, C not ordinary longest-prefix routing, D no matching rule.

### S10 — Missing route (Choose ONE)
A private subnet has a service gateway route only for supported Oracle services. Its VM tries a public non-Oracle endpoint. No other applicable route exists.
A. IGW inferred automatically
B. Traffic dropped
C. Service gateway forwards arbitrary public traffic
D. DRG chosen automatically
Key: B. A/C/D are unsupported fallback assumptions.

### S11 — Private peering (Choose TWO)
Two departments in the same region have nonoverlapping VCNs and need private traffic without sending it through on-premises. Which two options fit if routes and authorization are configured?
A. LPG peering
B. Shared DRG
C. Separate NAT gateways
D. Public IPs through IGW
Key: A,B. C gives outbound internet; D violates private path.

### S12 — Hybrid design (Choose ONE)
Financial workloads require encrypted IP traffic between on-premises and OCI over public network connectivity. Which solution directly meets that requirement?
A. Site-to-Site VPN using IPSec
B. FastConnect private circuit alone with no encryption arrangement
C. Service gateway
D. Private DNS
Key: A. B is dedicated routing, not encryption on its own; C accesses OCI service endpoints; D resolves names.

### S13 — App-aware filtering (Choose ONE)
Three app VNICs and two unrelated VNICs share one subnet. A firewall permission should apply to the app VNICs only.
A. Subnet-wide security list
B. NSG containing the app VNICs
C. DRG route table
D. DNS steering
Key: B. A covers subnet VNICs; C routing; D endpoint selection.

### S14 — Load balancing (Choose ONE)
An API gateway-like front end must direct /orders to one backend set and /payments to another based on HTTP path. Which OCI service feature?
A. Network Load Balancer flow hashing
B. Load Balancer HTTP routing policy
C. NAT
D. DNS geolocation
Key: B. A does not parse HTTP path; C outbound translation; D DNS has no URL path.

### S15 — DNS across networks (Choose TWO)
An OCI resolver in VCN A must query private records served in VCN B. Assuming routing and rules are set, what endpoints are needed?
A. Forwarding endpoint in A
B. Listening endpoint in B
C. IGW in both networks
D. Archive bucket
Key: A,B. A sends DNS queries; B receives. C isn't required for private connectivity; D unrelated.

### S16 — Packet observation (Choose ONE)
Security analysts need mirrored packets from a supported VTAP source delivered to a supported collection target. Which is the relevant OCI target according to the current OCI documentation?
A. Network Load Balancer
B. Network Visualizer
C. DNS resolver
D. Vault
Key: A. B displays topology; C DNS; D key management.

### S17 — Diagnosis (Choose ONE)
A network lead needs a diagram of deployed VCN and subnet relationships rather than individual connection records. Which tool?
A. Flow Logs
B. Network Visualizer
C. Object lifecycle policy
D. OS Management Hub
Key: B. A logs flows, C object administration, D patching.

## Compute and operations
### S18 — Autoscaling types (Choose ONE)
A fleet has metric-based autoscaling configured. Admin wants to add scheduled size policies into that same configuration. Which is true?
A. Add schedules alongside metric policy
B. Create another config for same pool
C. Choose metric mode or schedule mode; one configuration per pool
D. Add a load balancer and both modes become valid
Key: C. A mixes mutually exclusive policy types; B violates one-per-pool; D LB does not change constraint.

### S19 — Scheduled scaling (Choose TWO)
A weekday policy sets a pool to 12 at 07:00 UTC; off-hours must restore size 4. Which statements hold?
A. Target 12 means add 12 instances
B. Target is 12 total
C. Separate scale-in schedule is required to automatically return to 4
D. Initial size automatically resets it each evening
Key: B,C. A is increment confusion; D assumes nonexistent reset.

### S20 — Capacity and performance (Choose ONE)
A nightly analytics batch checkpoints progress and may be interrupted, prioritizing compute cost. Which capacity option fits?
A. Preemptible
B. Dedicated VM host
C. Capacity reservation as required
D. Always-on bare metal
Key: A. B/C/D may be appropriate elsewhere but don't match interruption-tolerant cost objective.

### S21 — Metric (Choose ONE)
An application has 25% CPU and 95% memory use; throughput degrades from GC pressure. Fleet scales by CPU only. Best next adjustment?
A. Switch scale-out metric to memory where supported
B. Increase CPU threshold further
C. Add archive storage
D. Replace DRG
Key: A. A aligns with measured bottleneck; B delays scale; C/D unrelated.

### S22 — HA (Choose ONE)
The region has one AD and a three-node stateless service. Requirement is reduce single hardware-group outage impact without changing region.
A. Spread replicas across fault domains and use LB
B. Place all replicas on same host
C. Use three buckets
D. Reserve capacity only
Key: A. B concentrates failure; C data storage unrelated; D doesn't distribute existing replicas.

## Storage
### S23 — Object access (Choose ONE)
A content bucket serves many frequent low-latency reads. Which storage tier is the best conventional fit?
A. Archive
B. Infrequent Access
C. Standard
D. Boot volume
Key: C. A needs restore, B immediate but optimized for rare reads, D not object tier.

### S24 — Auto-tiering (Choose TWO)
Standard bucket holds 20 MiB logs whose access frequency drops unpredictably. Which are true?
A. Auto-tiering monitors access patterns
B. Auto-tiering immediately moves all 20 MiB objects to Archive
C. Eligible cold objects move to Infrequent Access
D. Auto-tiering is configured per object only
Key: A,C. B is wrong tier/eligibility; D is bucket-level.

### S25 — Retention timing (Choose TWO)
A bucket gains an unlocked 12-month time-bound rule today. Object Alpha was modified 15 months ago; Beta 5 months ago. No other constraints.
A. Alpha has already met duration
B. Both acquire new full 12-month retention
C. Beta remains protected ~7 months
D. All objects expire as soon as rule exists
Key: A,C. B ignores last modified; D confuses retention with lifecycle expiration.

### S26 — Retention versus versioning (Choose ONE)
A bucket has enabled versioning. A compliance team wants to add active retention without changing versioning state. What is valid?
A. Both supported without changes
B. Enabled versioning conflicts with active retention; plan a compatible configuration
C. Use multipart upload to bypass retention for committed data
D. Move bucket to public access
Key: B. A conflicts; C is not legitimate retention control; D unsafe and unrelated.

### S27 — Temporary sharing (Choose ONE)
A contractor needs read access to just one private object for 48 hours with no IAM account. Which is appropriately scoped?
A. Make bucket public
B. Share admin API key
C. Object-specific expiring read PAR
D. Give access to VCN
Key: C. A/B too broad; D doesn't authorize object API access. Treat PAR URL as bearer credential.

### S28 — Backup and clones (Choose TWO)
QA needs a separate usable point-in-time copy of a live database disk without the backup-and-restore workflow. Which statements are accurate?
A. Clone directly copies source volume
B. Source modifications after clone automatically appear in it
C. Cloning can also operate on volume groups
D. A clone is necessarily an Object Storage backup
Key: A,C. B false point-in-time semantics; D conflates backup and clone.

### S29 — Predefined backup policies (Choose ONE)
A volume requires weekly recovery points kept four weeks, monthly retained 12 months, annual retained 5 years; daily points unnecessary. Which smallest matching predefined policy?
A. Bronze
B. Gold
C. Silver
D. Platinum
Key: C. Bronze lacks weekly; Gold exceeds required cadence; Platinum isn't predefined in public OCI.

### S30 — Volume group backup (Choose ONE)
Application spans several block and boot volumes. The architect needs scheduling with configurable retention and automated region copy. What should be selected?
A. Oracle-defined Silver on volume group
B. User-defined backup policy for volume group, with copy configured
C. Object PAR
D. VTAP
Key: B. A not supported for scheduled group backup; C/D unrelated.

### S31 — Block sizing (Choose ONE)
An archive-log processor performs large sequential reads; high random IOPS not needed. It meets measured throughput on 0-VPU storage and cost is paramount.
A. Ultra High regardless of measurement
B. Lower Cost
C. Higher Performance
D. File Storage solely for IOPS
Key: B. A/C overprovision absent need; D changes access model. Lower Cost is not universally highest throughput.

### S32 — File access isolation (Choose TWO)
Two sets of clients use same File Storage export. Analytics clients should have read-only NFS access, while editors write, with network connectivity already healthy. What should be checked?
A. NFS export options by client CIDR
B. File UNIX permissions/UIDs
C. IGW
D. Object versioning
Key: A,B. A enforces export access; B governs file access subject to RO. C/D unrelated.

### S33 — FSS diagnosis (Choose ONE)
Client has valid export and UNIX permissions but TCP connectivity to mount target fails; subnet ACL lacks response rule for stateless traffic. Best action?
A. Change IAM read to manage
B. Repair route/NSG/security-list connectivity including required return path
C. Change local mount directory name
D. Add bucket retention
Key: B. A doesn't affect NFS packets; C not network; D unrelated.

### S34 — Filesystem terminology (Choose ONE)
Client runs mount using remote endpoint 10.0.0.7:/shared and local path /mnt/team. What is /mnt/team?
A. Mount target
B. Export path
C. Mount point path
D. Object namespace
Key: C. A is IP/network endpoint; B remote path /shared; D object storage.

## Integrated design
### S35 — Private application (Choose THREE)
App instances must be nonpublic, call Object Storage without user secrets or public internet, and expose HTTPS via a public application LB. Which choices support that?
A. Private app subnet with appropriate backend rules
B. Service gateway and correct service route
C. Dynamic group and least-privilege object policy
D. Public IP on every app VM
E. Shared administrator auth token
Key: A,B,C. A allows private backends, B private API path, C workload authorization. D violates nonpublic design; E credential risk.

### S36 — DR (Choose TWO)
A regional outage recovery plan targets <=30 minutes of data loss and <=2 hours to restore service. Which actions support evaluating these requirements?
A. Measure backup/replication lag against 30-minute RPO
B. Test end-to-end regional recovery against 2-hour RTO
C. Assume a load balancer protects data against every regional outage
D. Assume a local clone is cross-region DR
Key: A,B. C is not data recovery, D may share region failure; verify independence and recovery tests.

### S37 — DNS steering (Choose ONE)
A global storefront has healthy regional endpoints. Users must be directed to endpoints based on their geographic location, not company ASN or IP prefix.
A. ASN steering
B. Geolocation steering
C. NAT
D. NFS export options
Key: B. A routes by network autonomous system; C address translation; D file access.

### S38 — Security rules (Choose TWO)
A subnet has two security lists; one allows HTTPS ingress. An app VNIC also belongs to an NSG with no HTTPS rule. No other blocking control is present. Which statements are true?
A. Missing NSG HTTPS rule overrides security list allow
B. Security rules provide additive allows
C. Multiple lists can be applied to a subnet
D. NSGs always affect every VNIC in the subnet
Key: B,C. A assumes deny precedence; D applies subnet-level semantics to an NSG.

### S39 — Public address mapping (Choose TWO)
A VM is running in a public subnet. Architect wants add another private IP later and map a public IP where eligible.
A. Add a secondary private IP on an eligible existing VNIC
B. VM needs replacement to obtain any secondary private IP
C. Assign public IP to an eligible private IP
D. All instances automatically receive secondary private IP at creation
Key: A,C. B and D false: secondary address is separately configured.

### S40 — Boot volume (Choose TWO)
An old VM must be terminated but its operating-system data kept for a replacement compatible instance. Which are true?
A. Preserve boot volume on termination
B. Boot volume can be included with other volumes in a volume group
C. Terminating a VM always deletes its boot volume
D. Only the exact original shape is universally required for boot reuse
Key: A,B. C ignores preserve option; D overstates compatibility requirements.

### S41 — Versioning (Choose ONE)
A team uploads new content under the same object key into an enabled-versioning bucket. They need the prior version available separately.
A. Prior version retained, new current version created
B. Prior version forcibly moved to Archive bucket
C. Upload rejected by versioning
D. Old data held only in temporary multipart parts
Key: A. B/C/D misdescribe object versioning.

### S42 — NFS controls (Choose FOUR)
A File Storage threat model includes control-plane authorization, TCP connection reachability, export-level access, and file permissions. Which four controls fit?
A. IAM policy
B. DNS geolocation
C. Network security rules
D. NFS export options
E. UNIX file permissions
F. Object lifecycle
Key: A,C,D,E. B is traffic steering, F object data lifecycle; the four selected layers act on distinct gates.

### S43 — Security posture (Choose ONE)
A sensitive compartment must reject prohibited insecure resource configurations at creation, rather than merely report them afterward.
A. Security Zones appropriate recipe
B. Budget alert
C. Flow Logs alone
D. PAR
Key: A. A enforces applicable guardrails; B cost, C record, D object access.

### S44 — Patch management (Choose ONE)
Several supported Oracle Linux VMs need coordinated OS security patch management with centralized inventory. Which service is intended?
A. Registry
B. OS Management Hub
C. Networking
D. Object archive
Key: B. A container images, C packet connectivity, D cold storage.

### S45 — VCN reachability (Choose TWO)
Two same-region VCNs have identical overlapping IPv4 CIDRs and teams want conventional direct local peering. What should architect prioritize?
A. Resolve overlap through addressing redesign before peering
B. Ensure proper route and security configuration after peering
C. Use IGW to legally bypass overlap while retaining private peering
D. Assume a service gateway automatically connects VCNs
Key: A,B. C is public connectivity not private peering; D only supported Oracle services.

### S46 — Routing versus authorization (Choose ONE)
A VM has service gateway connectivity to Object Storage and receives an authorization error from the API. No network timeouts occur. Which next investigation is most relevant?
A. Dynamic-group matching and bucket/object IAM permissions
B. Replace service gateway with public IP
C. Change DNS geolocation
D. Increase block volume VPUs
Key: A. B abandons private path without solving authorization; C/D unrelated.

### S47 — Cost and availability (Choose ONE)
A production service must not be interrupted due to reclaimed preemptible capacity. Which capacity choice should not be relied on as its only fleet type?
A. Preemptible
B. On-demand
C. Reserved capacity where requirements justify it
D. Dedicated host when required
Key: A. Reclaimable instances fail constraint; B/C/D don't have that defining preemptible behavior, though each still needs HA.

### S48 — Confidential data (Choose ONE)
A team already encrypts storage and TLS traffic. It additionally wants hardware-backed protections for sensitive data during processing on supported compute shapes.
A. Confidential computing
B. Object tier change
C. DNS steering
D. Capacity quota
Key: A. A protects in-use data. B storage cost, C routing by DNS, D allocation.

### S49 — Multipart and retention (Choose ONE)
A failed multipart upload remains uncommitted in a bucket with an active retention rule. Which statement best describes that incomplete upload?
A. Retention prevents removal of all uncommitted parts forever
B. Uncommitted uploads are not protected by retention
C. Multipart upload creates an NFS export
D. Failed upload automatically activates versioning
Key: B. A overextends retention to incomplete objects; C/D unrelated.

### S50 — Least privilege and visibility (Choose ONE)
Operations staff only need to list resources in a compartment, not see sensitive configuration or modify anything. What should architect do first?
A. Grant manage all-resources in tenancy
B. Evaluate inspect on the narrow required resource family and compartment against the permission reference
C. Assign domain admin to everyone
D. Grant Vault key management
Key: B. A/C/D exceed scope and don't express least privilege; inspect details depend on resource type.
