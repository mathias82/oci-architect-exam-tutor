# Advanced mixed OCI architecture practice — exam-oriented original scenarios

40 independently authored scenarios inspired by publicly documented OCI Architect Associate 2026 (1Z0-1072-26) study objectives, common architecture decisions and publicly documented feature constraints. These are not actual certification items or question dumps. No claim is made that their difficulty or weighting exactly matches the official exam. The study curriculum is Oracle MyLearn: Become an OCI Architect Associate. Use unique variants for unseen mocks. Store each final answer mapping before presenting the question; show the stem and options only, and do not reveal the title/domain if it would hint at the solution. After the learner responds, explain all options individually in English. Recheck service details before scoring.

## IAM

### X01 — Inherited privilege in nested compartments (Choose ONE)
A tenancy contains Apps, which contains QA and Prod. A parent-attached policy grants a team manage block volumes in Apps; another statement in QA permits only read. The team must stop modifying QA while retaining access to Prod. Which change actually removes its QA write grant?
A. Add a read-only statement in QA without changing the parent grant.
B. Attach a network security group to the QA instances.
C. Move the QA policy to the root compartment.
D. Replace or narrow the broad Apps grant so it no longer grants manage in QA; retain explicit Prod permissions.

Key: D.

- A — **Incorrect:** A read statement does not override a manage grant.
- B — **Incorrect:** Network rules do not revoke control-plane authorization.
- C — **Incorrect:** Moving the weaker statement does not cancel the broader grant.
- D — **Correct:** Permissions are additive and inherited down the hierarchy; remove the granting path, not merely add a weaker grant.

Sources: Oracle documentation: Policy inheritance; Oracle documentation: How IAM policies work.

### X02 — Secretless data-job migration (Choose TWO)
A batch application is moved from a developer's laptop onto OCI compute. It must read objects under its workload identity without distributing user API signing keys. Which TWO changes are required?
A. Add the instance's private IP to a personal user group.
B. Define a dynamic group matching the intended compute resources.
C. Grant the dynamic group the required Object Storage data permissions.
D. Create an SSH key pair for every object read.
E. Make the bucket public to avoid credentials.

Key: B,C.

- A — **Incorrect:** Group membership for compute resources is handled by the dynamic-group mechanism.
- B — **Correct:** This selects the resource principals allowed to act as the workload.
- C — **Correct:** Membership does not independently authorize data operations.
- D — **Incorrect:** SSH keys authenticate OS logins, not OCI object API requests.
- E — **Incorrect:** This exceeds the private-access requirement.

Sources: Oracle documentation: Calling services from instances; Oracle documentation: How IAM policies work.

### X03 — Credential rotation (Choose ONE)
Two third-party services use the same IAM user's two active auth tokens. A third integration requires another token for that user. Which statement applies?
A. Create a new API signing key and use its private PEM as a third auth token.
B. Wait until existing auth tokens expire automatically.
C. The user must retire an existing token before creating another or use a separate appropriate identity.
D. Create a third token because existing ones do not expire.

Key: C.

- A — **Incorrect:** The authentication mechanisms are distinct.
- B — **Incorrect:** Auth tokens do not automatically expire.
- C — **Correct:** OCI limits each user to two auth tokens at a time.
- D — **Incorrect:** Nonexpiration does not remove the quantity limit.

Sources: Oracle documentation: Working with auth tokens.

### X04 — Custom domain regional failure (Choose ONE)
An additional identity domain exists in region X. User permissions explicitly grant the requested resources in region Y, but the domain is not available there. Which change addresses the identity-domain issue without escalating privileges?
A. Give all users tenancy administrator access.
B. Create a VCN service gateway in region Y.
C. Enable object storage cross-region replication.
D. Replicate the additional identity domain to region Y.

Key: D.

- A — **Incorrect:** Privilege escalation does not make the missing domain available.
- B — **Incorrect:** Network service access is distinct from IAM domain replication.
- C — **Incorrect:** Bucket data replication is unrelated to identity domain availability.
- D — **Correct:** The region must have the additional domain available; the existing resource authorization still applies.

Sources: Oracle documentation: Managing identity domain regions.

### X05 — Compartment boundary and policy scope (Choose ONE)
An engineering group needs permissions for parent Dev and its child Dev/Test, but not sibling Finance. Which policy scope is the appropriate starting point?
A. Grant the required service actions in compartment Dev.
B. Grant the actions in tenancy, then add inspect in Finance.
C. Grant the actions only in Dev/Test.
D. Grant the actions in Finance with a policy name containing Dev.

Key: A.

- A — **Correct:** The child inherits the grant while the sibling remains out of scope.
- B — **Incorrect:** The broad tenancy grant still applies in Finance.
- C — **Incorrect:** A child scope does not grant actions in its parent.
- D — **Incorrect:** A policy name does not alter its target scope.

Sources: Oracle documentation: Policy inheritance; Oracle documentation: How IAM policies work.

### X06 — Backup administration separation (Choose ONE)
A platform team needs to administer volume backup policies and backups without authority to launch arbitrary Compute instances. Which approach follows least privilege?
A. Grant manage all-resources in tenancy and rely on team convention.
B. Grant the required block-volume, backup and policy-assignment permissions in the needed scope, not blanket Compute management.
C. Grant only manage instance-family.
D. Grant object read access to the backups' internal storage only.

Key: B.

- A — **Incorrect:** This grants many unrelated capabilities.
- B — **Correct:** Service-specific grants can separate backup administration from instance creation.
- C — **Incorrect:** Instance management is not a substitute for all relevant volume backup operations.
- D — **Incorrect:** Managed Block Volume backup administration uses its service resource permissions.

Sources: Oracle documentation: Common IAM policies; Oracle documentation: How IAM policies work.

## Networking

### X07 — Selective service and internet paths (Choose TWO)
Private workloads need OS updates from arbitrary internet endpoints and private access to supported OCI service endpoints. Which TWO routing mechanisms should be configured, with appropriate rules?
A. NAT gateway for workload-initiated external internet traffic.
B. Internet gateway alone with public IPs on all workloads.
C. DRG alone with no external connectivity or service routes.
D. Service gateway for the supported Oracle service network routes.
E. Object Storage lifecycle rules.

Key: A,D.

- A — **Correct:** It enables outbound internet connectivity without assigning public IPs to the instances.
- B — **Incorrect:** This conflicts with the private-workload requirement.
- C — **Incorrect:** A virtual router does not itself provide both paths.
- D — **Correct:** It provides a private path to supported service endpoints.
- E — **Incorrect:** Lifecycle controls object management, not subnet routing.

Sources: Oracle documentation: NAT gateway; Oracle documentation: Service gateway; Oracle documentation: VCN routing scenarios.

### X08 — Unexpected connection failure (Choose ONE)
An engineer adds an ingress rule permitting client TCP packets to a service using stateless mode. Routing works both directions, but the request receives no reply because no rule permits the reply. Which security rule is needed?
A. A corresponding stateless egress rule for the reply traffic from the service port toward the client.
B. Add a subnet route to a NAT gateway for the private reply.
C. Another identical stateless ingress rule on the service VNIC.
D. Permit only egress packets whose destination port equals the server's listening port.

Key: A.

- A — **Correct:** Stateless filtering does not create automatic return allowances.
- B — **Incorrect:** The scenario already has correct private return routing; NAT is not a security rule.
- C — **Incorrect:** Duplicate ingress does not authorize the opposite direction.
- D — **Incorrect:** The reply's source port is the server port; its destination is the client's source port.

Sources: Oracle documentation: Security rules.

### X09 — Network reachability vs authorization (Choose TWO)
A VCN subnet has a correct route through a DRG to another VCN, but a newly deployed VM's service is unreachable. A route inspection confirms destination routing both ways. Which TWO other gates should be investigated?
A. The guest firewall or service listener on the intended port.
B. Volume VPU level only.
C. Security rules on the relevant source and destination resources.
D. The name of the compartment only.
E. Object Storage bucket public access.

Key: A,C.

- A — **Correct:** The application endpoint must actually accept connections.
- B — **Incorrect:** Disk performance configuration does not permit TCP connections.
- C — **Correct:** Routing does not guarantee traffic is allowed.
- D — **Incorrect:** Names do not control transport reachability.
- E — **Incorrect:** Bucket access is not a gate for this VM-to-VM connection.

Sources: Oracle documentation: Security rules; Oracle documentation: Creating DRG attachments.

### X10 — Shared DRG identity and routing (Choose ONE)
Three nonoverlapping VCNs in one region need centralized private routing. A fourth independent DRG is proposed for each additional VCN attachment. Which fact supports a simpler design?
A. A DRG automatically creates a public IP for every VCN member.
B. Local VCN peering always requires a separate DRG per VCN.
C. One DRG can attach to multiple VCNs, whereas an individual VCN can attach to one DRG at a time.
D. Every VCN can attach to unlimited DRGs but each DRG accepts only one VCN.

Key: C.

- A — **Incorrect:** Private routing attachments do not assign public addresses.
- B — **Incorrect:** A common upgraded DRG supports local peering.
- C — **Correct:** A shared DRG supports central routing using appropriate route tables and security rules.
- D — **Incorrect:** The documented attachment cardinality is the opposite.

Sources: Oracle documentation: Creating DRG attachments; Oracle documentation: Local VCN peering.

### X11 — Isolated spokes and on-premises hub (Choose ONE)
Two VCNs must both reach an on-premises network over a shared DRG, but must not gain spoke-to-spoke connectivity by default. Which approach addresses the isolation requirement?
A. Configure DRG routing and route distributions to allow the intended office prefixes while omitting unwanted inter-spoke paths; apply security controls.
B. Give both spokes the same CIDR to force isolation.
C. Connect both VCNs to a DRG and assume default routing isolates them.
D. Create a public bucket for each VCN.

Key: A.

- A — **Correct:** Custom routing can restrict the connectivity matrix.
- B — **Incorrect:** Overlapping ranges create ambiguous routing rather than a safe isolation plan.
- C — **Incorrect:** Default DRG policies may allow routing between attachments.
- D — **Incorrect:** Bucket access does not enforce network segmentation.

Sources: Oracle documentation: Remote VCN peering; Oracle documentation: Creating DRG attachments.

### X12 — Routing collision (Choose ONE)
Two application networks in separate VCNs both use the same private network prefix of length 16. A design proposes ordinary direct VCN peering to route traffic between identically addressed subnets. Which action best addresses the problem?
A. Add the same destination prefix twice with different names.
B. Use nonoverlapping addressing for ordinary peering, or separately design a supported translation architecture if renumbering is impossible.
C. Change the security list from stateful to stateless.
D. Use the same DRG without any specialized design.

Key: B.

- A — **Incorrect:** Route names do not disambiguate identical destination addresses.
- B — **Correct:** Plain peering cannot disambiguate overlapping prefixes.
- C — **Incorrect:** Packet filter mode does not resolve address overlap.
- D — **Incorrect:** A DRG alone does not solve overlapping address spaces.

Sources: Oracle documentation: Local VCN peering; Oracle documentation: Remote VCN peering.

### X13 — Regional topology review (Choose ONE)
A platform owner wants a map showing the region's deployed VCNs and their connectivity relationships before reviewing a change. Which service best fits the initial task?
A. Block Volume replication
B. Network Visualizer
C. VCN Flow Logs
D. VTAP

Key: B.

- A — **Incorrect:** Storage replication does not model network connectivity.
- B — **Correct:** It represents deployed network topology visually.
- C — **Incorrect:** Flow records show observed traffic, not the requested topology map.
- D — **Incorrect:** Packet mirroring is for traffic inspection, rather than topology mapping.

Sources: Oracle documentation: Network Visualizer topology.

### X14 — Packet mirror versus records (Choose TWO)
A team first needs records of accepted and rejected VNIC traffic, then a separate mechanism to inspect selected mirrored packets. Which TWO services satisfy the respective purposes?
A. Object Storage versioning for rejected connection records.
B. Network Visualizer for raw packet capture.
C. DNS geolocation for detailed packet content.
D. VTAP with capture filter and supported target for selected packet mirroring.
E. VCN Flow Logs for flow records.

Key: D,E.

- A — **Incorrect:** Versioning preserves object versions rather than generating network telemetry.
- B — **Incorrect:** Visualization of topology is not packet mirroring.
- C — **Incorrect:** Steering policies make DNS response decisions.
- D — **Correct:** VTAP sends copies of matching network traffic to a chosen target.
- E — **Correct:** Flow logs capture network flow information.

Sources: Oracle documentation: VCN flow logs; Oracle documentation: Virtual Test Access Point.

### X15 — Inactive packet mirror (Choose ONE)
An operator creates a VTAP, specifies an appropriate source, capture filter and supported target, but no traffic is mirrored. The resource is still displayed as STOPPED. What is the first corrective step?
A. Start the VTAP and then verify matching traffic and target readiness.
B. Delete and recreate every VCN route table.
C. Replace the capture filter with a volume backup schedule.
D. Change the selected target to an object bucket.

Key: A.

- A — **Correct:** A newly created VTAP can be stopped and does not mirror until started.
- B — **Incorrect:** The stated stopped resource provides a more direct explanation.
- C — **Incorrect:** A backup schedule has no role in mirrored packet selection.
- D — **Incorrect:** Object Storage is not the VTAP packet target in this workflow.

Sources: Oracle documentation: Virtual Test Access Point.

### X16 — VTAP location scope (Choose ONE)
A security design places the VTAP source VNIC in VCN-A and the target in VCN-B, connected by peering. Which redesign follows the documented VTAP requirement?
A. Keep the source and target in different VCNs and enable an internet gateway.
B. Configure identical network security group names in both VCNs.
C. Place the supported source and target in the same VCN, using different subnets or compartments if permitted.
D. Move only the source compartment, leaving the VCN-B target.

Key: C.

- A — **Incorrect:** Internet connectivity does not lift the VTAP placement constraint.
- B — **Incorrect:** Names cannot change the same-VCN requirement.
- C — **Correct:** Same-VCN scope is required; compartment/subnet equality is not.
- D — **Incorrect:** Compartment placement is not the VCN relationship.

Sources: Oracle documentation: Virtual Test Access Point.

### X17 — Layer-7 routing requirements (Choose ONE)
A public HTTPS endpoint must distribute API and image requests to separate private backend sets using HTTP path rules. Which service is designed for this requirement?
A. OCI Load Balancer configured with the required HTTP routing rules.
B. VCN route table.
C. NAT gateway.
D. Network Load Balancer configured only for TCP flow distribution.

Key: A.

- A — **Correct:** Application-aware routing can select backends using the HTTP request path.
- B — **Incorrect:** IP-prefix routing does not select a backend by HTTP request path.
- C — **Incorrect:** It handles egress translation, not HTTP backend routing.
- D — **Incorrect:** Transport-level flow balancing does not parse HTTP request paths.

Sources: Oracle documentation: Load Balancer overview; Oracle documentation: Network Load Balancer overview; Oracle documentation: Load Balancer routing policies.

### X18 — Cross-region private connectivity (Choose TWO)
An application in one region must communicate privately with a nonoverlapping VCN in a second region. Which TWO components form the OCI remote peering architecture?
A. Object Storage replication only.
B. One local peering gateway connected directly across regions.
C. DRGs with the appropriate VCN attachments in the regions.
D. Reserved public IPs on every backend.
E. Remote peering connections and correct routing/security configuration.

Key: C,E.

- A — **Incorrect:** It copies objects rather than providing VCN-to-VCN networking.
- B — **Incorrect:** Local peering is for same-region connectivity.
- C — **Correct:** Each VCN needs a routing connection to its regional gateway.
- D — **Incorrect:** Public addresses are not needed for this private path.
- E — **Correct:** The peering relationship and routes provide the private path.

Sources: Oracle documentation: Remote VCN peering; Oracle documentation: VCN routing scenarios.

## Compute

### X19 — Choosing one autoscaling design (Choose ONE)
A pool has both predictable scheduled peaks and unpredictable load. An engineer proposes placing one metric-based policy and several schedule-based policies in the very same autoscaling configuration. Which statement is correct?
A. All scheduled policies execute only after metric thresholds are met.
B. Schedules are automatically converted to CPU metric thresholds.
C. A pool supports unlimited autoscaling configurations, so add a second simultaneously.
D. A configuration must use one metric-based policy or multiple scheduled policies; redesign the scaling approach instead of combining policy types in one configuration.

Key: D.

- A — **Incorrect:** Schedules and metric scaling are separate triggers.
- B — **Incorrect:** The service distinguishes the two configuration approaches.
- C — **Incorrect:** A pool can have only one autoscaling configuration.
- D — **Correct:** The policy models are mutually exclusive in a configuration.

Sources: Oracle documentation: Autoscaling instance pools.

### X20 — Absolute scheduled size (Choose ONE)
A pool currently contains 4 VMs. A scheduled scale event sets target pool size 10, followed by another event targeting 3. Assuming both succeed and no other actions occur, what sizes result?
A. 14 after the first and 17 after the second.
B. 10 after the first and 7 after the second.
C. 10 after the first event and 3 after the second.
D. 4 after both events because schedules only stop or start instances.

Key: C.

- A — **Incorrect:** This incorrectly treats both targets as increments.
- B — **Incorrect:** The second requests a target of 3, not removal of three from ten.
- C — **Correct:** Schedules specify resulting pool sizes, not capacity deltas.
- D — **Incorrect:** Scheduled policies can change the number of pool members.

Sources: Oracle documentation: Autoscaling instance pools.

### X21 — Scheduled stop versus scale in (Choose ONE)
A nonproduction instance pool must shut down over the weekend and restart with the same instance state instead of replacing instances. Which scheduled action design fits?
A. Always remove the instance pool and recreate it.
B. Use a policy that destroys each boot disk on Friday.
C. Schedule scale-in to zero and assume it is identical to stopping.
D. Schedule stop and start lifecycle policies rather than reducing target pool size to zero.

Key: D.

- A — **Incorrect:** This does not preserve instances as required.
- B — **Incorrect:** This defeats the retain-state requirement.
- C — **Incorrect:** Scale-in terminates instances, not just their runtime operation.
- D — **Correct:** Scheduled stopping retains the instances' state; scale-in removes instances.

Sources: Oracle documentation: Autoscaling instance pools.

### X22 — Monitoring-driven scaling diagnosis (Choose TWO)
A CPU-metric autoscaling pool has load far below its CPU expansion threshold, but users experience a storage bottleneck. Which TWO conclusions are appropriate?
A. Investigate volume and instance I/O performance before assuming that increasing the pool resolves the problem.
B. Replace stateful security rules with stateless rules solely because CPU is low.
C. Scheduled backups are automatically treated as CPU scale-out triggers.
D. CPU-based expansion may not respond to a storage bottleneck.
E. The cooldown guarantees automatic resolution of any I/O bottleneck.

Key: A,D.

- A — **Correct:** The resource constraint may be unrelated to the number of CPU-bound replicas.
- B — **Incorrect:** No evidence indicates that network rule state causes the storage bottleneck.
- C — **Incorrect:** Backup jobs are not themselves autoscaling policy triggers.
- D — **Correct:** The chosen monitored metric must represent the limiting resource.
- E — **Incorrect:** Cooldown regulates scaling timing, not resource performance.

Sources: Oracle documentation: Autoscaling instance pools; Oracle documentation: Block Volume overview.

### X23 — Termination and data persistence (Choose TWO)
A VM has local NVMe scratch space and a detachable data volume containing important files. It will be terminated. Which TWO preparations are appropriate?
A. Copy important data from local NVMe to persistent storage before termination.
B. Assume the local NVMe disk becomes an ordinary detachable block volume automatically.
C. Verify retention and detach/backup arrangements for durable block and boot volumes.
D. Assume the public IP contains the filesystem data.
E. Delete the persistent data disk to ensure it can be reattached.

Key: A,C.

- A — **Correct:** Host-local NVMe is erased when the instance is terminated.
- B — **Incorrect:** Local NVMe is not automatically converted to persistent Block Volume storage.
- C — **Correct:** Persistent volumes can survive separately, but retention and backup choices need confirmation.
- D — **Incorrect:** IP allocation is independent of storage content.
- E — **Incorrect:** Deleting a volume prevents retaining it for attachment.

Sources: Oracle documentation: Terminating an instance; Oracle documentation: Block Volume overview.

## Object Storage

### X24 — Retention versus versioning (Choose ONE)
A bucket has versioning enabled. A regulator requires retention protection preventing deletion/overwrite of protected objects. Which change is consistent with OCI's feature restrictions?
A. Leave versioning enabled and apply the active retention rule without checking compatibility.
B. Suspend versioning as required, then configure retention according to the compliance requirement; do not resume versioning while active retention rules exist.
C. Use an expiring PAR instead of a retention rule.
D. Make the bucket public so users cannot overwrite protected objects.

Key: B.

- A — **Incorrect:** Enabled versioning prevents adding retention rules.
- B — **Correct:** The documented retention/versioning interaction restricts simultaneous enabled use.
- C — **Incorrect:** Access expiry does not enforce administrator-resistant object protection.
- D — **Incorrect:** Public access is unrelated to immutable retention.

Sources: Oracle documentation: Using retention rules.

### X25 — Incomplete multipart transfer (Choose TWO)
A retention-protected bucket contains completed objects and a failed multipart upload whose parts were never committed. Which TWO statements are correct?
A. A retention rule prohibits all storage-tier transitions.
B. Completed objects in scope remain subject to the active retention rule.
C. Retention automatically creates a second-region copy of completed files.
D. All failed upload parts must be kept until every object retention period expires.
E. Uncommitted multipart upload parts are not protected by the retention rule and can be aborted.

Key: B,E.

- A — **Incorrect:** Lifecycle can change tier without deleting protected objects.
- B — **Correct:** The retention rule restricts protected object deletion or overwrites.
- C — **Incorrect:** Replication is a separate feature.
- D — **Incorrect:** The exception means otherwise.
- E — **Correct:** Incomplete multipart uploads are a documented exception.

Sources: Oracle documentation: Using retention rules; Oracle documentation: Using multipart uploads.

### X26 — Partner write-only delivery (Choose ONE)
A vendor needs to upload files only under a particular Object Storage prefix during a migration window, without an OCI user account. Which design is most narrowly scoped?
A. Provide a prefix-scoped write PAR with expiry; keep the bucket private.
B. Create a bucket-wide read/write PAR without expiry planning.
C. Give the vendor an administrator API key.
D. Enable public bucket read access.

Key: A.

- A — **Correct:** The request grants scoped access for the intended action and time.
- B — **Incorrect:** The scope and permissions are broader than required.
- C — **Incorrect:** Broad credential sharing exceeds least privilege.
- D — **Incorrect:** Public read does not provide the requested write-only upload authorization.

Sources: Oracle documentation: Using pre-authenticated requests; Oracle documentation: Managing Object Storage buckets.

### X27 — PAR revocation (Choose ONE)
A temporary pre-authenticated request for a sensitive report has leaked, and access must be revoked before the scheduled expiry without making the bucket public. What should the owner do?
A. Rename the policy group while leaving the PAR active.
B. Enable anonymous bucket access.
C. Change only the creator's account password.
D. Delete the affected PAR and issue a new appropriately scoped request if valid users still need access.

Key: D.

- A — **Incorrect:** Changing a group name alone does not necessarily revoke the request.
- B — **Incorrect:** This widens access rather than revoking it.
- C — **Incorrect:** The PAR is not bound to the creator's current sign-in credentials.
- D — **Correct:** Removing that request revokes the access it granted.

Sources: Oracle documentation: Using pre-authenticated requests.

### X28 — Retention and lifecycle plan (Choose TWO)
Financial archive objects must be preserved for a fixed period, but migration to a colder tier is allowed before that period ends. Which TWO statements apply?
A. Versioning alone is equivalent to an enforceable retention rule.
B. A lifecycle rule may transition protected objects to another eligible tier without deleting them.
C. All cold tiers guarantee immediate retrieval without restore.
D. A lifecycle expiration rule overrides an active retention period.
E. Use a suitable time-bound retention rule to protect objects while their period applies.

Key: B,E.

- A — **Incorrect:** Versions and retention protections have different semantics.
- B — **Correct:** Tier changes are not the same as deletion under the retention interaction rules.
- C — **Incorrect:** Archive has a restore requirement before ordinary retrieval.
- D — **Incorrect:** Active retention prevents lifecycle deletion of protected objects.
- E — **Correct:** The protection prevents prohibited modification or deletion.

Sources: Oracle documentation: Using retention rules; Oracle documentation: Understanding Object Storage tiers.

### X29 — Two retrieval profiles (Choose ONE)
A team stores audit files rarely read but requiring immediate retrieval, and legally retained records that can tolerate restoration before access. Which pairing best fits those requirements when cost is important?
A. Use Block Volume performance tiers for both types of objects.
B. Archive for immediate rare reads and Standard for restore-tolerant storage.
C. Infrequent Access for the immediate rare reads, Archive for the restore-tolerant cold records.
D. The tier is irrelevant to access latency.

Key: C.

- A — **Incorrect:** VPUs apply to Block Volume rather than Object Storage tiers.
- B — **Incorrect:** Archive retrieval must be restored; Standard trades lower latency for a different cost profile.
- C — **Correct:** The access requirements distinguish the respective tiers.
- D — **Incorrect:** Archive retrieval behavior differs from online tiers.

Sources: Oracle documentation: Understanding Object Storage tiers.

## File Storage

### X30 — IAM permission does not grant NFS access (Choose TWO)
An OCI administrator can create a file system and mount target, but a VM receives permission denied during NFS use. Which TWO separate control layers should the engineer inspect once network reachability is confirmed?
A. Enable a public Object Storage bucket.
B. NFS export options for the client's source address and allowed access.
C. Increase the OCI volume's VPU/GB level.
D. NFS file authorization and identity mapping appropriate to the configured authentication mode.
E. Assign manage all-resources to the VM's human operator and assume NFS succeeds.

Key: B,D.

- A — **Incorrect:** Object access is unrelated to the file system's NFS permissions.
- B — **Correct:** Export-level controls independently constrain client access.
- C — **Incorrect:** Block Volume performance settings do not change file access.
- D — **Correct:** Being able to administer the OCI resource does not guarantee access to its files.
- E — **Incorrect:** Control-plane grants do not automatically override data-plane NFS authorization.

Sources: Oracle documentation: File Storage security layers; Oracle documentation: NFS export options.

### X31 — Traditional UNIX vs Kerberos (Choose ONE)
A security review uses NFSv3 UNIX authentication without Kerberos and wants an explicit inventory of the applicable controls: OCI resource administration, network access, export restrictions, and file permission checks. Which design describes those layers correctly?
A. Only the mount target's private IP address.
B. OCI IAM, network security, NFS export options, and NFSv3 UNIX permissions.
C. IAM policy only, because IAM overrides file permissions.
D. Cloud Guard, NAT, Object Storage retention and VPU settings.

Key: B.

- A — **Incorrect:** Endpoint placement does not implement all the requested access controls.
- B — **Correct:** These govern the four listed requirements; modern documentation separately describes optional Kerberos security.
- C — **Incorrect:** Control-plane permission does not replace NFS authorization.
- D — **Incorrect:** These are not the four controls specified for NFS access.

Sources: Oracle documentation: File Storage security layers.

### X32 — Read-only client restriction (Choose ONE)
Two clients use one file system; one must have export-level read-only access while the other requires read/write. They use distinguishable nonoverlapping client addresses. Which control is most precise?
A. Disable read/write permissions on the entire file system universally.
B. Grant manage file-family in tenancy to both clients' operators.
C. Change the subnet route to a NAT gateway.
D. Configure export options using the appropriate source address/CIDR and access permissions.

Key: D.

- A — **Incorrect:** That would interfere with the client requiring writes.
- B — **Incorrect:** IAM grants management permissions, not the desired per-client NFS restriction.
- C — **Incorrect:** Egress routing does not enforce read-only file access.
- D — **Correct:** Export options can enforce access separately for matching clients.

Sources: Oracle documentation: NFS export options; Oracle documentation: File Storage security layers.

## Volume

### X33 — Backup across failure domains (Choose ONE)
An engineering environment needs an isolated test disk in another AD using the same historical source data; production source disk must not be changed. Which OCI workflow is appropriate?
A. Restore a completed backup into the selected AD.
B. Attach the source directly to the remote AD using a different route table.
C. Use a direct clone across ADs.
D. Change the source volume to read-only and assume a copy appears in the other AD.

Key: A.

- A — **Correct:** Restoring the backup creates a recoverable volume at the target AD; a direct clone is AD-scoped.
- B — **Incorrect:** Volume attachment placement cannot be changed by routing.
- C — **Incorrect:** Direct clones are restricted to the source AD.
- D — **Incorrect:** Access mode changes do not create a copy.

Sources: Oracle documentation: Block volume backups; Oracle documentation: Cloning a volume.

### X34 — Synchronized database recovery (Choose TWO)
A system stores operating system data on a boot volume, control data on one block volume, and transaction logs on another. Restoring datasets from different backup times can break recovery. Which TWO actions address this?
A. Independently schedule each disk backup at approximately the same time and assume atomicity.
B. Include the needed boot and data volumes in a volume group within applicable limits.
C. Make all disks publicly addressable.
D. Use coordinated group backups and an application-aware quiescing plan where transaction consistency requires it.
E. Set the disks to the same performance tier instead of grouping.

Key: B,D.

- A — **Incorrect:** Approximate scheduling does not guarantee a common point.
- B — **Correct:** Groups can encompass both disk types for coordinated storage operations.
- C — **Incorrect:** Public access does not improve coordinated recovery.
- D — **Correct:** Group snapshots coordinate storage points but crash consistency alone does not ensure every application guarantee.
- E — **Incorrect:** Equal performance settings provide no consistency guarantee.

Sources: Oracle documentation: Volume groups; Oracle documentation: Scheduled volume group backups.

### X35 — Scheduled policy migration (Choose ONE)
An administrator wants a custom retention frequency for all group members and additional recovery copies in a secondary region. Which solution addresses these requirements?
A. Apply distinct backup policies to every member and assume group synchronization.
B. Define a user-defined policy with the required schedules and permitted cross-region copy configuration, and assign it at group level.
C. Increase the capacity of each volume.
D. Modify the predefined Bronze schedule directly.

Key: B.

- A — **Incorrect:** Separate backup policy times do not guarantee coordination.
- B — **Correct:** Group-specific scheduling and automatic backup copying require the relevant configurable policy.
- C — **Incorrect:** Capacity expansion does not define data protection schedules.
- D — **Incorrect:** Oracle-defined schedules are not directly configurable in this manner.

Sources: Oracle documentation: Scheduled volume group backups; Oracle documentation: Scheduling volume backups.

### X36 — Replica consistency and DR (Choose ONE)
A volume group is replicated toward a secondary region. During a DR test, a junior engineer proposes activating each member separately at arbitrary times. What should the architect require instead?
A. Independently activate all member replicas in any order and assume consistency.
B. Mount the primary disk from the other region directly.
C. Activate the group replica as a coordinated operation and validate application recovery separately.
D. Change every replica to Lower Cost to force consistency.

Key: C.

- A — **Incorrect:** Arbitrary member activation may produce mismatched synchronization points.
- B — **Incorrect:** Normal volume attachment does not span regions.
- C — **Correct:** Group activation preserves the group's coordinated synchronization point.
- D — **Incorrect:** Performance selection does not coordinate replica recovery.

Sources: Oracle documentation: Activating a volume group replica; Oracle documentation: Volume groups.

### X37 — Encryption separation (Choose TWO)
A supported VM has object storage access and an attached volume. Compliance requires confidentiality of the disk data while stored and while crossing the instance-volume connection. Which TWO facts matter?
A. Enabling at-rest encryption automatically proves every attachment supports in-transit encryption.
B. A bucket retention policy enables encryption on block attachments.
C. A private subnet by itself guarantees the specific encryption requirement.
D. Check supported in-transit encryption settings for the relevant shape, image and attachment type.
E. Block and boot volume data is encrypted at rest by the service.

Key: D,E.

- A — **Incorrect:** Attachment and platform support must be verified separately.
- B — **Incorrect:** Object retention and volume transport encryption are separate mechanisms.
- C — **Incorrect:** Network isolation is not equivalent to encryption.
- D — **Correct:** Encryption in transit is a separate property with support constraints.
- E — **Correct:** At-rest encryption addresses persisted disk data.

Sources: Oracle documentation: In-transit encryption; Oracle documentation: Block Volume overview.

### X38 — Capacity versus performance change (Choose TWO)
On a data disk, the user sees insufficient space from the guest filesystem and low I/O throughput. The architect proposes modifying only VPUs/GB. Which TWO actions better distinguish the problems?
A. Assess and increase provisioned capacity plus applicable guest filesystem layers where sufficient space is needed.
B. Use a pre-authenticated Object Storage request to grow a disk.
C. Review volume/compute/attachment performance limits and select suitable performance or autotuning settings.
D. Change the volume group's backup frequency to increase live disk throughput.
E. Assume higher VPUs automatically double filesystem capacity.

Key: A,C.

- A — **Correct:** The guest's usable space is a size issue.
- B — **Incorrect:** A PAR authorizes object operations, not block resizing.
- C — **Correct:** I/O throttling is a performance issue separate from capacity.
- D — **Incorrect:** Backup scheduling is not direct performance provisioning.
- E — **Incorrect:** Performance settings do not extend partitions or filesystems.

Sources: Oracle documentation: Online resizing of block and boot volumes; Oracle documentation: Performance-based autotuning.

## Integrated

### X39 — Private object access and workload identity (Choose TWO)
An internal app on a private subnet can reach supported OCI services through a service gateway but cannot list objects in its private bucket. Which TWO pieces must be independently correct?
A. Increase the performance setting of the instance's boot volume.
B. Workload IAM authorization for the bucket/object operations.
C. Give the VCN a public IP on each instance.
D. A route and security configuration allowing the intended service endpoint traffic.
E. Publicly expose the bucket to fix the IAM issue.

Key: B,D.

- A — **Incorrect:** Disk performance will not authorize object reads.
- B — **Correct:** The network path does not provide data authorization.
- C — **Incorrect:** Public addressing is not required for the service-gateway path.
- D — **Correct:** The private network path establishes reachability.
- E — **Incorrect:** This defeats the private data requirement.

Sources: Oracle documentation: Service gateway; Oracle documentation: Calling services from instances; Oracle documentation: How IAM policies work.

### X40 — Diagnosing three unrelated failures (Choose THREE)
After migrating a VM, an app cannot call its private artifact bucket, a downstream service receives no response to stateless-filtered traffic, and the data volume is nearly full. Which THREE checks correspond directly to the distinct reported symptoms?
A. Check the OCI disk and guest filesystem size, then grow supported layers as necessary.
B. Check the compute workload's dynamic-group membership and permission to access the bucket.
C. Check matching stateless return-path security rules for the downstream traffic.
D. Set a volume backup retention rule as the only change.
E. Change only the IAM group name to match the subnet name.
F. Replace all three services with a public load balancer.

Key: A,B,C.

- A — **Correct:** Storage exhaustion is evaluated separately from IAM and packets.
- B — **Correct:** This addresses identity authorization separately from networking.
- C — **Correct:** Stateless traffic must permit both flow directions.
- D — **Incorrect:** Historical data protection does not fix the three reported runtime failures.
- E — **Incorrect:** Resource names do not perform the required service, routing or storage changes.
- F — **Incorrect:** A load balancer does not directly solve these authorization, reply-filtering and capacity issues.

Sources: Oracle documentation: Calling services from instances; Oracle documentation: Security rules; Oracle documentation: Online resizing of block and boot volumes.

