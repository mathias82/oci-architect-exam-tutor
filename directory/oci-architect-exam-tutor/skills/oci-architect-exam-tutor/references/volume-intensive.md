# Volume Intensive — original OCI and Linux storage scenarios

26 original public OCI architecture questions (V01–V26) plus 4 supplemental Linux troubleshooting questions (V27–V30). These are not official MyLearn or actual exam questions. The Linux items are optional operational background, not a claim about certification scope. Sources verified December 13, 2026; recheck changes and constraints before scoring. For every attempt, shuffle displayed options and remap keys and rationale labels before presentation, without changing the correct content. Keep keys, sources and rationales hidden until grading. Display one individually labeled English rationale for every option after grading; never group or skip options.

## OCI Block and Boot Volumes

### V01 — Attachment scope (Choose ONE)
A VM in AD-2 needs a new OCI data disk. An unused volume exists in AD-1 within the same region. Which plan satisfies the attachment scope?
A. Create a security list that allows iSCSI from AD-2.
B. Attach the AD-1 volume directly by adding a DRG route.
C. Move the existing volume to the VM's compartment.
D. Restore a suitable backup into AD-2 or create a new volume there.
Key: D.

- A — **Incorrect:** Network permissions do not overcome placement.
- B — **Incorrect:** A DRG changes routing, not volume placement.
- C — **Incorrect:** Compartments organize resources; they do not relocate a disk to another AD.
- D — **Correct:** An attachable volume must be located in the instance's AD.
Sources: [create](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/creatingavolume.htm); [backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm).

### V02 — Attachment type (Choose ONE)
An eligible VM needs a straightforward Block Volume attachment with no extra iSCSI connection commands. Which attachment type is appropriate?
A. Object Storage PAR
B. Paravirtualized
C. iSCSI
D. NFS export
Key: B.

- A — **Incorrect:** A PAR grants access to objects, not a virtual disk.
- B — **Correct:** The guest sees the virtual disk after the supported attachment operation.
- C — **Incorrect:** It may require guest connection setup when it is not configured automatically.
- D — **Incorrect:** This is an approach for File Storage rather than a Block Volume attachment.
Sources: [overview](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm).

### V03 — Shared write access (Choose TWO)
Two supported VMs in the same AD must write to the same block disk. Which TWO actions address safe shared access?
A. Configure a cluster-aware storage or application solution.
B. Use a conventional local filesystem on both VMs without coordination.
C. Attach the volume using shareable read/write access.
D. Treat a block attachment as an NFS export.
E. Enable read-only attachment on both VMs.
Key: A,C.

- A — **Correct:** Writers must coordinate updates to avoid corruption.
- B — **Incorrect:** Independent writers can corrupt shared data.
- C — **Correct:** This attachment mode allows concurrent writers.
- D — **Incorrect:** The block service does not automatically supply NFS semantics.
- E — **Incorrect:** Read-only access cannot satisfy the write requirement.
Sources: [overview](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm).

### V04 — Read-only access (Choose ONE)
A forensic VM must examine a data volume without being permitted to modify it at the volume attachment level. Which approach best matches the requirement?
A. Assign an Object Storage retention policy.
B. Attach the data volume as read-only.
C. Select Higher Performance for the volume.
D. Attach with ordinary read/write permissions and rely on a budget.
Key: B.

- A — **Incorrect:** Bucket controls do not apply to this attachment.
- B — **Correct:** This prevents guest writes through the attachment.
- C — **Incorrect:** A performance tier does not restrict writes.
- D — **Incorrect:** A budget does not prohibit disk writes.
Sources: [overview](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm).

### V05 — Online capacity expansion (Choose TWO)
An attached Linux data volume is almost full. The application can stay running; the filesystem supports online growth. Which TWO steps are required to make additional usable filesystem capacity available?
A. Have the guest recognize the new size and extend the required partition, logical volume and filesystem as appropriate.
B. Increase the OCI volume size.
C. Increase VPUs/GB only.
D. Shrink the current OCI volume before expanding it.
E. Change from a private to a public subnet.
Key: A,B.

- A — **Correct:** The guest storage layers must expose the expanded capacity.
- B — **Correct:** The underlying virtual disk needs additional capacity.
- C — **Incorrect:** Performance settings do not increase disk capacity.
- D — **Incorrect:** The service supports increasing volume size, not this shrink-first workflow.
- E — **Incorrect:** Network placement has no effect on disk size.
Sources: [resize](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/update-online-resize-block-boot-volume.htm); [edit](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/editvolume.htm).

### V06 — Size constraints (Choose ONE)
A team wants to reduce a 1 TB OCI data volume to 500 GB in place after deleting files. Which response is correct?
A. Detach the disk and shrink its cloud size directly.
B. Reduce the OCI volume size once df reports less than 500 GB.
C. Create a smaller supported volume and migrate validated data rather than shrinking the existing volume in place.
D. Set Lower Cost performance, which halves the provisioned capacity.
Key: C.

- A — **Incorrect:** Detaching does not make OCI volume shrink supported.
- B — **Incorrect:** Guest free space does not enable in-place shrink.
- C — **Correct:** OCI volume resizing only permits growth; migration is a separate operation.
- D — **Incorrect:** Performance settings do not resize the volume.
Sources: [edit](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/editvolume.htm).

### V07 — Independent development copy (Choose ONE)
A team needs an independently writable copy of a production data disk for a test VM in the same AD and tenancy, without a backup-and-restore workflow. Which feature fits?
A. Read-only shareable attachment
B. Direct Block Volume clone
C. Increase the original disk's performance tier.
D. Continuous cross-region replication
Key: B.

- A — **Incorrect:** It is neither an independent copy nor writable.
- B — **Correct:** A clone is an independent copy from the source at a particular point in time.
- C — **Incorrect:** This changes the source disk's performance rather than producing a copy.
- D — **Incorrect:** It targets replicas for DR and is unnecessary for the stated local copy.
Sources: [clone](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/cloningavolume.htm).

### V08 — Clone vs replica (Choose ONE)
A developer clones a source volume and then updates the original data. Which statement about the clone is correct?
A. The clone continuously synchronizes until it is detached.
B. The clone remains read-only for the life of the original.
C. The clone automatically moves to an alternate AD.
D. The original's subsequent writes do not automatically appear on the clone.
Key: D.

- A — **Incorrect:** That is not the lifecycle of a point-in-time clone.
- B — **Incorrect:** The clone can be used as a normal independent volume.
- C — **Incorrect:** A direct clone stays within the permitted source location.
- D — **Correct:** A clone captures the source at creation and then diverges.
Sources: [clone](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/cloningavolume.htm).

### V09 — Clone placement (Choose ONE)
A source volume in AD-1 must be copied for use in AD-3 of the same region. Which design avoids the direct clone placement constraint?
A. Create a backup and restore it in AD-3.
B. Request a direct clone in AD-3.
C. Enable shareable access and attach directly in AD-3.
D. Move the source to a different compartment before a direct clone.
Key: A.

- A — **Correct:** A regional backup can be restored into the desired AD.
- B — **Incorrect:** Direct clones stay in the original AD.
- C — **Incorrect:** Shareable access does not remove the AD attachment restriction.
- D — **Incorrect:** Compartments do not change the location constraint.
Sources: [clone](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/cloningavolume.htm); [backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm).

### V10 — Incremental recovery (Choose ONE)
Several backups exist. An old full backup is no longer required, but the latest available incremental backup must remain usable. Which statement is accurate?
A. An incremental backup can only recover changed files as separate objects.
B. The operator must manually apply every earlier incremental backup in chronological order.
C. The selected incremental backup can restore the entire volume as of its recovery point without manually replaying its predecessors.
D. All backups become unusable whenever the oldest full backup expires.
Key: C.

- A — **Incorrect:** Block Volume recovery restores volume content.
- B — **Incorrect:** The managed recovery mechanism does not require that manual replay.
- C — **Correct:** OCI manages backup dependencies and permits full recovery from the selected backup; storage consumption can adjust.
- D — **Incorrect:** OCI preserves the ability to recover from retained backups.
Sources: [backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm).

### V11 — Retention and timing (Choose TWO)
A team wants automated regional backup retention but needs a particular historical recovery point to be kept indefinitely. Which TWO considerations should it account for?
A. A backup policy guarantees the backup begins at the chosen minute in every situation.
B. A volume clone is automatically retained indefinitely as an Object Storage backup.
C. Changing a volume to Lower Cost prevents backup expiration.
D. Scheduled policy-based backups can expire under their retention settings.
E. Use an appropriate manual backup for the recovery point that must outlive scheduled expiry.
Key: D,E.

- A — **Incorrect:** The actual start can be delayed.
- B — **Incorrect:** A clone is a separate volume resource.
- C — **Incorrect:** Performance and backup retention are distinct.
- D — **Correct:** Retention controls how long scheduled recovery points remain available.
- E — **Correct:** Manual backup lifecycle can be managed separately; verify applicable retention controls.
Sources: [policies](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/schedulingvolumebackups.htm); [backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm).

### V12 — Cross-region scheduled copies (Choose ONE)
A database has an Oracle-defined policy; compliance now requires automatic copying of each scheduled backup to another region. Which approach supports that requirement?
A. Duplicate or create a user-defined policy, configure a destination region and assign it.
B. Edit the retention and cross-region settings directly on the Oracle-defined policy.
C. Set a File Storage export rule allowing the destination region.
D. Attach the source volume simultaneously in both regions.
Key: A.

- A — **Correct:** Automatic scheduled backup copies require a configurable user-defined policy.
- B — **Incorrect:** The predefined schedules are not editable in this way.
- C — **Incorrect:** NFS export controls do not configure block backup copies.
- D — **Incorrect:** The block attachment cannot span regions.
Sources: [policies](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/schedulingvolumebackups.htm); [crosscopy](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/create-destinationregion-bv-volume-backup-policy.htm).

### V13 — Recovery after AD loss (Choose ONE)
The source AD is unavailable, but the region remains operational and a completed regional backup is available. What is a valid recovery approach?
A. Attach the unavailable local volume by enabling a NAT gateway.
B. Wait for the source disk to return because backups only restore to the source AD.
C. Restore a volume from the backup into another available AD.
D. Increase the unavailable volume's VPU setting.
Key: C.

- A — **Incorrect:** Internet egress cannot revive inaccessible storage.
- B — **Incorrect:** Backup restore is not restricted to the original AD.
- C — **Correct:** Recovery can use a retained backup without access to its original source volume.
- D — **Incorrect:** Performance configuration is not an AD recovery strategy.
Sources: [backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm).

### V14 — Group consistency (Choose TWO)
An application uses a boot disk, a data disk and a transaction-log disk. It requires coordinated point-in-time storage recovery. Which TWO statements apply?
A. A volume group can contain boot and data volumes.
B. Only Object Storage objects can belong to a volume group.
C. Independent backups started at arbitrary times guarantee the same recovery point.
D. A volume group backup can provide a coordinated crash-consistent recovery point.
E. A crash-consistent backup always proves application-level transaction consistency.
Key: A,D.

- A — **Correct:** Both volume types can be members within the group's applicable limits.
- B — **Incorrect:** Volume groups contain block/boot volumes, not bucket objects.
- C — **Incorrect:** Separate schedules need not capture one coordinated state.
- D — **Correct:** The operation coordinates the member storage snapshots.
- E — **Incorrect:** Applications may require quiescing or application-aware procedures.
Sources: [groups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups.htm); [groupbackups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Volume_Group_Backups.htm).

### V15 — Group backup scheduling (Choose ONE)
An administrator needs each disk in a volume group to be backed up under a configurable common schedule. Which action is best?
A. Use a NAT gateway schedule for all volumes.
B. Assign different predefined policies to each member and assume synchronized snapshots.
C. Set identical VPU values on every member.
D. Assign a user-defined backup policy to the volume group; resolve conflicting member assignments first.
Key: D.

- A — **Incorrect:** NAT does not manage data-protection policies.
- B — **Incorrect:** Independent policies are not a coordinated group backup.
- C — **Incorrect:** A common performance value does not schedule snapshots.
- D — **Correct:** The group-specific scheduling rules allow group-level custom policy management.
Sources: [grouppolicies](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups_topic-Scheduled_Backups.htm); [groupcreate](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/create-volume-group.htm).

### V16 — Volume group limits (Choose ONE)
A design proposes 32 member volumes of 5 TB each in one public OCI volume group. Which statement is correct given the current documented group limits?
A. The design is permitted because each individual disk is less than 32 TB.
B. The design is permitted because only data volumes count toward total capacity.
C. The total exceeds the 128 TB combined limit even though the volume count is 32.
D. Only identical volume sizes prevent the group from being created.
Key: C.

- A — **Incorrect:** The per-volume limit does not override the combined group limit.
- B — **Incorrect:** Boot as well as data volumes count toward group size.
- C — **Correct:** Both limits apply: 32 members and 128 TB combined, including boot volumes.
- D — **Incorrect:** Volumes of different sizes can be grouped.
Sources: [groups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/volumegroups.htm).

### V17 — Member policy conflict (Choose ONE)
A volume already has an individual backup policy and must join a group that has a group backup policy. What should an administrator do?
A. Apply another individual policy so OCI chooses the newest one.
B. Delete the existing disk and all backups.
C. Remove the individual policy assignment before adding the volume to the policy-managed group.
D. Enable iSCSI; the group then ignores the conflict.
Key: C.

- A — **Incorrect:** Additional policy assignments do not resolve the group conflict.
- B — **Incorrect:** Removing an assignment does not require destroying the storage.
- C — **Correct:** The documented group creation flow prevents conflicting assignments.
- D — **Incorrect:** Attachment type does not govern backup policy assignment.
Sources: [groupcreate](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/create-volume-group.htm).

### V18 — Boot volume lifecycle (Choose TWO)
A VM is being permanently terminated, but its system disk must be retained for inspection or relaunch. Which TWO statements are correct?
A. Rely on the instance's local NVMe to survive termination.
B. A released private IP preserves the old OS filesystem.
C. A retained boot volume can be used to launch a compatible replacement or connected as a data disk for inspection.
D. Terminate with the boot-volume deletion option selected.
E. Confirm that the boot volume is preserved when terminating the instance.
Key: C,E.

- A — **Incorrect:** Local NVMe data does not survive instance termination.
- B — **Incorrect:** An address is not a storage resource.
- C — **Correct:** Boot volume persistence supports these recovery workflows.
- D — **Incorrect:** That destroys the disk rather than retaining it.
- E — **Correct:** A preserved boot volume remains a separate storage resource.
Sources: [terminate](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/terminatinginstance.htm); [bootbackup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm).

### V19 — Boot backup while running (Choose ONE)
An engineer needs a crash-consistent boot-volume backup while a VM is running. Which statement is correct?
A. The backup is automatically an application-aware database backup.
B. A boot volume backup can be taken while the instance is running.
C. A running VM must always be terminated before any boot backup.
D. Only cloning is supported for boot disks.
Key: B.

- A — **Incorrect:** Crash consistency and application transaction consistency are not the same.
- B — **Correct:** The block service supports online boot backups.
- C — **Incorrect:** Termination is not required for a crash-consistent backup.
- D — **Incorrect:** Boot disks also support managed backups.
Sources: [bootbackup](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm).

### V20 — Replica recovery (Choose ONE)
A remotely replicated block volume is needed for a DR exercise. Which workflow creates an attachable new volume from the replica?
A. Activate the replica in the destination location and attach the resulting volume as supported.
B. Attach the replica directly as a regular writable volume without activation.
C. Change the source disk from Balanced to Higher Performance.
D. Change the primary volume's compartment to the destination region.
Key: A.

- A — **Correct:** Activation materializes a new volume from the replica.
- B — **Incorrect:** A replica is not the attachable normal volume created by activation.
- C — **Incorrect:** Performance configuration does not activate the replica.
- D — **Incorrect:** A compartment move is not regional replication recovery.
Sources: [activate](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/create-activate-replica-bv-volume.htm); [overview](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm).

### V21 — Replication tradeoffs (Choose TWO)
A DR architecture needs an ongoing secondary-region copy plus historical recovery points for logical mistakes. Which TWO statements are correct?
A. Asynchronous replication guarantees no loss of unreplicated writes.
B. Keep an appropriate historical backup strategy alongside replication.
C. Activating a replica automatically makes all application components healthy.
D. Replication automatically creates unlimited independent historical snapshots.
E. Asynchronous volume replication supports ongoing regional DR copies.
Key: B,E.

- A — **Incorrect:** Asynchrony permits lag, so zero RPO is not automatic.
- B — **Correct:** A replica may propagate unwanted writes, while retained backups provide older recovery points.
- C — **Incorrect:** Storage activation is only one step in application recovery.
- D — **Incorrect:** The replication feature is not a replacement for historical backups.
- E — **Correct:** Replica data may lag the primary; evaluate actual recovery-point requirements.
Sources: [overview](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/overview.htm); [backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm); [activate](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/create-activate-replica-bv-volume.htm).

### V22 — Group replica activation (Choose ONE)
A multi-volume application is replicated as a group. To restore the coordinated synchronization point in the destination, which option is correct?
A. Enable Object Storage auto-tiering before activation.
B. Activate arbitrary member replicas from unrelated times.
C. Activate the volume group replica together.
D. Attach source volumes across regions directly.
Key: C.

- A — **Incorrect:** Object tiering does not coordinate group replica recovery.
- B — **Incorrect:** This risks inconsistent recovery points.
- C — **Correct:** Group activation preserves the coordinated synchronization point.
- D — **Incorrect:** A normal volume attachment does not span regions.
Sources: [groupactivate](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/create-activate-replica-bv-volume-group.htm).

### V23 — Performance vs capacity (Choose ONE)
A benchmark on an adequately sized data disk reports volume I/O throttling. What should be assessed before changing the architecture?
A. Only the block backup retention period.
B. The disk's selected performance level, IOPS/throughput limits, attachment and compute shape constraints.
C. Only whether the VCN has an internet gateway.
D. Only the free space shown by df.
Key: B.

- A — **Incorrect:** Retention is independent of runtime I/O performance.
- B — **Correct:** The actual bottleneck determines the useful performance change.
- C — **Incorrect:** Public internet routes do not resolve storage performance throttling.
- D — **Incorrect:** Free capacity alone does not diagnose I/O throttling.
Sources: [performance](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumeperformance.htm); [changeperf](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/changingvolumeperformance.htm).

### V24 — Performance tiers (Choose TWO)
An application uses cost-sensitive, large sequential disk I/O and does not require high random IOPS. Which TWO statements are appropriate for choosing volume performance?
A. Select the highest VPU setting regardless of measured workload or cost.
B. Lower Cost can be suitable if measured throughput and IOPS needs fit its limits.
C. Validate volume size, attachment and compute limits against actual performance needs.
D. Choosing 0 VPUs/GB necessarily maximizes IOPS for every application.
E. Increasing the filesystem's free capacity automatically changes its provisioned VPU setting.
Key: B,C.

- A — **Incorrect:** Unnecessary performance can increase cost.
- B — **Correct:** The workload's I/O characteristics and cost target support evaluating this tier.
- C — **Correct:** Nominal tier alone is insufficient to predict end-to-end performance.
- D — **Incorrect:** Lower Cost is not a universal performance maximum.
- E — **Incorrect:** Logical capacity and provisioned performance are separate.
Sources: [performance](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumeperformance.htm).

### V25 — Dynamic performance scaling (Choose ONE)
A disk has occasional peak I/O demand and long quiet periods. The team wants OCI to adjust the attached volume's performance within configured bounds. Which feature meets the requirement?
A. Performance-based autotuning with an appropriate baseline and maximum.
B. Set a volume group backup schedule.
C. Detached-volume autotuning alone.
D. Increase the retention period of an incremental backup.
Key: A.

- A — **Correct:** The service responds to monitored volume demand within the specified range.
- B — **Incorrect:** Backup schedules trigger snapshots, not runtime performance adjustment.
- C — **Incorrect:** This feature responds to attachment state rather than attached workload demand.
- D — **Incorrect:** Backup retention does not scale live disk performance.
Sources: [autotune](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/perf-based.htm).

### V26 — Detached cost optimization (Choose ONE)
A high-performance volume is often detached for weeks. The administrator wants lower performance charges while unused, and restoration of its normal setting when reattached. Which feature fits?
A. Convert the volume's backup policy to manual backup only.
B. Enable replication to a second region.
C. Delete the volume whenever it is detached.
D. Enable detached-volume autotuning.
Key: D.

- A — **Incorrect:** Backup scheduling is independent of detached performance.
- B — **Incorrect:** A replica adds a recovery copy rather than tuning a detached disk's performance.
- C — **Incorrect:** This risks data loss and is not a reversible tuning feature.
- D — **Correct:** After the documented timing conditions, effective detached performance is reduced and returns to the default when reattached.
Sources: [detached](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/detached-perf.htm).

## Linux guest storage troubleshooting (supplemental)

### V27 — Filesystem vs directory usage (Linux supplemental) (Choose TWO)
A mounted OCI data disk reports low free space. The administrator needs the space available on the filesystem and the disk usage of a particular log directory. Which TWO commands provide those distinct views?
A. du -sh /data/logs
B. ip addr
C. free -h
D. df -h /data
E. ls -l /data
Key: A,D.

- A — **Correct:** Summarizes disk use attributed to the directory tree.
- B — **Incorrect:** Reports network interfaces and addresses.
- C — **Incorrect:** Reports memory, not mounted filesystem capacity.
- D — **Correct:** Reports capacity and usage of the filesystem containing /data.
- E — **Incorrect:** Lists entries but does not provide total filesystem availability.
Sources: [gnu](https://gnu.org/software/coreutils/manual/coreutils.pdf).

### V28 — Deleted but open file (Linux supplemental) (Choose ONE)
On the same mounted filesystem, df reports much more usage than a privileged du scan. A removed application log remained open in a running process. What is the likely explanation?
A. Deleting the filename necessarily frees every occupied block immediately.
B. Increasing VPUs/GB releases the held blocks.
C. du includes deleted files but df omits them.
D. The unlinked file's allocated blocks remain in use until the open references are released.
Key: D.

- A — **Incorrect:** Open references may keep the file's storage alive.
- B — **Incorrect:** OCI performance settings do not close guest file references.
- C — **Incorrect:** This reverses the relevant accounting behavior.
- D — **Correct:** df accounts for allocated filesystem space while a directory walk cannot find the removed entry.
Sources: [gnu](https://gnu.org/software/coreutils/manual/coreutils.pdf); [lsof](https://man7.org/linux/man-pages/man8/lsof.8.html).

### V29 — Inode exhaustion (Linux supplemental) (Choose ONE)
A mounted Linux filesystem returns 'No space left on device' when creating a tiny file, but df -h shows free data capacity. Which command tests whether the filesystem has exhausted its inodes?
A. df -i
B. du -sh /data
C. lsblk
D. free -h
Key: A.

- A — **Correct:** On GNU/Linux this reports inode utilization instead of data-block utilization.
- B — **Incorrect:** This reports directory storage use, not remaining inodes.
- C — **Incorrect:** This lists block devices; it does not report free inodes.
- D — **Incorrect:** This measures memory, not filesystem inodes.
Sources: [gnu](https://gnu.org/software/coreutils/manual/coreutils.pdf).

### V30 — Guest vs cloud capacity (Linux supplemental) (Choose ONE)
The OCI volume was expanded from 100 GB to 200 GB. lsblk now shows the larger device, but df -h still shows the previous filesystem size. What is the best next step?
A. Verify the guest storage layout, then extend the applicable partition/logical volume and filesystem using the supported procedure.
B. Switch the VCN's default route to an internet gateway.
C. Recreate the existing filesystem immediately without migration or backup.
D. Change the volume from Balanced to Higher Performance.
Key: A.

- A — **Correct:** The device can be larger than the filesystem living on it.
- B — **Incorrect:** Routing cannot change filesystem capacity.
- C — **Incorrect:** Destructive formatting is unnecessary and can erase the data.
- D — **Incorrect:** This will not grow guest filesystem structures.
Sources: [resize](https://docs.oracle.com/en-us/iaas/Content/Block/Tasks/update-online-resize-block-boot-volume.htm); [gnu](https://gnu.org/software/coreutils/manual/coreutils.pdf).

