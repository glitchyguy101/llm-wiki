## OSI Model (Open System Interaction)

The **OSI (Open System Interconnection) model** is a conceptual framework developed by the International Organization for Standardization (ISO) in 1984. It standardizes how different computer systems communicate over a network by breaking the process down into seven distinct, manageable  layers.

When data is sent, it travels down the stack from the sender's application layer to the physical layer. When it is received, it moves back up the stack to the recipient's application.

![[Pasted image 20260708231927.png]]

**Layer 7. Application:** This is the only layer that interacts directly with the software application you are using. It handles protocols that allow user-facing software to send and receive information.

**Layer 6. Presentation:** think of this as the network's translator. It ensures that data sent from the application layer of one system can be read by the application layer of another.

**Layer 5. Session:** This layer handles the "Handshake" that opens, maintains, and closes communication channels between two devices.

**Layer 4. Transport:** The transport layer takes the data from the upper layers and break it into smaller chunks called segments. It manages end-to-end communication controls.

**Layer 3. Network:** The Network layer is responsible for facilitating data transfer between two different networks. If devices are on the same local network, this layer is practically bypassed.

**Layer 2. Data link:** While the network layer handles routing between separate networks, the data link layer establishes communication between devices on the same physical network.

**Layer 1. Physical:** This layer encompasses the actual physical equipment involved in data transfer. It deals with the mechanical and electrical specification of the transmission medium.
