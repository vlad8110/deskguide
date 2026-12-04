# DeskGuide user manual

Team 4 · CMSC 495 Unit 8 · Hosted Open Guide release `27d30f7`

## Customer questions and support requests

### Sign in

Open [DeskGuide on Render](https://deskguide.onrender.com/) and sign in with the demo account supplied by the team. The team shares the demo password separately. On a local installation, open your local DeskGuide address and use the password you chose during setup. Check the role shown below **Welcome**. If you are testing both roles, keep them in separate browser profiles or use a regular window for one role and a private window for the other. Use fictional questions and request details throughout.

### Ask a question and read the source

1. In **Ask a question**, enter a question of up to 1,000 characters and select **Ask**. DeskGuide treats line breaks as spaces. Select **Clear** to start over. For the live demo, try “How do I set up the Campus VPN profile?”
2. When DeskGuide shows an answer, select the guide and section under **Sources**. The approved excerpt opens on the page. For the VPN example, the source is *VPN Setup Guide: Installing the client*, DOC-003, section s2, version 3. Select **Close source** to return to the answer.
3. To rate a result, use **Was this helpful?** when shown. Select **Helpful** or **Not helpful**, add an optional comment of up to 500 characters, and select **Send feedback**. An optional reason appears for **Not helpful**.

If DeskGuide cannot verify an answer, it can offer **Contact support about this**. For example, “Which printer driver should I install?” shows that option. It carries the question into an empty support form. If you already have a draft, DeskGuide keeps your text and tells you the question was not added.

![The Campus VPN answer with its source excerpt open.](user-manual-images/customer-vpn-source.jpg)

*Live Render, December 3, `27d30f7`. Open the VPN Setup Guide under Sources to read the excerpt.*

### Send a support request

1. Go to **Contact support**. Describe the issue in **What do you need help with?** using up to 1,000 characters. Add more context in the optional second field, which allows up to 2,000 characters.
2. Select **Review request** and read the preview. Select **Edit** to correct the text, then review it again.
3. Check **I agree to share this with DeskGuide support** and select **Send to support**. Wait for the saved confirmation and record the eight-character reference. The same eight characters appear as **Reference** in the confirmation, **Request** in your list, and **Ref** in the agent queue.

A saved request is waiting for staff. An agent has not read it yet, and DeskGuide cannot promise a response time. Select **Send another request** to start a new form. Use **Contact support** directly when local AI is unconfigured or unavailable.

If a temporary failure offers **Try again**, use it when the service is available. If DeskGuide shows **Check status**, select it to confirm whether the original submission was saved before sending anything again.

If DeskGuide gives a retry time, wait for the interval shown before trying again. A blue-gray status message indicates progress or information, green confirms success, and red signals a problem to address. Read the message for the next step.

![The customer’s support request preview with the consent checkbox and Send to support button.](user-manual-images/customer-request-review.png)

*Local rehearsal, d35e227. Review the request and consent before sending. Fictional data and simulated provider.*

## Customer conversations and replies

### Find your request

Under **Your support requests**, select **Refresh** to retrieve the current list. Match the reference from the save confirmation and select **Open** next to the request. **What you sent** shows the original request and optional note. **Conversation** shows your replies and messages from support. Select **Reload** to refresh the open request or **Back to your requests** to return to the list.

### Read the status

- **Waiting for an agent** means the request is queued.
- **An agent has picked this up** means it has been claimed.
- **Support is reviewing** means the assigned agent is reviewing it.
- **Support is waiting for your reply** means you can answer the agent from the conversation.
- **Resolved** means the request is closed to replies. You can view the conversation for up to 30 days after resolution.

### Review and send a reply

1. Open a request that is waiting for your reply. Read the agent's message.
2. Enter a response of up to 2,000 characters in **Your reply**. Select **Review reply** and check the preview. Use **Edit** if you need to make a change.
3. Select **Send reply**. Wait for the saved confirmation and check that your reply appears in **Conversation**. The request returns to review after the reply is saved. The confirmation says support has not read the reply yet and gives no promised response time.

If DeskGuide displays **Check status**, find out whether the original reply was saved before trying to send again. If a reply becomes stale, use **Reload** to read the latest conversation before reviewing it again. If the request is no longer waiting for your reply, check the latest status. Select **Sign out** when you finish.

![A saved customer reply in Conversation with the request back in review.](user-manual-images/customer-reply-saved.png)

*Local rehearsal, d35e227. The saved reply appears in Conversation. Fictional data and simulated provider.*

## Agent queue and request handling

### Find and claim work

1. Sign in with an agent account and open **Support queue**. Use the filter to show your requests and unassigned work together, or narrow to **Unassigned**, **Assigned to me**, **In review**, **Waiting for the customer**, or **Resolved**.
2. Use **Refresh** to update the queue. Select **Load more** when it appears. Select **Claim** on an unassigned item to assign it to yourself and open its details. Select **Open** on a request already assigned to you.
3. Review **Customer request** and **Conversation**, then select **Start review** on an assigned request.

### Ask the customer for details

In review, enter a question of up to 2,000 characters in **Ask the customer for information (they will see this)** and select **Send question to customer**. This changes the request to **Waiting for the customer**. When the customer replies, the request returns to **In review**. Use **Reload** or refresh the queue to see the reply. If you need to continue before the customer replies, use **Resume review**. That removes the waiting state.

![The agent’s In review screen with the customer question, resolution, and release controls.](user-manual-images/agent-in-review.png)

*Local rehearsal, d35e227. The In review view shows the controls for asking, resolving, and releasing. Fictional data and simulated provider.*

### Resolve or release the request

- **Resolve.** While reviewing the request, enter a note of up to 2,000 characters in **Internal resolution note (the customer will not see this)** and select **Resolve (cannot be reopened)**. This closes the request. The customer sees the resolved status and their conversation with support. The resolved request is available to the customer and agent for up to 30 days.
- **Release.** Enter a reason of up to 500 characters in **Release reason** and select **Release to the queue**. The reason is internal and is not stored with the request. The request becomes unassigned so another agent can claim it. Release is available for requests in **Assigned to you**, **In review**, or **Waiting for the customer**.

If a claim or update conflicts with another action, read the refreshed queue or request before retrying. If a temporary queue failure offers **Try again**, use it to refresh the results. If request actions are locked because the latest state could not load, choose **Reload**. Use **Back to the queue** to return to the list while keeping ownership of the request. Select **Sign out** when you finish.

![The resolved request in the agent view, including the fictional internal resolution note.](user-manual-images/agent-resolved.png)

*Local rehearsal, d35e227. The resolved request still shows its conversation and internal note to the assigned agent. Fictional data and simulated provider.*
