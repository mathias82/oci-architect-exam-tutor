# How I passed OCI Architect Associate using an AI tutor I built

I failed the OCI Architect Associate exam before I passed it. On one attempt I scored 44%. The most uncomfortable part of studying was getting an answer right and still being unsure whether I could explain it.

I built an open-source tutor for Claude and GitHub Copilot to change the way I practised. My rule was simple. If I could remember the answer letter, I needed a different scenario.

## One private subnet, two destinations

A VM has no public IP. It reads objects from OCI Object Storage in its own region and downloads updates from a vendor's public website. The storage traffic must stay on the Oracle network. Which two routes would you configure?

Try answering before opening the explanation.

<details>
<summary>Compare your reasoning</summary>

Use a service gateway for the supported regional Object Storage service destination and a NAT gateway for outbound internet traffic to the vendor. A public internet gateway alone cannot give the private VM a public address. A local peering gateway connects networks and does not provide internet access.

Now change just one fact. The vendor publishes its updates to the same regional Object Storage service. If the VM has no other internet dependencies, what route can you remove? The vendor no longer needs the NAT path. Still check permissions, DNS and egress rules before removing it.

</details>

## The question I ask after grading

> Change one constraint so that an option I rejected becomes the best answer. Let me answer before explaining what changed.

I use the same technique for volume backups versus replicas. A replica can help when a region fails. If an application overwrites good data and the change replicates, I need a recovery point from before the mistake. Those are two different tests of a recovery plan.

## Try a short practice session

[Open the tutor in Claude](https://claude.ai/plugins/id/c26c18d1-dd96-4d8a-af10-27798cbdf806%40anthropic-plugin-directory) and choose **Try in chat** after adding it. Paste this prompt.

> Use OCI Architect Associate Exam Tutor. Ask five Medium networking questions, one at a time. Focus on routing and gateways. Explain every option after I answer and finish with one concept to review.

The [source and installation guide](https://github.com/mathias82/oci-architect-exam-tutor) include the practice bank. These are independent exercises. I use [Oracle documentation](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/servicegateway.htm) to check service behavior and keep practice scores separate from the real exam.

If you try the exercise, which change to the scenario made you reconsider your answer?
