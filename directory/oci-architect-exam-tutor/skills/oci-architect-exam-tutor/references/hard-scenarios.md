# Hard Scenario Bank — 60 original OCI architecture cases

Independent, documentation-based practice for 1Z0-1072-26. H01–H50 cover focused and cross-feature reasoning; H51–H60 are integrated expert cases. These are not actual exam questions or a validated predictor of live-exam performance. Use the heading/domain and answer sections privately; show only the stem and reshuffled choices to the learner. Freeze the displayed answer mapping; explain every option individually after grading. For readiness, generate unseen, materially different scenarios of comparable or greater complexity. Do not treat repeated questions as unseen.

### H01 — Inherited permission conflict

**Domain:** IAM | **Select 1**

Root contains Engineering, with Dev and Prod beneath it. A group can manage volume-family in Engineering and read volume-family in Prod. It must manage Dev but only read Prod. No other grants exist. Which change meets the requirement?

A. Keep Engineering manage; replace the existing Prod read grant with Prod inspect.
B. Move Engineering manage to root; keep both existing target scopes unchanged.
C. Keep Engineering manage; move the Prod read statement into the Prod compartment.
D. Replace Engineering manage with Dev manage; retain the existing Prod read statement.

**Answer:** D

- **A — Incorrect:** Inspect remains additive and does not revoke inherited management.
- **B — Incorrect:** The target scope still includes Prod, regardless of attachment.
- **C — Incorrect:** Policy attachment does not make a narrower permission override the inherited grant.
- **D — Correct:** The inherited parent grant must be narrowed; the explicit Prod read is preserved.

**Sources:** [Oracle: iam](https://docs.oracle.com/en-us/iaas/Content/Identity/policieshow/Policy_Inheritance.htm) · [Oracle: policy](https://docs.oracle.com/en-us/iaas/Content/Identity/Concepts/policies.htm)

---

### H02 — Workload authorization scope

**Domain:** IAM | **Select 1**

A VM in Dev obtains an instance-principal identity. Its dynamic group matches correctly and has an object-read policy in Dev. The intended private bucket is in a sibling Data compartment. The endpoint is reachable but OCI denies the list request. What is the least-privilege correction?

A. Change the dynamic group to match resources located in Data.
B. Keep the grant in Dev but broaden object-read to object-manage.
C. Move the existing policy to root while retaining Dev scope.
D. Grant the dynamic group the required list/read permissions in Data.

**Answer:** D

- **A — Incorrect:** This would exclude the Dev caller, not grant it access.
- **B — Incorrect:** A broader verb in the wrong scope cannot authorize Data.
- **C — Incorrect:** Attachment location does not expand the statement target.
- **D — Correct:** Target-resource authorization must cover Data.

**Sources:** [Oracle: principal](https://docs.oracle.com/en-us/iaas/Content/Identity/callresources/callingservicesfrominstances.htm) · [Oracle: policy](https://docs.oracle.com/en-us/iaas/Content/Identity/Concepts/policies.htm)

---

### H03 — Credential rotation limit

**Domain:** IAM | **Select 2**

Two legacy services use the same OCI user's two active auth tokens. Neither client can sign OCI API requests; both must stay available during rotation. Which TWO facts matter?

A. Create a separate permitted identity if both existing tokens must remain active.
B. Each user may have up to two active auth tokens.
C. A user sets the auth token to an arbitrary chosen string.
D. Auth tokens expire automatically after a fixed fourteen-day period.
E. API signing keys are interchangeable with auth tokens for non-signing clients.

**Answer:** A, B

- **A — Correct:** A distinct authorized user can hold its own compatible auth tokens.
- **B — Correct:** There is no third concurrent token slot on the same identity.
- **C — Incorrect:** Oracle generates the token value.
- **D — Incorrect:** They do not have a built-in expiry.
- **E — Incorrect:** Signed requests use a different authentication mechanism.

**Sources:** [Oracle: auth](https://docs.oracle.com/en-us/iaas/Content/Identity/access/working-with-auth-tokens.htm)

---

### H04 — Domain availability

**Domain:** IAM | **Select 1**

An additional identity domain exists in region A. The tenancy subscribes to region B, where authorized compute resources already exist. Users from the custom domain cannot use it in B because it was not replicated there. Which change addresses the problem?

A. Replicate the existing additional identity domain to region B.
B. Retain the domain in region A but move resource policies to root.
C. Create another independent region-B domain with the same name.
D. Replicate only the default domain to region B.

**Answer:** A

- **A — Correct:** Nondefault domains must be available where required.
- **B — Incorrect:** Policy placement cannot supply missing domain replication.
- **C — Incorrect:** A separately created domain does not replicate the original identities.
- **D — Incorrect:** That does not make the specified custom identity domain available.

**Sources:** [Oracle: domain](https://docs.oracle.com/en-us/iaas/Content/Identity/domains/to-manage-regions-for-domains.htm)

---

### H05 — Resource-specific separation

**Domain:** IAM | **Select 1**

A support team must create volume backups and manage schedule assignments within a compartment without creating or terminating Compute instances. Which grant strategy fits?

A. Grant read volume-family and read backup-policy-assignments within the target compartment.
B. Grant manage all-resources but attach the policy within the target compartment.
C. Grant the relevant backup, volume and assignment resources within the target compartment.
D. Grant manage instance-family and inspect volume-family within the target compartment.

**Answer:** C

- **A — Incorrect:** Read grants cannot create backups or change assignments.
- **B — Incorrect:** The compartment restriction still allows unrelated Compute management.
- **C — Correct:** Service-specific rights support the backup job without broad instance management.
- **D — Incorrect:** This permits instance management and lacks relevant backup management.

**Sources:** [Oracle: tmpl](https://docs.oracle.com/en-us/iaas/Content/Identity/policiescommon/commonpolicies.htm) · [Oracle: policy](https://docs.oracle.com/en-us/iaas/Content/Identity/Concepts/policies.htm)

---

### H06 — Longest-prefix route

**Domain:** Networking | **Select 1**

A subnet has 0.0.0.0/0→NAT, 172.16.0.0/12→DRG, and 172.20.0.0/16→a supported peering next hop. Packet destination is 172.20.16.8. Assume all routes are valid and no intra-VCN local route applies. Which decision follows longest-prefix routing?

A. Select 172.16.0.0/12 because the DRG has routing precedence.
B. Use both private routes as equal-prefix multipath next hops.
C. Select 172.20.0.0/16 and use its configured next hop.
D. Select 0.0.0.0/0 because the destination is outside the subnet.

**Answer:** C

- **A — Incorrect:** Gateway type does not outrank a more specific prefix.
- **B — Incorrect:** The /12 and /16 have unequal specificity.
- **C — Correct:** The /16 is the most specific match.
- **D — Incorrect:** The default is used only if no more specific appropriate route exists.

**Sources:** [Oracle: route](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/managingroutetables.htm)

---

### H07 — Return route

**Domain:** Networking | **Select 1**

VCN-A (10.40.0.0/16) routes to VCN-B (172.20.0.0/16) through a DRG. Forward DRG routing and both security policies are confirmed. VCN-B's database subnet lacks a route back to A. Which fix is necessary?

A. In A's application subnet, add the existing 172.20.0.0/16 route again.
B. In B's database subnet, add a default route toward NAT.
C. In B's database subnet, route 172.20.0.0/16 toward the DRG.
D. In B's database subnet, route 10.40.0.0/16 toward the DRG.

**Answer:** D

- **A — Incorrect:** The verified forward route is not the missing return route.
- **B — Incorrect:** NAT is intended for outbound internet rather than this private return path.
- **C — Incorrect:** This points at B's own network rather than the reply destination.
- **D — Correct:** The destination of replies is the source VCN-A network.

**Sources:** [Oracle: drg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/drg-create-attachment.htm) · [Oracle: local](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/scenario_d.htm) · [Oracle: route](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/managingroutetables.htm)

---

### H08 — DRG segmentation

**Domain:** Networking | **Select 2**

Three VCNs attach to a common DRG. App-A and App-B must each reach Shared Services, but never each other. The networks do not overlap. Which TWO configuration decisions implement route and packet isolation?

A. Use the unmodified DRG routing policies to guarantee isolation between attachments.
B. Use DRG route-table assignments and imports that exclude unwanted app-to-app routes.
C. Configure identical app VCN CIDRs to prevent unapproved traffic routing.
D. Use a single security list permitting all TCP between both app CIDRs.
E. Use packet security rules that permit only the intended service traffic.

**Answer:** B, E

- **A — Incorrect:** Default policies may route between connected VCNs.
- **B — Correct:** Default attachment routing may allow inter-VCN reachability.
- **C — Incorrect:** Overlapping addressing is not a valid isolation mechanism.
- **D — Incorrect:** This defeats the intended packet restriction.
- **E — Correct:** Route presence is not equivalent to firewall authorization.

**Sources:** [Oracle: drg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/drg-create-attachment.htm) · [Oracle: local](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/scenario_d.htm) · [Oracle: sec](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/securityrules.htm)

---

### H09 — Separate service and internet paths

**Domain:** Networking | **Select 1**

A VM in an IPv4 private subnet must fetch arbitrary internet packages and reach supported OCI services without sending their traffic across the public internet. Which route configuration satisfies both paths?

A. Default route to the service gateway; Oracle service CIDR label to NAT.
B. Default route to NAT; Oracle service CIDR label to an internet gateway.
C. Default route to an internet gateway; Oracle service CIDR label to NAT.
D. Default route to NAT; Oracle service CIDR label to the service gateway.

**Answer:** D

- **A — Incorrect:** The gateway targets are reversed.
- **B — Incorrect:** This does not provide the requested service-gateway private path.
- **C — Incorrect:** The instance lacks a public address and the service path is not private.
- **D — Correct:** The private service route is separate from general internet egress.

**Sources:** [Oracle: nat](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/NATgateway.htm) · [Oracle: sg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/servicegateway.htm) · [Oracle: route](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/managingroutetables.htm)

---

### H10 — Stateless reply ports

**Domain:** Networking | **Select 1**

A client uses TCP source port 51000 to reach port 443 on an OCI instance. The ingress rule is stateless; no overlapping stateful or egress rule exists. Routing works. Which egress rule matches the response?

A. TCP source 443, destination 443, destination CIDR matching the client.
B. TCP source 51000, destination 443, destination CIDR matching the client.
C. TCP source 443, destination 51000, destination CIDR matching the client.
D. TCP source 51000, destination 51000, destination CIDR matching the server.

**Answer:** C

- **A — Incorrect:** The client response port is ephemeral 51000.
- **B — Incorrect:** These are the request's port positions.
- **C — Correct:** Reply ports reverse the request's source and destination.
- **D — Incorrect:** Both port mapping and reply destination are wrong.

**Sources:** [Oracle: sec](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/securityrules.htm)

---

### H11 — Rules are additive

**Domain:** Networking | **Select 1**

A subnet security list allows stateful TCP/443 from a trusted client CIDR. A VNIC's NSG has no matching ingress allow. The route and application listener work, with no other packet constraints. Which interpretation applies?

A. The subnet security-list allow remains effective for the VNIC.
B. The security list is ignored for any VNIC attached to an NSG.
C. Both lists must contain equivalent allow rules for the flow.
D. The NSG's missing rule takes precedence over the security list.

**Answer:** A

- **A — Correct:** The NSG's missing rule does not override a matching allow.
- **B — Incorrect:** The two features can apply to the same VNIC.
- **C — Incorrect:** Their allow rules are additive rather than an intersection.
- **D — Incorrect:** An absent allow is not an explicit deny.

**Sources:** [Oracle: sec](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/securityrules.htm) · [Oracle: nsg](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/networksecuritygroups.htm)

---

### H12 — DNS resolution direction

**Domain:** Networking | **Select 1**

VCN-A must resolve private names hosted in peered VCN-B. Both networks have working private paths and required DNS rules. Which arrangement forwards requests from A to B?

A. Forwarding endpoints in both A and B; no listening endpoint in B.
B. A forwarding endpoint and rule in A; a listening endpoint in B.
C. A listening endpoint in A; a forwarding endpoint and rule in B.
D. Listening endpoints in both A and B; no forwarding endpoint in A.

**Answer:** B

- **A — Incorrect:** The receiving configuration needs a listening endpoint.
- **B — Correct:** A sends selected queries to B's receiving endpoint.
- **C — Incorrect:** This configures the opposite direction.
- **D — Incorrect:** The forwarding resolver rule needs a forwarding endpoint.

**Sources:** [Oracle: dns](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/dns-topic-resolver_endpoints.htm)

---

### H13 — Steering granularity

**Domain:** Networking | **Select 1**

Public DNS must choose EU or US backends based specifically on end-user geographic region, regardless of the provider's AS number; no weight-based distribution is required. Which policy matches?

A. ASN steering using the requester's network operator information.
B. IP prefix steering using a list of requester network ranges.
C. Geolocation steering using the configured country or region conditions.
D. Load distribution steering using the weighted backend answer records.

**Answer:** C

- **A — Incorrect:** An autonomous system is not equivalent to a geographic region.
- **B — Incorrect:** That requires source CIDR conditions rather than geographic targeting.
- **C — Correct:** It bases the choice on requester location.
- **D — Incorrect:** Weights do not select according to the requested region.

**Sources:** [Oracle: steer](https://docs.oracle.com/en-us/iaas/Content/TrafficManagement/Concepts/overview.htm)

---

### H14 — Address failover

**Domain:** Networking | **Select 1**

Active and standby VMs have VNICs within the same public subnet. A secondary private IP on Active has a reserved public IP. Both addresses must continue to identify the service after failover. Which operation meets the requirement?

A. Move Active's primary private IP to Standby and retain the reserved address.
B. Move the existing secondary address to Standby in a different subnet.
C. Move the existing secondary private address to Standby's VNIC.
D. Replace the reserved public address with an ephemeral address on Standby.

**Answer:** C

- **A — Incorrect:** The designed movable IP is secondary, not the primary IP.
- **B — Incorrect:** Moving that secondary private IP requires the same subnet.
- **C — Correct:** Its associated reserved public IP moves with it within the subnet.
- **D — Incorrect:** This changes the public identity rather than preserving it.

**Sources:** [Oracle: ip](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/managingpublicIPs.htm) · [Oracle: secondary](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/private-ip-create.htm)

---

### H15 — Model a future connection

**Domain:** Networking | **Select 1**

A design review must check if routing and security permit a hypothetical TCP path before traffic is generated. It must not require real packet capture. Which approach matches?

A. Use a running VTAP with a filter for the proposed connection.
B. Use Network Path Analyzer with the proposed source, destination and protocol.
C. Use Network Visualizer to inspect regional or VCN topology relationships.
D. Use VCN Flow Logs with source and destination filters for the proposed flow.

**Answer:** B

- **A — Incorrect:** It mirrors matching traffic rather than simulating nonexistent traffic.
- **B — Correct:** It evaluates configured reachability without sending real traffic.
- **C — Incorrect:** The map is not the specified modeled connectivity decision.
- **D — Incorrect:** Flow logs depend on observed activity.

**Sources:** [Oracle: npa](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/path_analyzer.htm) · [Oracle: visual](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/view-network-topology-map.htm) · [Oracle: flows](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/vcn-flow-logs.htm) · [Oracle: vtap](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/vtap.htm)

---

### H16 — Telemetry escalation

**Domain:** Networking | **Select 2**

A team must first inspect observed traffic metadata for accepted/rejected VNIC flows and then mirror selected packets for packet-level analysis. Which TWO tools cover the requested steps?

A. VCN Flow Logs for observed flow metadata and decisions.
B. Network Path Analyzer for complete historical TCP payload capture.
C. Load Balancer HTTP routing policies for capturing every VNIC packet.
D. VTAP with a suitable capture filter and supported target.
E. Network Visualizer for raw packet-level data from a past connection.

**Answer:** A, D

- **A — Correct:** Flow logs supply traffic records for configured points.
- **B — Incorrect:** NPA evaluates configuration without sending or capturing packets.
- **C — Incorrect:** Request routing selects backend services rather than mirroring packets.
- **D — Correct:** VTAP mirrors matching actual packets to a target.
- **E — Incorrect:** Network Visualizer maps deployed topology.

**Sources:** [Oracle: flows](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/vcn-flow-logs.htm) · [Oracle: vtap](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/vtap.htm) · [Oracle: npa](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/path_analyzer.htm) · [Oracle: visual](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/view-network-topology-map.htm)

---

### H17 — Tenancy boundary

**Domain:** Networking | **Select 2**

Two nonoverlapping VCNs in different tenancies share an OCI region. Their administrators want to connect them through an upgraded DRG privately. Which TWO statements are correct?

A. VCN peering is limited to VCNs under a single tenancy.
B. Each VCN needs two simultaneous DRG attachments for cross-tenancy peering.
C. Cross-tenancy IAM authorization and the intended routing must be configured.
D. The two networks must use overlapping CIDRs for local routing.
E. One upgraded DRG can attach multiple VCNs in that region.

**Answer:** C, E

- **A — Incorrect:** Cross-tenancy connectivity is supported with authorization.
- **B — Incorrect:** A VCN can attach to only one DRG at a time.
- **C — Correct:** Resource ownership and packet forwarding are independent requirements.
- **D — Incorrect:** Nonoverlap is needed to avoid ambiguous destinations.
- **E — Correct:** A shared DRG is a supported local peering arrangement.

**Sources:** [Oracle: drg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/drg-create-attachment.htm) · [Oracle: local](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/scenario_d.htm)

---

### H18 — Hybrid routing preference

**Domain:** Networking | **Select 2**

An office requires encrypted VPN connectivity, automatically learned routes and use of redundant tunnels where its CPE supports them. Which TWO configuration choices meet those requirements?

A. Configure static routing and expect its prefixes to be learned via BGP automatically.
B. Use BGP routing rather than exclusively static network routes.
C. Configure the two redundant IPsec tunnels on the supported CPE.
D. Configure only one tunnel because the service supplies no redundancy.
E. Replace IPsec with an ordinary private circuit and assume IPsec encryption.

**Answer:** B, C

- **A — Incorrect:** Static and dynamic route approaches are distinct.
- **B — Correct:** BGP exchanges learned routes dynamically.
- **C — Correct:** Both tunnels support a resilient VPN design.
- **D — Incorrect:** OCI Site-to-Site VPN has redundant tunnels.
- **E — Incorrect:** Private connectivity alone is not proof of IPsec encryption.

**Sources:** [Oracle: vpn](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/overviewIPsec.htm)

---

### H19 — Layer-7 request selection

**Domain:** Networking | **Select 1**

One HTTPS hostname must serve `/catalog` and `/payments` through distinct private backend sets. Both paths can be requested by the same client on one connection. Which design selects the backend by request path?

A. Use Network Load Balancer connection hashing across the two backend sets.
B. Use DNS weighted records to choose a distinct answer for each URL path.
C. Use OCI Load Balancer HTTP routing policies matching the request paths.
D. Use source-IP-based balancing to choose the service for each HTTP path.

**Answer:** C

- **A — Incorrect:** Layer-4/3 forwarding does not parse URL paths.
- **B — Incorrect:** DNS resolves hostnames, not HTTP paths.
- **C — Correct:** Layer-7 rules inspect the HTTP request.
- **D — Incorrect:** The same requester address cannot distinguish these paths.

**Sources:** [Oracle: lb](https://docs.oracle.com/en-us/iaas/Content/Balance/Tasks/path-route-set_management.htm) · [Oracle: nlb](https://docs.oracle.com/en-us/iaas/Content/NetworkLoadBalancer/overview.htm)

---

### H20 — Autoscaling configuration constraint

**Domain:** Compute | **Select 1**

The operations team wants a weekday schedule policy plus a CPU-driven metric-based policy in a single instance pool configuration. Which documented limitation must be addressed before implementing that plan?

A. Include both policy types because each configuration accepts multiple types.
B. Add a second autoscaling configuration to the same instance pool.
C. Choose metric-based or schedule-based policies in the one pool configuration.
D. Add multiple metric-based policies with different CPU thresholds in one configuration.

**Answer:** C

- **A — Incorrect:** Scheduled and metric-based policy types are mutually exclusive here.
- **B — Incorrect:** One pool can have only one autoscaling configuration.
- **C — Correct:** OCI does not mix the two types in a single configuration.
- **D — Incorrect:** Metric-based mode supports one policy within its configuration.

**Sources:** [Oracle: scale](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/autoscalinginstancepools.htm)

---

### H21 — Scheduled conflict

**Domain:** Compute | **Select 1**

Two schedule-based size policies trigger at the same instant and specify target pool sizes 6 and 14. No lifecycle actions occur. Assuming successful policy execution, what is the resulting target?

A. Target 6 because the service automatically selects lower operating cost.
B. Target 14 because the higher simultaneous size target takes precedence.
C. Target 20 because concurrent target sizes are applied cumulatively.
D. Target 10 because simultaneous requests use their arithmetic mean.

**Answer:** B

- **A — Incorrect:** The conflict rule does not prefer lower cost.
- **B — Correct:** Oracle's documented conflict resolution selects the higher count.
- **C — Incorrect:** Policies specify absolute targets rather than summed changes.
- **D — Incorrect:** The service does not average size targets.

**Sources:** [Oracle: scale](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/autoscalinginstancepools.htm)

---

### H22 — Metric trigger timing

**Domain:** Compute | **Select 1**

A CPU metric policy evaluates one-minute pool-average values. Two consecutive periods meet scale-out threshold, a third falls below it. No other qualifying period or event exists. What is the correct expectation?

A. No scale-out from this sequence; three consecutive values must qualify.
B. Scale out immediately if a single VM had exceeded the threshold once.
C. Scale out after two consecutive qualifying pool-average observations.
D. Scale out after the third observation despite its below-threshold value.

**Answer:** A

- **A — Correct:** The below-threshold third value interrupts qualification.
- **B — Incorrect:** The policy evaluates successive pool averages rather than that individual event.
- **C — Incorrect:** The documented evaluation needs three consecutive values.
- **D — Incorrect:** The third does not qualify.

**Sources:** [Oracle: scale](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/autoscalinginstancepools.htm)

---

### H23 — Lifecycle versus size

**Domain:** Compute | **Select 1**

A nonproduction pool must cease compute execution every weekend while retaining the same VMs and their system state. It should start those instances Monday. Which policy plan meets that constraint?

A. Schedule pool size one and restore the prior target Monday.
B. Schedule reboot Friday and a second reboot Monday.
C. Schedule pool size zero and restore the prior target Monday.
D. Schedule stop and separate start lifecycle actions on the pool.

**Answer:** D

- **A — Incorrect:** Most instances will still be removed.
- **B — Incorrect:** Reboot does not maintain the stopped weekend state.
- **C — Incorrect:** Scale-in terminates instances rather than merely stopping them.
- **D — Correct:** Stop/start retain the pool's instances.

**Sources:** [Oracle: scale](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/autoscalinginstancepools.htm)

---

### H24 — Persistent data after termination

**Domain:** Compute | **Select 2**

A VM must be replaced, preserving its installed OS and detachable data. Some required application exports currently reside on local NVMe. Which TWO steps preserve the data across termination?

A. Copy required local NVMe data to persistent storage before termination.
B. Retain the instance's VNIC and expect its local NVMe data to persist.
C. Preserve the boot volume and protect the independent data disk.
D. Terminate first and later copy the original local NVMe data.
E. Select deletion of the boot volume and plan to relaunch from it.

**Answer:** A, C

- **A — Correct:** Local NVMe content is erased on termination.
- **B — Incorrect:** Networking identity does not preserve local storage.
- **C — Correct:** These persistent volume resources can survive the VM if retained.
- **D — Incorrect:** The local media would already be erased.
- **E — Incorrect:** The retained system disk would no longer exist.

**Sources:** [Oracle: terminate](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/terminatinginstance.htm) · [Oracle: boot](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm) · [Oracle: vol](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm)

---

### H25 — AD boundary and clone

**Domain:** Block Volume | **Select 1**

A source volume sits in AD-1; test instances run in AD-2 of the same region. A completed backup exists. The source must stay unchanged, and the test team needs independent writable storage. Which design is compatible with location constraints?

A. Move the source to the test compartment and attach it in AD-2.
B. Directly clone into AD-2 from the source in AD-1.
C. Restore the completed backup into a new volume in AD-2.
D. Create a direct clone in AD-1 and attach in AD-2.

**Answer:** C

- **A — Incorrect:** A compartment change does not relocate the underlying disk.
- **B — Incorrect:** Direct cloning is scoped to the source AD.
- **C — Correct:** A backup can be restored into another AD in the region.
- **D — Incorrect:** Normal attachment requires matching AD placement.

**Sources:** [Oracle: clone](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/cloningavolume.htm) · [Oracle: backup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm) · [Oracle: vcreate](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/creatingavolume.htm)

---

### H26 — Clone concurrency

**Domain:** Block Volume | **Select 1**

An attached source volume is being cloned. The first clone operation is still copying data in the background. Several more independent clones of the same attached source are requested. Which action is consistent with the documented concurrency rules?

A. Wait for the active attached-source clone operation to complete before starting another.
B. Initiate up to ten concurrent clones because the source is still attached.
C. Start immediately because an Available clone always means background copying has completed.
D. Use different destination compartments to permit concurrent attached-source clone operations.

**Answer:** A

- **A — Correct:** An attached source permits one in-progress clone operation at a time.
- **B — Incorrect:** The larger concurrency allowance is for a detached source.
- **C — Incorrect:** Availability can precede completion of copying.
- **D — Incorrect:** Destination compartment does not remove the source restriction.

**Sources:** [Oracle: clone](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/cloningavolume.htm)

---

### H27 — Restore dependency chain

**Domain:** Block Volume | **Select 1**

An old full backup is no longer required. Wednesday's completed incremental backup must remain recoverable. Which statement describes OCI managed backup restore?

A. Combine every incremental backup as files in an Object Storage bucket before restoring.
B. Restore the full backup, then apply all intervening incremental snapshots manually.
C. Keep the original full backup forever because Wednesday is only a delta.
D. Restore the retained Wednesday recovery point without replaying the older backups manually.

**Answer:** D

- **A — Incorrect:** The managed backup process does not require this user-managed reconstruction.
- **B — Incorrect:** OCI restores the chosen backup's full data without that manual chain.
- **C — Incorrect:** A retained incremental backup is usable as a recovery point.
- **D — Correct:** OCI handles the backup dependencies; deletion of older backups can affect retained backup size.

**Sources:** [Oracle: backup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm)

---

### H28 — Group policy conflict

**Domain:** Block Volume | **Select 1**

A three-disk application needs coordinated scheduled group backups. One candidate disk has an independent backup policy, and the target group already has a custom policy. What must the operator do to add that disk?

A. Replace the individual assignment with an Oracle-defined Gold policy before joining.
B. Remove the disk's individual backup-policy assignment before joining the managed group.
C. Keep the disk's individual policy and add it under the group's policy.
D. Add the disk first and rely on whichever policy runs earliest.

**Answer:** B

- **A — Incorrect:** The member still has a separate assignment.
- **B — Correct:** The existing member assignment conflicts with the group's assigned policy.
- **C — Incorrect:** This does not resolve the documented assignment conflict.
- **D — Incorrect:** The design must resolve conflicting assignments instead of racing schedules.

**Sources:** [Oracle: gcreate](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/create-volume-group.htm) · [Oracle: gpol](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Scheduled_Backups.htm)

---

### H29 — Remote copies and encryption

**Domain:** Block Volume | **Select 2**

A local backup schedule must automatically copy every scheduled backup to a secondary region, protected under a customer-managed key located there. Which TWO configuration decisions are required?

A. Edit the Oracle-defined policy directly to enable cross-region copy.
B. Use an editable user-defined policy configured for cross-region copies.
C. Assume the source-region Vault key is copied together with each backup.
D. Set a destination retention period independently by relying on automatic copies to differ by default.
E. Configure the applicable destination-region Vault key for the copy.

**Answer:** B, E

- **A — Incorrect:** The predefined policy must be duplicated into an editable policy.
- **B — Correct:** Automatic scheduled copying requires a custom policy.
- **C — Incorrect:** Keys for the copied backup must be selected for the destination when needed.
- **D — Incorrect:** The policy-based copy retains the source backup's retention period.
- **E — Correct:** The source key is not automatically copied as the destination key.

**Sources:** [Oracle: bpol](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/schedulingvolumebackups.htm)

---

### H30 — Group count and capacity

**Domain:** Block Volume | **Select 1**

A proposed volume group contains four 1 TB boot disks and twenty-eight 4.5 TB data disks. Assume simple decimal TB values and the current maximum of 32 volumes and 128 TB combined. Which conclusion is correct?

A. The member count fits; the combined 130 TB exceeds capacity.
B. The group fits because every individual disk is below 32 TB.
C. The group fits because only the 126 TB data disks count.
D. The member count exceeds 32 because boot volumes count twice.

**Answer:** A

- **A — Correct:** All member sizes count: 4 plus 126 equals 130.
- **B — Incorrect:** Individual disk size validity does not override the group total.
- **C — Incorrect:** Boot volume capacity counts in the combined total.
- **D — Incorrect:** Boot volumes are included as individual members.

**Sources:** [Oracle: group](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups.htm)

---

### H31 — Coordinated backup consistency

**Domain:** Block Volume | **Select 1**

A database spreads data and redo logs across three block volumes. The team needs a coordinated restore point, but the database cannot be paused. Which guarantee can OCI volume group backups provide?

A. Independent crash-consistent points taken separately for each volume.
B. A coordinated crash-consistent point across the member volumes.
C. A transaction-consistent point across the member volumes.
D. A coordinated point that includes unflushed database memory.

**Answer:** B

- **A — Incorrect:** The coordinated group operation is intended to avoid independently timed volume backups.
- **B — Correct:** Group backups coordinate the block-level point in time; application consistency requires application coordination.
- **C — Incorrect:** OCI cannot guarantee that database-level transactions or buffered writes have been committed.
- **D — Incorrect:** Block-level backup does not capture volatile application memory.

**Sources:** [Oracle: group](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups.htm) · [Oracle: gbackup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Volume_Group_Backups.htm)

---

### H32 — Failover of a replicated group

**Domain:** Block Volume | **Select 1**

An application has a replicated boot volume and two replicated data volumes in a volume group. The source region becomes unavailable. The recovery operator wants to create usable volumes from the remote coordinated replica. What should they do?

A. Activate the destination volume group replica to create a new volume group.
B. Restore the original group backup directly from the group replica.
C. Create a new group containing the destination replica identifiers.
D. Attach the destination group replica directly to replacement compute instances.

**Answer:** A

- **A — Correct:** Activation creates usable volumes from the group replica in the destination.
- **B — Incorrect:** Replication and backup use different resources and recovery operations.
- **C — Incorrect:** A volume group contains usable volumes, not replica identifiers.
- **D — Incorrect:** Replica objects must be activated before the resulting volumes can be attached.

**Sources:** [Oracle: rep](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumereplication.htm) · [Oracle: gactivate](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/create-activate-replica-bv-volume-group.htm)

---

### H33 — Recovery objectives

**Domain:** Block Volume | **Select 2**

A production volume must recover quickly after a regional outage and also recover data deleted accidentally several weeks earlier. The company wants both capabilities without relying on guest-level copies. Choose two actions.

A. Create a single clone and reuse it as the remote replica.
B. Enable replication and retain only the current remote replica.
C. Configure scheduled backups with sufficient historical retention.
D. Increase the volume's VPU setting before each replication cycle.
E. Enable cross-region asynchronous replication for the volume.

**Answer:** C, E

- **A — Incorrect:** A clone is a point-in-time copy, not an automatically refreshed remote replica.
- **B — Incorrect:** A current replica alone is insufficient for recovery of older deleted data.
- **C — Correct:** Backups preserve older recoverable points for logical corruption or deletion.
- **D — Incorrect:** Performance provisioning does not create historical recovery points.
- **E — Correct:** Replication provides a recent remote recovery copy.

**Sources:** [Oracle: rep](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumereplication.htm) · [Oracle: backup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm)

---

### H34 — Guest expansion

**Domain:** Block Volume | **Select 1**

A Linux VM has an attached block volume. OCI Console now shows twice its original size after an online resize, but `df -h` still reports the old filesystem capacity. No migration is desired. What is the next action?

A. Detach and reattach the resized volume without changing its filesystem.
B. Increase the volume's VPU level and refresh the filesystem statistics.
C. Rescan the block device if needed, then extend the partition and filesystem.
D. Rescan the mount table and remount the filesystem without growing it.

**Answer:** C

- **A — Incorrect:** Reattachment alone does not expand the existing filesystem.
- **B — Incorrect:** VPU settings change performance, not filesystem geometry.
- **C — Correct:** The guest must recognize the larger device and extend applicable guest storage layers.
- **D — Incorrect:** Remounting alone does not increase filesystem size.

**Sources:** [Oracle: resize](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/update-online-resize-block-boot-volume.htm)

---

### H35 — Performance floor and ceiling

**Domain:** Block Volume | **Select 1**

A workload has unpredictable I/O. Operations wants a baseline of 20 VPUs/GB and a permitted increase to 60 VPUs/GB under load, without manually resizing or changing performance each day. Which configuration fits?

A. Set default performance to 20 and increase volume capacity to permit 60.
B. Set the default performance to 20 and performance-autotune maximum to 60.
C. Set the default performance to 60 and performance-autotune maximum to 60.
D. Set default performance to 20 and enable detached volume autotuning only.

**Answer:** B

- **A — Incorrect:** Increasing capacity is not the requested automatic VPU-per-GB adjustment.
- **B — Correct:** Performance-based autotuning scales within the configured baseline and maximum.
- **C — Incorrect:** That does not provide the desired lower baseline.
- **D — Incorrect:** Detached-volume optimization does not scale attached workload performance.

**Sources:** [Oracle: perf](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumeperformance.htm) · [Oracle: tune](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/perf-based.htm)

---

### H36 — Detached optimization

**Domain:** Block Volume | **Select 1**

A test volume is frequently detached for multiple days between tests. It needs its configured I/O performance when reattached, but should minimize performance charges while detached. Which feature addresses this?

A. A scheduled clone, with the source retained at its original VPUs.
B. A Lower Cost default, retained permanently after every attachment.
C. Performance-based autotuning, with a high maximum during detachment.
D. Detached volume autotuning, with the baseline restored after attachment.

**Answer:** D

- **A — Incorrect:** Cloning creates another volume rather than reducing detached performance cost.
- **B — Incorrect:** That keeps the volume at a lower default even during active tests.
- **C — Incorrect:** Performance-based autotuning addresses changes in attached workload demand.
- **D — Correct:** Detached-volume autotuning reduces performance when detached and restores configured performance on attachment.

**Sources:** [Oracle: detach](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/detached-perf.htm) · [Oracle: tune](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/perf-based.htm)

---

### H37 — Shared writes

**Domain:** Block Volume | **Select 2**

Two compute instances in the same availability domain will access the same block volume concurrently. Both must write files to shared storage. Choose two necessary design decisions.

A. Create two independent clones and mount them as one shared filesystem.
B. Use a read/write shareable volume attachment for both instances.
C. Use an ordinary standalone filesystem independently on both instances.
D. Use a cluster-aware filesystem or application-managed write coordination.
E. Use a separate standard read/write attachment on each instance.

**Answer:** B, D

- **A — Incorrect:** Clones are separate volumes and do not share updates.
- **B — Correct:** Shareable read/write attachment permits concurrent block access.
- **C — Incorrect:** Independent filesystem writers can corrupt metadata and data.
- **D — Correct:** Coordinating concurrent writers is necessary to avoid data corruption.
- **E — Incorrect:** Standard non-shareable attachment is not the intended concurrent-writer configuration.

**Sources:** [Oracle: vol](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm) · [Oracle: vcreate](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/creatingavolume.htm)

---

### H38 — Availability domain move

**Domain:** Block Volume | **Select 2**

A team must recover an encrypted block volume in a different availability domain within the same region. It needs independent storage for the replacement VM and continued encryption at rest. Choose two statements that apply.

A. The restored block volume remains encrypted at rest.
B. Attach the original block volume directly across availability domains.
C. Disable storage encryption temporarily during the availability-domain move.
D. Restore a volume backup into the replacement instance's availability domain.
E. Create an ordinary volume clone directly in the other availability domain.

**Answer:** A, D

- **A — Correct:** OCI Block Volume encryption at rest applies to restored volumes as well.
- **B — Incorrect:** A volume attachment requires the volume and instance to be in the same AD.
- **C — Incorrect:** Encryption at rest is not disabled to perform backup and restore.
- **D — Correct:** A regional backup can be used to restore a usable volume in the target AD.
- **E — Incorrect:** The standard clone operation is limited to the source availability domain.

**Sources:** [Oracle: vol](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm) · [Oracle: backup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm) · [Oracle: enc](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/enable-intransit-encryption.htm)

---

### H39 — Granular recovery

**Domain:** Block Volume | **Select 1**

A volume group backup contains four volumes. One disk is damaged, while the other three are healthy. The administrator wants to recover only the affected disk from that backup with minimal new storage. Which action fits?

A. Overwrite the damaged disk in place using the entire group backup.
B. Activate the volume group backup directly as a read-only disk.
C. Restore the whole volume group, then discard the three healthy copies.
D. Restore the selected member volume's backup as an individual volume.

**Answer:** D

- **A — Incorrect:** Backup restoration creates a volume; it does not overwrite a live attached volume in place.
- **B — Incorrect:** Backup objects must be restored into usable volumes, not attached directly.
- **C — Incorrect:** An entire-group restore is possible but unnecessary for the requested minimal recovery.
- **D — Correct:** Group backups include member backups that can be restored individually.

**Sources:** [Oracle: group](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups.htm) · [Oracle: gbackup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Volume_Group_Backups.htm)

---

### H40 — Automatic tiering conflict

**Domain:** Object Storage | **Select 1**

A Standard bucket stores 10 MiB objects. Its lifecycle rule transitions objects to Infrequent Access after 30 days. The owner instead wants OCI to choose transitions based on access patterns. What change is required?

A. Remove the conflicting Infrequent Access transition rule and enable Auto-Tiering.
B. Disable Auto-Tiering and shorten the lifecycle transition to one day.
C. Change the default bucket tier to Archive and enable Auto-Tiering.
D. Keep the transition rule and enable Auto-Tiering on the same bucket.

**Answer:** A

- **A — Correct:** Auto-Tiering uses access patterns and conflicts with lifecycle rules that move objects to Infrequent Access.
- **B — Incorrect:** Age-based lifecycle rules do not implement the required access-pattern behavior.
- **C — Incorrect:** Auto-Tiering is a Standard bucket capability for Standard and Infrequent Access.
- **D — Incorrect:** The conflicting lifecycle transition must be removed before Auto-Tiering is used.

**Sources:** [Oracle: tiers](https://docs.oracle.com/en-us/iaas/Content/Object/Concepts/understandingstoragetiers.htm) · [Oracle: buckets](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/managingbuckets.htm)

---

### H41 — Retention versus lifecycle

**Domain:** Object Storage | **Select 2**

A bucket has a locked time-bound retention rule that still protects a report. The lifecycle policy attempts to delete it tonight. The application also attempts to replace the object using the same name. Choose two expected outcomes.

A. A bucket administrator can immediately remove the locked rule.
B. Replacing the report succeeds if the object's versioning is suspended.
C. Replacing the protected report is blocked while retention applies.
D. The lifecycle deletion is blocked while the report remains protected.
E. Lifecycle deletion succeeds because it runs as an OCI service.

**Answer:** C, D

- **A — Incorrect:** A locked time-bound rule cannot simply be deleted or shortened.
- **B — Incorrect:** Suspending versioning does not remove retention protection.
- **C — Correct:** Retention prevents changes that would overwrite or delete protected data.
- **D — Correct:** Lifecycle management cannot remove an object protected by an active retention rule.
- **E — Incorrect:** Service execution does not bypass object retention protection.

**Sources:** [Oracle: ret](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingretentionrules.htm) · [Oracle: buckets](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/managingbuckets.htm)

---

### H42 — Replication and retention placement

**Domain:** Object Storage | **Select 1**

A compliance team uses cross-region Object Storage replication. Its source bucket must enforce time-bound retention, and it wants the same retention rule on the replication destination during replication. Which assessment is correct?

A. Retention is automatically inherited by the replication destination bucket.
B. Retention can be configured on the source, but not the replication destination.
C. Retention can be configured only on the replication destination bucket.
D. Retention can be configured on both source and replication destination.

**Answer:** B

- **A — Incorrect:** Replication does not duplicate the source retention configuration.
- **B — Correct:** OCI does not permit retention rules on a bucket acting as a replication destination.
- **C — Incorrect:** A source bucket may have retention rules.
- **D — Incorrect:** The destination restriction prevents using retention there during replication.

**Sources:** [Oracle: ret](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingretentionrules.htm) · [Oracle: buckets](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/managingbuckets.htm)

---

### H43 — Suspended versioning

**Domain:** Object Storage | **Select 1**

A bucket previously had versioning enabled. The administrator suspends versioning to stop generating additional versions. Old versions must remain available for investigations. Which behavior should the administrator expect?

A. Existing versions remain; new writes follow suspended-versioning behavior.
B. Existing versions merge into the current object when it is overwritten.
C. Existing versions are removed; new writes continue producing version IDs.
D. Existing versions become inaccessible until versioning is enabled again.

**Answer:** A

- **A — Correct:** Suspension preserves previously created versions but stops automatic creation of new version IDs.
- **B — Incorrect:** OCI does not merge the content of historical versions into an overwritten object.
- **C — Incorrect:** Suspension neither automatically deletes existing versions nor continues normal enabled versioning.
- **D — Incorrect:** Existing versions can still be accessed and managed as versions.

**Sources:** [Oracle: buckets](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/managingbuckets.htm)

---

### H44 — Revoking delegated access

**Domain:** Object Storage | **Select 1**

A partner received a pre-authenticated request URL valid for seven days. After two days, access must be revoked immediately without deleting the underlying objects or changing the bucket's visibility. What should the administrator do?

A. Change the expiration time of the existing request to today.
B. Delete that pre-authenticated request from the bucket's request list.
C. Disable public bucket access while keeping the request active.
D. Rotate an unrelated user's API signing key in the same compartment.

**Answer:** B

- **A — Incorrect:** An existing PAR cannot be edited; it can be deleted and recreated.
- **B — Correct:** Deleting the PAR revokes access granted through its URL.
- **C — Incorrect:** A PAR can grant access to private buckets independently of public visibility.
- **D — Incorrect:** Other users' API signing keys do not revoke this pre-authenticated request.

**Sources:** [Oracle: par](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingpreauthenticatedrequests.htm)

---

### H45 — Access latency and storage costs

**Domain:** Object Storage | **Select 1**

A telemetry archive is accessed only once every few months. The retrieval service must read the object immediately when an incident ticket is filed, without a staging operation. Lower storage charges matter and retrieval charges are acceptable. Which tier fits?

A. Standard, which favors frequent access at higher storage cost.
B. Infrequent Access, which supports direct access with retrieval charges.
C. Archive, which requires restoration before the object can be read.
D. Archive, with Auto-Tiering enabled for immediate object restoration.

**Answer:** B

- **A — Incorrect:** Standard meets latency but is less suited to the explicit infrequent-access cost objective.
- **B — Correct:** Infrequent Access supports immediate object retrieval with lower storage cost and retrieval fees.
- **C — Incorrect:** Archive introduces a restoration delay that conflicts with immediate access.
- **D — Incorrect:** Auto-Tiering does not automatically restore archived objects on demand.

**Sources:** [Oracle: tiers](https://docs.oracle.com/en-us/iaas/Content/Object/Concepts/understandingstoragetiers.htm)

---

### H46 — Root squash and POSIX permissions

**Domain:** File Storage | **Select 1**

A Linux NFS client successfully mounts a File Storage export. The export applies root squash with the anonymous UID/GID configured. A root process tries to write to a file owned by another UID, with mode 0644. What determines the result?

A. The export's read/write access automatically bypasses individual file permissions.
B. The original client root identity overrides the file's UNIX permissions.
C. The compartment's IAM permissions directly override the file's UNIX permissions.
D. The mapped anonymous identity is subject to the file's UNIX permissions.

**Answer:** D

- **A — Incorrect:** Read/write export access does not bypass UNIX file permission checks.
- **B — Incorrect:** Root squash prevents remote root from retaining privileged root identity.
- **C — Incorrect:** OCI IAM governs management-plane access, not POSIX file writes over NFS.
- **D — Correct:** Root squash maps root to the anonymous identity; POSIX permissions still apply.

**Sources:** [Oracle: fss](https://docs.oracle.com/en-us/iaas/Content/File/Concepts/securitylayers.htm) · [Oracle: export](https://docs.oracle.com/en-us/iaas/Content/File/Tasks/exportoptions.htm)

---

### H47 — Layered access controls

**Domain:** File Storage | **Select 2**

Two client subnets can already reach the same NFS mount target. Team A should have read/write export access; Team B should have read-only export access. The filesystem must also enforce per-user file permissions. Choose two controls.

A. Set root squash for Team B and rely on it to prevent every write.
B. Configure source CIDR-specific read/write and read-only NFS export options.
C. Set appropriate UNIX ownership and permissions on files and directories.
D. Assign the read IAM verb to Team B's OCI user group for NFS reads.
E. Deny all NFS network traffic from Team B at the mount target.

**Answer:** B, C

- **A — Incorrect:** Root squash affects root identity, not all possible client writes.
- **B — Correct:** Export options can grant different access levels based on client network source.
- **C — Correct:** Filesystem permissions control individual user and group operations.
- **D — Incorrect:** IAM file-family permissions are not an NFS filesystem read/write ACL.
- **E — Incorrect:** That would prevent both reads and writes, violating the read-only requirement.

**Sources:** [Oracle: fss](https://docs.oracle.com/en-us/iaas/Content/File/Concepts/securitylayers.htm) · [Oracle: export](https://docs.oracle.com/en-us/iaas/Content/File/Tasks/exportoptions.htm)

---

### H48 — Network access versus export visibility

**Domain:** File Storage | **Select 1**

An administrator adds a client's CIDR to a read/write export option. The client still cannot establish an NFS connection, and network path analysis shows that security rules block the required traffic to the mount target. Which change resolves the demonstrated issue?

A. Permit the required File Storage traffic in the applicable network security rules.
B. Change the export's anonymous UID and GID to the client's user.
C. Change the client's export option from read/write to read-only.
D. Add a management-plane IAM policy for the client's OCI compartment.

**Answer:** A

- **A — Correct:** Export authorization cannot compensate for blocked network connectivity.
- **B — Incorrect:** Identity mapping does not establish a blocked NFS network connection.
- **C — Incorrect:** Both access modes still require connectivity to the mount target.
- **D — Incorrect:** IAM permissions do not remove packet-level network restrictions.

**Sources:** [Oracle: fss](https://docs.oracle.com/en-us/iaas/Content/File/Concepts/securitylayers.htm) · [Oracle: export](https://docs.oracle.com/en-us/iaas/Content/File/Tasks/exportoptions.htm) · [Oracle: nsg](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/networksecuritygroups.htm)

---

### H49 — Policy inheritance with least privilege

**Domain:** IAM | **Select 1**

A parent compartment contains two child compartments, A and B. Developers should inspect instances in both, but manage instances in A only. Existing policies grant inspect access in the parent. What additional statement satisfies the requirement without expanding management access to B?

A. Allow the developers to manage instance-family in child compartment B.
B. Allow the developers to manage instance-family in the parent compartment.
C. Allow the developers to manage instance-family in child compartment A.
D. Allow the developers to inspect instance-family in child compartment A.

**Answer:** C

- **A — Incorrect:** The added management access would apply to the wrong child.
- **B — Incorrect:** Policy inheritance gives management permissions to both child compartments.
- **C — Correct:** The additional permission is scoped to A; inherited inspect access remains available in both.
- **D — Incorrect:** Inspect permission does not provide the required management capability.

**Sources:** [Oracle: iam](https://docs.oracle.com/en-us/iaas/Content/Identity/policieshow/Policy_Inheritance.htm) · [Oracle: policy](https://docs.oracle.com/en-us/iaas/Content/Identity/Concepts/policies.htm)

---

### H50 — Private connectivity and identity

**Domain:** Networking | **Select 1**

A private subnet has OCI Service Gateway routing, and an instance can resolve and reach the regional Object Storage endpoint. The SDK uses instance principal authentication but receives an authorization error when uploading. The bucket is private. Which action addresses the likely missing controls?

A. Change the subnet's security list to allow additional Object Storage egress.
B. Add a public IP to the instance and preserve the SDK credentials.
C. Replace the Service Gateway route with a NAT Gateway route.
D. Validate the dynamic group membership and its object write IAM policy.

**Answer:** D

- **A — Incorrect:** The endpoint is already reachable; additional egress does not authorize the object operation.
- **B — Incorrect:** Public addressing does not grant the instance principal rights to write to the bucket.
- **C — Incorrect:** The existing service route works; changing routing does not supply IAM authorization.
- **D — Correct:** Network reachability is established; instance principal access requires identity membership and suitable IAM permissions.

**Sources:** [Oracle: sg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/servicegateway.htm) · [Oracle: principal](https://docs.oracle.com/en-us/iaas/Content/Identity/callresources/callingservicesfrominstances.htm) · [Oracle: policy](https://docs.oracle.com/en-us/iaas/Content/Identity/Concepts/policies.htm)

---

### H51 — Regional recovery with private connectivity

**Domain:** Integrated | **Select 3**

The primary region contains private compute, a volume group with boot and data disks, and a private Object Storage bucket. The DR region already has its own private VCN and Service Gateway, plus a synchronized DR bucket. The RPO permits asynchronous replication. Recovery must not expose OCI service traffic to the internet. Choose THREE design actions.

A. Rely on group replica activation to recreate primary bucket IAM policies.
B. Attach the primary group's original disks to the DR region's instances.
C. Replicate the volume group and activate its replica in the DR region.
D. Configure DR subnet service routing for the appropriate regional service CIDR.
E. Authorize the DR instances' dynamic group to access the intended DR bucket.
F. Reuse the primary VCN's service gateway as the DR subnet's next hop.

**Answer:** C, D, E

- **A — Incorrect:** Volume replication does not reproduce IAM policies or object storage configuration.
- **B — Incorrect:** Block volumes cannot be attached across regions; replicas must be activated into usable volumes.
- **C — Correct:** Group replication and activation supply a recent coordinated regional recovery copy.
- **D — Correct:** The DR service gateway route permits private access to supported regional OCI services.
- **E — Correct:** The new compute identities need permissions on their target bucket; route access alone is insufficient.
- **F — Incorrect:** A gateway is associated with its own VCN, not an arbitrary remote VCN.

**Sources:** [Oracle: rep](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumereplication.htm) · [Oracle: gactivate](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/create-activate-replica-bv-volume-group.htm) · [Oracle: sg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/servicegateway.htm) · [Oracle: policy](https://docs.oracle.com/en-us/iaas/Content/Identity/Concepts/policies.htm)

---

### H52 — Replica recovery and point-in-time corruption

**Domain:** Integrated | **Select 1**

A database update corrupts the contents of two volumes in a replicated group. The corruption has reached the remote replica. A coordinated group backup was completed before the update, and the primary region is healthy. Management wants recovery without modifying the current database disks. Which operation best satisfies all constraints?

A. Restore the earlier volume group backup to a separate group for recovery.
B. Clone both current primary volumes separately and attach them to recovery compute.
C. Create a new primary volume group backup, then restore it separately.
D. Activate the current replica in the secondary region and attach its volumes.

**Answer:** A

- **A — Correct:** The earlier group backup provides an independent coordinated historical restore point.
- **B — Incorrect:** The resulting clones preserve corrupted data and lack the required earlier recovery point.
- **C — Incorrect:** A new backup provides independent volumes but captures the already-corrupted state.
- **D — Incorrect:** Activation gives an independent copy, but it includes the replicated corruption.

**Sources:** [Oracle: group](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups.htm) · [Oracle: gbackup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Volume_Group_Backups.htm) · [Oracle: rep](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumereplication.htm)

---

### H53 — Request success and return path failure

**Domain:** Integrated | **Select 1**

A private frontend VCN communicates with a backend VCN through a DRG. The frontend uses HTTPS from ephemeral port 52000. Forward and return route tables are correct. Backend ingress is stateless; its egress permits only TCP destination 443. Frontend stateful egress permits TCP/443 and no other restrictions apply. Which minimal change restores the exchange?

A. Allow backend stateless ingress from TCP 443 to destination 52000.
B. Allow backend stateless egress from TCP 443 to frontend destination 52000.
C. Add a DRG ingress route for the frontend subnet's existing CIDR.
D. Allow frontend stateless egress from TCP 443 to backend destination 52000.

**Answer:** B

- **A — Incorrect:** This matches a response in the wrong direction, rather than the missing egress.
- **B — Correct:** The backend needs an explicit return rule because its ingress is stateless.
- **C — Incorrect:** Both directions of routing are already correct; the missing control is egress.
- **D — Incorrect:** The frontend originates requests from the ephemeral port, not port 443.

**Sources:** [Oracle: drg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/drg-create-attachment.htm) · [Oracle: sec](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/securityrules.htm)

---

### H54 — Data-protection cost and instant recovery

**Domain:** Integrated | **Select 2**

A private Linux workload writes an audit export every night to Object Storage. For new exports, each file is over 1 MiB, rarely read after the first week, but must be immediately readable for one year. Deletion or overwrite must be blocked for the retention period. An existing lifecycle rule transitions exports to Archive. Choose TWO changes.

A. Retain Archive transitions and use a pre-authenticated URL for instantaneous reads.
B. Replace retention with a lifecycle expiration rule set to one year.
C. Enable versioning while keeping the existing Archive transition unchanged.
D. Replace Archive transition with an eligible Infrequent Access transition.
E. Configure a time-bound retention rule covering the required protection period.

**Answer:** D, E

- **A — Incorrect:** PAR grants authorization but cannot eliminate an Archive restore requirement.
- **B — Incorrect:** Expiration schedules deletion but does not prevent earlier overwrite or deletion.
- **C — Incorrect:** Versioning does not guarantee immutability or eliminate the Archive retrieval delay.
- **D — Correct:** Infrequent Access permits immediate reads and suits infrequent retrieval. Lifecycle storage-tier changes are permitted on retention-protected objects.
- **E — Correct:** Retention prevents protected objects from being overwritten or deleted.

**Sources:** [Oracle: ret](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingretentionrules.htm) · [Oracle: tiers](https://docs.oracle.com/en-us/iaas/Content/Object/Concepts/understandingstoragetiers.htm)

---

### H55 — IAM and subnet scope

**Domain:** Integrated | **Select 1**

A Dev VM belongs to a dynamic group that matches the correct Dev compartment. DNS and TLS to Object Storage succeed. A replacement bucket is located in Prod; the current dynamic-group policy grants manage objects only in Dev. Security requires the VM to read Prod objects but never modify them. Which action meets both conditions?

A. Grant the existing dynamic group read-object access scoped to the Prod bucket.
B. Change the dynamic group's match from Dev instances to Prod bucket resources.
C. Grant the existing dynamic group inspect-object access scoped to the Prod bucket.
D. Move the existing manage-object policy from Dev to the Prod compartment.

**Answer:** A

- **A — Correct:** The intended identity and least-privilege target resource scope are the required changes.
- **B — Incorrect:** The workload instance must be matched; buckets are not the authenticating VM identity.
- **C — Incorrect:** Inspect permits metadata listing but does not provide the required object-content retrieval.
- **D — Incorrect:** This would unnecessarily grant write or other manage permissions in Prod.

**Sources:** [Oracle: principal](https://docs.oracle.com/en-us/iaas/Content/Identity/callresources/callingservicesfrominstances.htm) · [Oracle: policy](https://docs.oracle.com/en-us/iaas/Content/Identity/Concepts/policies.htm) · [Oracle: sg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/servicegateway.htm)

---

### H56 — Network isolation and load balancing

**Domain:** Integrated | **Select 2**

An application has two HTTPS paths that require separate backend pools. Internet clients must reach only a public entry point; backend VMs have private addresses and must accept service traffic only from the entry point. Choose TWO design choices.

A. Use a public Network Load Balancer to select different backend sets by URL path.
B. Use weighted DNS responses to choose backend sets based on request path.
C. Permit backend application ingress from the load balancer's NSG on the service port.
D. Use a public application Load Balancer with path-based routing to private backends.
E. Permit backend application ingress from the public client's entire address range.

**Answer:** C, D

- **A — Incorrect:** Network Load Balancer is layer 4 and does not select backends using HTTP paths.
- **B — Incorrect:** DNS resolution does not contain the HTTP request path.
- **C — Correct:** NSG-based ingress can restrict backend service access to the load balancer.
- **D — Correct:** HTTP routing supports selecting the backend set per requested path.
- **E — Incorrect:** Backend access is intended only through the public entry point, not directly from clients.

**Sources:** [Oracle: lb](https://docs.oracle.com/en-us/iaas/Content/Balance/Tasks/path-route-set_management.htm) · [Oracle: nsg](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/networksecuritygroups.htm)

---

### H57 — Boot volume replacement and cost

**Domain:** Integrated | **Select 1**

A stopped VM has a detachable data volume and an encrypted boot volume. Its shape must be replaced, preserving OS configuration and data. The replacement will be deployed in another AD of the same region. Which plan minimizes risk to the original disks?

A. Clone both in the source AD, then launch using those clones in the target AD.
B. Back up the boot volume only and attach the original data volume from the target AD.
C. Preserve both original volumes and directly attach them from the target AD.
D. Back up both volumes, restore both in the target AD, and launch there.

**Answer:** D

- **A — Incorrect:** Cloning produces independent disks but does not place them in the different AD.
- **B — Incorrect:** The boot recovery is feasible but the data attachment violates the AD boundary.
- **C — Incorrect:** Preserving the volumes alone does not remove the same-AD attachment restriction.
- **D — Correct:** Backup restore permits independent disks in the target AD, including a restored boot volume.

**Sources:** [Oracle: backup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm) · [Oracle: boot](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm) · [Oracle: vol](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm)

---

### H58 — Volume performance and guest usage

**Domain:** Integrated | **Select 2**

A 500 GB volume has already been expanded to 1 TB. Linux sees a 1 TB device, but `df` reports 500 GB. Application latency is high at peak load; separately, the volume must scale performance above a fixed baseline when needed. Choose TWO independent corrective actions.

A. Use detached-volume autotuning while the workload continues using the device.
B. Remove the existing filesystem and rely on OCI's online resize to preserve its contents.
C. Increase the OCI volume size again and leave the guest filesystem unchanged.
D. Configure performance-based autotuning with the desired baseline and maximum.
E. Extend the guest storage layers and filesystem to use the new device capacity.

**Answer:** D, E

- **A — Incorrect:** The detached feature is for idle detached storage, not active I/O performance.
- **B — Incorrect:** Deleting the filesystem is destructive and is not required for normal online expansion.
- **C — Incorrect:** Additional device capacity will not automatically fix the existing filesystem geometry.
- **D — Correct:** Performance autotuning addresses changing I/O demand within configured bounds.
- **E — Correct:** Device size and filesystem size are different; guest expansion addresses the capacity gap.

**Sources:** [Oracle: resize](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/update-online-resize-block-boot-volume.htm) · [Oracle: tune](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/perf-based.htm)

---

### H59 — Hybrid failover path

**Domain:** Integrated | **Select 1**

Two on-premises sites use IPsec VPN tunnels and BGP toward an OCI DRG. The application subnet's DRG route and ingress/egress rules are correct. The DRG route table assigned to the VCN attachment imports only Site A prefixes; Site B advertises its unique subnet but is unreachable. The requirement is to preserve Site A and permit Site B. Which change addresses the missing routing?

A. Remove Site A's imported routes and leave the import distribution otherwise unchanged.
B. Add Site B CIDR to the application security list while retaining current DRG imports.
C. Adjust the relevant DRG import distribution to include eligible Site B learned routes.
D. Replace the application's existing DRG route with a NAT Gateway default route.

**Answer:** C

- **A — Incorrect:** That harms Site A without adding the missing Site B reachability.
- **B — Incorrect:** Packet rules are already correct, and security rules cannot install missing DRG routes.
- **C — Correct:** The correct routes must enter the DRG table used for the return path.
- **D — Incorrect:** NAT does not provide the private VPN routing needed to reach Site B.

**Sources:** [Oracle: drg](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/drg-create-attachment.htm) · [Oracle: vpn](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/overviewIPsec.htm)

---

### H60 — Independent backup schedule and consistency

**Domain:** Integrated | **Select 2**

Two databases share a volume group. The individual data volumes have legacy independent backup schedules; the group has no policy yet. The team needs a single coordinated backup schedule and a recent off-region recovery copy. Choose TWO design decisions.

A. Keep every individual policy and use their start times as a coordinated point.
B. Remove independent policy assignments, then assign a group backup policy.
C. Omit a group policy and synchronize individual backup schedules.
D. Enable cross-region replication of the volume group for asynchronous remote recovery.
E. Replace both group backup and replication with a single local clone.

**Answer:** B, D

- **A — Incorrect:** Independent policy executions do not guarantee the coordinated group recovery point.
- **B — Correct:** A group policy coordinates backups and can be assigned only after removing conflicting member assignments.
- **C — Incorrect:** Separate schedules do not provide the requested coordinated group backup.
- **D — Correct:** Replication provides a recent remote coordinated recovery copy, separate from the backup history.
- **E — Incorrect:** A local clone lacks scheduled historical recovery and off-region availability.

**Sources:** [Oracle: gpol](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Scheduled_Backups.htm) · [Oracle: rep](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumereplication.htm) · [Oracle: gbackup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Volume_Group_Backups.htm)
