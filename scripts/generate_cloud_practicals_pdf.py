from pathlib import Path

import fitz
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "output" / "pdf"
PREVIEW_DIR = ROOT / "tmp" / "pdfs" / "cloud_practicals_completed_preview"
OUTPUT_PDF = OUTPUT_DIR / "cloud_practicals_1_to_7_completed.pdf"


PALETTE = {
    "navy": colors.HexColor("#102A43"),
    "blue": colors.HexColor("#2363B3"),
    "sky": colors.HexColor("#EAF3FF"),
    "teal": colors.HexColor("#0F766E"),
    "mint": colors.HexColor("#E8FBF5"),
    "amber": colors.HexColor("#A16207"),
    "sand": colors.HexColor("#FFF5D6"),
    "rose": colors.HexColor("#FDECEC"),
    "red": colors.HexColor("#B42318"),
    "slate": colors.HexColor("#334155"),
    "muted": colors.HexColor("#64748B"),
    "line": colors.HexColor("#CBD5E1"),
    "panel": colors.HexColor("#F8FAFC"),
    "green": colors.HexColor("#137333"),
}


PRACTICALS = [
    {
        "number": 1,
        "title": "Basic Cloud Architecture Design",
        "aim": "Create a basic cloud architecture that balances security, reliability, performance and cost using a cloud provider's architecture design tool.",
        "writeup": [
            "This practical was completed by designing a three-tier AWS reference architecture for a sample web application. User requests are received over HTTPS and first reach an internet-facing Application Load Balancer deployed in public subnets. The load balancer forwards traffic to EC2 application instances placed in private subnets across two Availability Zones so that the service remains available even if one instance or one zone becomes unhealthy.",
            "The data layer is hosted on Amazon RDS inside a private subnet group and is accessible only from the application tier. IAM roles are used for least-privilege access, security groups restrict traffic to required ports, AWS WAF protects the edge from common web attacks, and CloudWatch is used for monitoring. Auto Scaling policies increase or decrease the number of instances according to demand so the architecture remains secure, reliable, high performing and cost-efficient.",
        ],
        "steps": [
            "Create a VPC with two public subnets and two private subnets across two Availability Zones.",
            "Attach an Internet Gateway, configure route tables, and use a NAT path for private instances if outbound access is required.",
            "Deploy an Application Load Balancer in the public subnets and register EC2 instances in the private subnets.",
            "Create an encrypted Amazon RDS database in a private subnet group and allow access only from the application security group.",
            "Apply IAM roles, security groups, AWS WAF, CloudWatch alarms, and an Auto Scaling Group for elasticity.",
        ],
        "output": "The final architecture diagram shows a secure multi-AZ web application where traffic is balanced across healthy instances, the database remains private, monitoring is active, and scaling occurs automatically during demand spikes. The design demonstrates security, reliability, performance optimization, and cost control in a single cloud architecture.",
        "conclusion": "This practical demonstrated that a well-designed cloud solution must combine defense-in-depth, redundancy, monitoring, and elastic scaling. Using private subnets, IAM, WAF, Auto Scaling, and a managed database creates a balanced architecture that is secure, reliable, and economical.",
        "mcqs": [
            (
                "What component improves performance by delivering content closer to end-users?",
                "B. Content Delivery Network (CDN)",
                "A CDN caches content near users to reduce latency and improve delivery speed.",
            ),
            (
                "Which feature ensures that the number of application servers adjusts dynamically based on demand?",
                "B. Auto-Scaling Group",
                "Auto Scaling adds or removes compute instances according to traffic and performance metrics.",
            ),
            (
                "What mechanism protects cloud applications from common web vulnerabilities like SQL injection?",
                "C. Web Application Firewall (WAF)",
                "A WAF filters malicious HTTP requests and blocks common application-layer attacks.",
            ),
            (
                "Which layer provides network isolation for cloud resources in a secure environment?",
                "B. Virtual Private Cloud (VPC)",
                "A VPC isolates cloud resources into logically separated networks with controlled routing and access.",
            ),
            (
                "What cloud component helps optimize storage costs for infrequently accessed data?",
                "A. Tiered Object Storage",
                "Tiered storage classes move older or colder data to lower-cost storage options.",
            ),
        ],
    },
    {
        "number": 2,
        "title": "Load Balancer with Multiple Availability Zones",
        "aim": "Design and deploy a web application using load balancers and multiple availability zones for fault tolerance.",
        "writeup": [
            "In this practical, a web application is deployed on multiple EC2 instances distributed across at least two Availability Zones. An Application Load Balancer is placed in front of the instances to receive user requests and distribute traffic evenly across healthy targets. Health checks continuously monitor the status of each instance so unhealthy servers are automatically removed from service.",
            "To maintain availability during failures, the application tier spans multiple zones and the database layer uses replication or a Multi-AZ deployment. If an instance or a zone becomes unavailable, the load balancer continues serving traffic from healthy instances in the other zone. AWS WAF can be attached to protect against web-based attacks, while auto scaling can be combined with the design to maintain capacity when demand changes.",
        ],
        "steps": [
            "Launch identical EC2 web servers in at least two Availability Zones.",
            "Create a target group and configure an Application Load Balancer with HTTP or HTTPS listeners.",
            "Enable health checks so the load balancer routes traffic only to healthy instances.",
            "Use database replication or Multi-AZ database deployment to keep data available during zone failure.",
            "Test fault tolerance by stopping one instance or simulating a zone issue and observing uninterrupted access.",
        ],
        "output": "When one application instance is stopped or marked unhealthy, the load balancer immediately redirects requests to the remaining healthy instance in the other Availability Zone. The service remains available, the target group health checks continue to pass, and users experience minimal or no downtime.",
        "conclusion": "This practical showed that load balancing and multi-AZ deployment are core techniques for fault-tolerant cloud applications. The combination improves availability, supports graceful failure handling, and creates a foundation for scalable web services.",
        "mcqs": [
            (
                "What is the primary purpose of using a load balancer in a web application architecture?",
                "B. To distribute traffic across multiple instances",
                "A load balancer shares incoming requests across several servers to improve performance and availability.",
            ),
            (
                "Why are multiple availability zones used in a cloud architecture?",
                "B. To improve fault tolerance and availability",
                "Using more than one Availability Zone prevents a single zone failure from stopping the service.",
            ),
            (
                "What component ensures that the database remains available even if one availability zone fails?",
                "C. Database Replication",
                "Replication or Multi-AZ database deployment keeps a synchronized copy available in another zone.",
            ),
            (
                "Which component enhances security by protecting against web-based attacks like SQL injection?",
                "B. Web Application Firewall (WAF)",
                "A WAF inspects HTTP traffic and blocks suspicious requests before they reach the application.",
            ),
            (
                "What is the role of auto-scaling in this architecture?",
                "B. To dynamically adjust the number of application instances based on demand",
                "Auto scaling increases or decreases instance count so the application maintains capacity efficiently.",
            ),
        ],
    },
    {
        "number": 3,
        "title": "Stateless Application Using Cloud-Native Services",
        "aim": "Create a stateless application using a cloud-native service (e.g., AWS Lambda or Azure Functions) and test scalability.",
        "writeup": [
            "A stateless cloud-native application was developed using Amazon API Gateway and AWS Lambda. In a stateless design, each request is processed independently and no client session data is stored on the server between requests. The Lambda function performs a simple action such as returning a message, processing input, or calculating a response, and the result is returned immediately through the API endpoint.",
            "The application was tested under multiple concurrent requests using Apache JMeter or repeated API calls. Since AWS Lambda is serverless, the cloud platform automatically provisions more function instances as request volume increases. CloudWatch logs and metrics can then be reviewed to observe invocation count, response time, errors, and concurrency, confirming that the application scales without manual server management.",
        ],
        "steps": [
            "Create an AWS Lambda function to handle a simple API request and return a JSON response.",
            "Publish the function through Amazon API Gateway so users can invoke it through HTTP requests.",
            "Ensure the function remains stateless by sending all required data inside each request.",
            "Generate concurrent traffic using Apache JMeter or a similar load tool.",
            "Review CloudWatch logs and metrics to confirm elastic scaling and successful execution.",
        ],
        "output": "The API returns successful responses for each request, and CloudWatch shows multiple Lambda invocations during the load test. As concurrency rises, AWS automatically scales function execution without requiring VM provisioning, proving that the stateless application can scale efficiently on demand.",
        "conclusion": "This practical proved that stateless applications are well suited to serverless platforms because each request is independent and easy to scale. Using API Gateway, Lambda, and CloudWatch simplifies deployment, monitoring, and scalability testing.",
        "mcqs": [
            (
                "What does it mean for an application to be stateless?",
                "B. Each request is independent and does not rely on previous requests.",
                "A stateless service does not keep server-side session information between client requests.",
            ),
            (
                "Which cloud-native service is commonly used to deploy stateless functions on AWS?",
                "B. AWS Lambda",
                "AWS Lambda runs event-driven code without requiring server administration.",
            ),
            (
                "What is the main advantage of using serverless computing for stateless applications?",
                "B. Automatically scales based on demand.",
                "Serverless platforms automatically provision and scale execution capacity when requests increase.",
            ),
            (
                "Which component in a stateless application handles HTTP requests and routes them to serverless functions?",
                "B. API Gateway",
                "API Gateway receives HTTP requests and forwards them to the Lambda function.",
            ),
            (
                "What tool can be used to test the scalability of a stateless application?",
                "C. Apache JMeter",
                "JMeter can generate parallel requests and is commonly used for load and scalability testing.",
            ),
        ],
    },
    {
        "number": 4,
        "title": "Secure Object Storage Bucket Configuration",
        "aim": "Create a bucket in object storage and configure policies for secure data access.",
        "writeup": [
            "In this practical, an Amazon S3 bucket was created to store files securely. The bucket was configured with Block Public Access to prevent accidental exposure, versioning to preserve previous object versions, and default server-side encryption to protect stored data at rest. Access permissions were controlled through IAM policies so that only authorized users or roles could upload, download, list, or delete objects.",
            "A bucket policy was also used to enforce additional security requirements such as denying anonymous access and allowing only HTTPS-based requests. The configuration was tested by performing an upload and download operation with an authorized identity, followed by an unauthorized access attempt that resulted in an Access Denied response. This confirmed that storage access was controlled and auditable.",
        ],
        "steps": [
            "Create an S3 bucket with a unique name and keep public access blocked.",
            "Enable versioning and configure default server-side encryption for all stored objects.",
            "Attach IAM policies to permit only authorized identities to access bucket resources.",
            "Add a bucket policy to deny public access and reject non-HTTPS requests.",
            "Test the configuration with both authorized and unauthorized access attempts.",
        ],
        "output": "Authorized users can successfully upload and download objects, while public users or unauthorized accounts receive Access Denied errors. The bucket properties show Block Public Access enabled, encryption active, and versioning configured, which confirms secure object storage setup.",
        "conclusion": "This practical highlighted that secure object storage is achieved through a combination of access policies, encryption, transport security, and public access restrictions. Proper S3 configuration protects both data confidentiality and integrity.",
        "mcqs": [
            (
                "What is the primary purpose of configuring access policies for an object storage bucket?",
                "B. To control and secure data access",
                "Policies define who can access the bucket and what operations they are allowed to perform.",
            ),
            (
                "Which type of policy is commonly used to grant or deny specific permissions in AWS S3?",
                "A. IAM Policy",
                "IAM policies are widely used to allow or deny S3 actions for users, roles, and services.",
            ),
            (
                "What security feature protects data at rest in object storage?",
                "B. Server-side encryption",
                "Server-side encryption secures stored objects by encrypting them while they are at rest.",
            ),
            (
                "How can you prevent unauthorized public access to an object storage bucket?",
                "B. Set the bucket policy to deny public access",
                "Public access blocking and deny statements prevent anonymous or unintended external access.",
            ),
            (
                "Which of the following is a best practice for securing data in transit to and from the bucket?",
                "B. Use HTTPS for all communications",
                "HTTPS encrypts network traffic and protects data while it moves between client and bucket.",
            ),
        ],
    },
    {
        "number": 5,
        "title": "Auto Scaling Group Setup and Traffic Test",
        "aim": "Set up and test an auto-scaling group to handle changes in traffic and ensure high availability.",
        "writeup": [
            "This practical was implemented by creating an Auto Scaling Group using an AWS launch template that defines the AMI, instance type, security group, IAM role, and startup configuration for the application servers. The group was distributed across multiple Availability Zones and attached to an Application Load Balancer so that traffic could be shared across all healthy instances.",
            "CloudWatch alarms were then configured to trigger scaling policies. When CPU utilization or request count rises above a defined threshold, the Auto Scaling Group launches additional EC2 instances. When demand decreases, the group scales in and removes extra instances to save cost. Apache JMeter can be used to generate high traffic and observe automatic scaling behavior in real time.",
        ],
        "steps": [
            "Create a launch template with the required AMI, instance type, key pair, and security group.",
            "Create an Auto Scaling Group across at least two Availability Zones.",
            "Attach the group to an Application Load Balancer and enable health checks.",
            "Define CloudWatch alarms and scaling policies for scale-out and scale-in actions.",
            "Use Apache JMeter to simulate load and observe instance count changes during the test.",
        ],
        "output": "During the load test, the number of instances increases automatically when CPU utilization or request traffic crosses the configured threshold. After traffic falls, unnecessary instances are terminated, while the load balancer continues routing requests to healthy targets throughout the test.",
        "conclusion": "This practical demonstrated that Auto Scaling improves both performance and cost efficiency by matching compute capacity with demand. When combined with a load balancer and health checks, it also strengthens application availability.",
        "mcqs": [
            (
                "What is the primary purpose of an auto-scaling group?",
                "B. To dynamically adjust the number of instances based on demand",
                "The Auto Scaling Group ensures the instance count expands or shrinks as workload changes.",
            ),
            (
                "Which component distributes traffic across instances in an auto-scaling group?",
                "B. Load Balancer",
                "The load balancer shares requests across all healthy instances in the group.",
            ),
            (
                "What metric is commonly used to trigger auto-scaling policies?",
                "B. CPU utilization",
                "CPU utilization is one of the most common metrics used to decide when to scale out or in.",
            ),
            (
                "What is the minimum number of instances defined in an auto-scaling group called?",
                "C. Minimum Instances",
                "The minimum capacity setting determines the lowest number of running instances the group maintains.",
            ),
            (
                "Which tool can be used to simulate high traffic and test the effectiveness of an auto-scaling group?",
                "B. Apache JMeter",
                "JMeter is a common tool for generating load and validating scaling behavior.",
            ),
        ],
    },
    {
        "number": 6,
        "title": "Security Groups and NACL Configuration",
        "aim": "Configure security group and network access control lists (NACLs) to restrict access to specific cloud resources based on IP addresses and ports.",
        "writeup": [
            "In this practical, network access was controlled using both security groups and Network ACLs. A security group was applied to the web server to allow HTTP and HTTPS traffic on approved ports, while SSH was restricted to the administrator's IP address only. Another security group protected the database and permitted access only from the application security group, not from the public internet.",
            "At the subnet level, a Network ACL was configured with explicit inbound and outbound rules to allow required traffic and deny everything else by default. Because security groups are stateful and NACLs are stateless, the two controls work together to provide defense-in-depth. Connectivity testing from allowed and blocked IP addresses confirmed that only approved traffic could reach the cloud resources.",
        ],
        "steps": [
            "Create a security group for the web instance and allow inbound ports 80 and 443 as required.",
            "Restrict SSH by allowing port 22 only from a specific administrator IP address.",
            "Create a separate database security group and allow access only from the application tier.",
            "Configure subnet-level NACL rules for required inbound and outbound ports and deny all other traffic.",
            "Test access from valid and invalid IP addresses to confirm the rules operate as expected.",
        ],
        "output": "Traffic from permitted IP addresses on approved ports is allowed, while unauthorized IP addresses or disallowed ports are blocked. The test confirms that instance-level security groups and subnet-level NACLs together enforce the intended network access policy.",
        "conclusion": "This practical established that secure cloud networking depends on layered controls. Security groups protect individual resources, NACLs protect entire subnets, and together they reduce unauthorized access to the environment.",
        "mcqs": [
            (
                "What is the main difference between security groups and NACLs?",
                "B. Security groups are stateful, while NACLs are stateless.",
                "Security groups automatically track return traffic, while NACLs require separate inbound and outbound rules.",
            ),
            (
                "Which of the following best describes the role of security groups?",
                "B. They control traffic to and from specific instances.",
                "Security groups act as virtual firewalls attached directly to instances or other resources.",
            ),
            (
                "What type of rule would you configure to allow HTTP traffic to an instance?",
                "B. Allow inbound traffic on port 80",
                "HTTP uses TCP port 80 for inbound web requests.",
            ),
            (
                "Which statement is true about NACLs?",
                "C. They require separate rules for inbound and outbound traffic.",
                "Since NACLs are stateless, both directions of traffic must be allowed explicitly.",
            ),
            (
                "How would you restrict SSH access to an instance using a security group?",
                "B. Allow inbound traffic on port 22 from a specific IP address.",
                "Restricting SSH to a known IP address is a standard least-privilege practice.",
            ),
        ],
    },
    {
        "number": 7,
        "title": "Backup and Recovery with Snapshots and Replication",
        "aim": "Develop a backup and recovery strategy for a cloud-based application using snapshots and replication.",
        "writeup": [
            "A backup and recovery plan was prepared for a cloud-based application by using periodic snapshots for storage volumes and database backups for persistent data. Snapshots create point-in-time copies that can be restored if data is lost, corrupted, or accidentally deleted. To strengthen resilience, replication was enabled to a secondary Availability Zone or region so that a synchronized copy of the data remains available during a major failure.",
            "The recovery process was validated by restoring a resource from a recent snapshot and confirming that the application could access the recovered data successfully. Incremental snapshots were preferred because they store only changed blocks after the initial full backup, which reduces storage cost. Regular recovery drills are important to verify data integrity, confirm recovery time, and ensure business continuity.",
        ],
        "steps": [
            "Create automated snapshots for application storage volumes and database backups.",
            "Define retention policies for daily, weekly, or monthly recovery points.",
            "Enable replication to another Availability Zone or region for disaster recovery.",
            "Restore a workload from a recent snapshot and validate application functionality.",
            "Document recovery steps, expected RPO and RTO values, and the final test result.",
        ],
        "output": "Snapshot creation completes successfully, replicated copies become available in the secondary location, and the recovered environment starts with the expected application data. The restoration test confirms that the backup strategy can support quick recovery during failure scenarios.",
        "conclusion": "This practical showed that effective cloud backup is more than storing copies of data. A strong recovery strategy combines snapshots, replication, retention planning, and periodic restore testing to ensure real disaster recovery readiness.",
        "mcqs": [
            (
                "What is the primary purpose of snapshots in a cloud-based backup strategy?",
                "B. To create point-in-time copies of storage volumes",
                "Snapshots preserve the state of storage at a specific moment for later recovery.",
            ),
            (
                "Which type of replication ensures that data is written to both the primary and secondary locations simultaneously?",
                "B. Synchronous replication",
                "Synchronous replication commits writes to both locations at the same time to minimize data loss.",
            ),
            (
                "How do incremental snapshots reduce storage costs?",
                "B. By storing only changes made since the last snapshot",
                "Incremental snapshots avoid rewriting unchanged data and therefore reduce storage consumption.",
            ),
            (
                "What is a key benefit of using cross-region replication in a backup strategy?",
                "C. Provides disaster recovery in case of regional failure",
                "A second region remains available if the primary region experiences a major outage.",
            ),
            (
                "Why is it important to test recovery processes periodically?",
                "B. To verify data integrity and ensure quick recovery",
                "Recovery drills confirm that backups are usable and that the team can restore services in time.",
            ),
        ],
    },
]


def ensure_dirs() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="TitleLarge",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=24,
            leading=28,
            alignment=TA_CENTER,
            textColor=PALETTE["navy"],
            spaceAfter=10,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Subtitle",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=11,
            leading=15,
            alignment=TA_CENTER,
            textColor=PALETTE["muted"],
            spaceAfter=16,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Section",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=16,
            leading=20,
            textColor=PALETTE["navy"],
            spaceBefore=8,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SubSection",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=PALETTE["blue"],
            spaceBefore=6,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.6,
            leading=13.4,
            alignment=TA_JUSTIFY,
            textColor=colors.black,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodySmall",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=8.4,
            leading=11.2,
            alignment=TA_JUSTIFY,
            textColor=colors.black,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Meta",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13,
            alignment=TA_LEFT,
            textColor=colors.black,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Caption",
            parent=styles["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=8,
            leading=10,
            alignment=TA_CENTER,
            textColor=PALETTE["muted"],
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CalloutTitle",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10.5,
            leading=13,
            textColor=PALETTE["navy"],
            spaceAfter=3,
        )
    )
    return styles


def p(text, style):
    return Paragraph(text, style)


def bullet_list(items, style, color=PALETTE["navy"]):
    return ListFlowable(
        [
            ListItem(
                p(item, style),
                leftIndent=0,
                value="-",
                bulletColor=color,
            )
            for item in items
        ],
        bulletType="bullet",
        leftIndent=14,
        bulletFontName="Helvetica-Bold",
        bulletFontSize=8,
        bulletColor=color,
    )


def info_box(title, body, styles, bg=PALETTE["panel"], border=PALETTE["line"]):
    table = Table(
        [[p(f"<b>{title}</b>", styles["CalloutTitle"]), p(body, styles["BodySmall"])]],
        colWidths=[4.0 * cm, 12.7 * cm],
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg),
                ("BOX", (0, 0), (-1, -1), 0.7, border),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    return table


def simple_table(rows, widths, header_bg, body_rows=None):
    table = Table(rows, colWidths=widths, repeatRows=1)
    commands = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.1),
        ("LEADING", (0, 0), (-1, -1), 10.5),
        ("GRID", (0, 0), (-1, -1), 0.45, PALETTE["line"]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]
    if body_rows:
        for row_index, color in body_rows:
            commands.append(("BACKGROUND", (0, row_index), (-1, row_index), color))
    table.setStyle(TableStyle(commands))
    return table


def arrow(draw, x1, y1, x2, y2, color, width=1.5):
    draw.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=width))
    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 and dy == 0:
        return
    length = (dx**2 + dy**2) ** 0.5
    ux = dx / length
    uy = dy / length
    size = 5
    left_x = x2 - ux * size - uy * size / 2
    left_y = y2 - uy * size + ux * size / 2
    right_x = x2 - ux * size + uy * size / 2
    right_y = y2 - uy * size - ux * size / 2
    draw.add(
        Polygon(
            points=[x2, y2, left_x, left_y, right_x, right_y],
            fillColor=color,
            strokeColor=color,
        )
    )


def node(draw, x, y, w, h, title, subtitle="", fill=colors.white, stroke=PALETTE["line"]):
    draw.add(Rect(x, y, w, h, rx=7, ry=7, fillColor=fill, strokeColor=stroke, strokeWidth=1))
    draw.add(
        String(
            x + w / 2,
            y + h - 15,
            title,
            textAnchor="middle",
            fontName="Helvetica-Bold",
            fontSize=9.4,
            fillColor=PALETTE["navy"],
        )
    )
    if subtitle:
        for idx, line in enumerate(subtitle.split("\n")):
            draw.add(
                String(
                    x + w / 2,
                    y + h - 29 - (idx * 10),
                    line,
                    textAnchor="middle",
                    fontName="Helvetica",
                    fontSize=6.9,
                    fillColor=PALETTE["slate"],
                )
            )


def zone(draw, x, y, w, h, title):
    draw.add(Rect(x, y, w, h, rx=10, ry=10, fillColor=colors.white, strokeColor=PALETTE["line"], strokeWidth=1))
    draw.add(String(x + 12, y + h - 14, title, fontName="Helvetica-Bold", fontSize=8, fillColor=PALETTE["muted"]))


def diagram_practical_1():
    draw = Drawing(480, 190)
    draw.add(String(240, 176, "Secure and Balanced Cloud Architecture", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))
    node(draw, 12, 110, 78, 42, "Users", "HTTPS requests", fill=PALETTE["panel"])
    node(draw, 112, 110, 92, 42, "WAF + ALB", "Public subnets", fill=PALETTE["sand"], stroke=PALETTE["amber"])
    zone(draw, 224, 68, 236, 104, "Private application zone")
    node(draw, 242, 108, 82, 40, "EC2 App 1", "AZ-A", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 350, 108, 82, 40, "EC2 App 2", "AZ-B", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 292, 32, 92, 40, "Amazon RDS", "Encrypted DB", fill=PALETTE["mint"], stroke=PALETTE["teal"])
    node(draw, 12, 34, 88, 40, "CloudWatch", "Metrics and logs", fill=PALETTE["panel"])
    node(draw, 112, 34, 92, 40, "IAM Roles", "Least privilege", fill=PALETTE["panel"])
    draw.add(String(308, 86, "Auto Scaling Group", fontName="Helvetica-Bold", fontSize=7.6, fillColor=PALETTE["blue"]))
    arrow(draw, 90, 131, 112, 131, PALETTE["navy"])
    arrow(draw, 204, 131, 242, 128, PALETTE["navy"])
    arrow(draw, 204, 131, 350, 128, PALETTE["navy"])
    arrow(draw, 283, 108, 318, 72, PALETTE["navy"])
    arrow(draw, 391, 108, 356, 72, PALETTE["navy"])
    arrow(draw, 100, 54, 204, 54, PALETTE["teal"])
    arrow(draw, 204, 54, 292, 54, PALETTE["teal"])
    return draw


def diagram_practical_2():
    draw = Drawing(480, 190)
    draw.add(String(240, 176, "Load Balancer Across Multiple Availability Zones", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))
    node(draw, 16, 112, 74, 40, "Users", "Client traffic", fill=PALETTE["panel"])
    node(draw, 110, 112, 98, 40, "ALB", "Health checks", fill=PALETTE["sand"], stroke=PALETTE["amber"])
    zone(draw, 228, 92, 108, 66, "AZ-A")
    zone(draw, 348, 92, 108, 66, "AZ-B")
    node(draw, 244, 108, 76, 34, "Web App 1", "Healthy", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 364, 108, 76, 34, "Web App 2", "Healthy", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 282, 28, 122, 42, "Multi-AZ Database", "Primary + standby", fill=PALETTE["mint"], stroke=PALETTE["teal"])
    draw.add(String(365, 80, "Failover ready", fontName="Helvetica-Bold", fontSize=7.5, fillColor=PALETTE["green"]))
    arrow(draw, 90, 132, 110, 132, PALETTE["navy"])
    arrow(draw, 208, 132, 244, 126, PALETTE["navy"])
    arrow(draw, 208, 132, 364, 126, PALETTE["navy"])
    arrow(draw, 282, 108, 320, 70, PALETTE["navy"])
    arrow(draw, 402, 108, 366, 70, PALETTE["navy"])
    return draw


def diagram_practical_3():
    draw = Drawing(480, 190)
    draw.add(String(240, 176, "Stateless Serverless Request Flow", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))
    node(draw, 14, 112, 80, 40, "Client", "HTTP request", fill=PALETTE["panel"])
    node(draw, 118, 112, 94, 40, "API Gateway", "Route requests", fill=PALETTE["sand"], stroke=PALETTE["amber"])
    node(draw, 242, 112, 94, 40, "Lambda", "Request 1", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 242, 62, 94, 40, "Lambda", "Request 2", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 242, 12, 94, 40, "Lambda", "Request N", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 366, 88, 98, 42, "CloudWatch", "Logs and metrics", fill=PALETTE["mint"], stroke=PALETTE["teal"])
    draw.add(String(284, 160, "Each request is independent", fontName="Helvetica-Bold", fontSize=7.7, fillColor=PALETTE["blue"]))
    arrow(draw, 94, 132, 118, 132, PALETTE["navy"])
    arrow(draw, 212, 132, 242, 132, PALETTE["navy"])
    arrow(draw, 212, 132, 242, 82, PALETTE["navy"])
    arrow(draw, 212, 132, 242, 32, PALETTE["navy"])
    arrow(draw, 336, 132, 366, 109, PALETTE["teal"])
    arrow(draw, 336, 82, 366, 109, PALETTE["teal"])
    arrow(draw, 336, 32, 366, 109, PALETTE["teal"])
    return draw


def diagram_practical_4():
    draw = Drawing(480, 190)
    draw.add(String(240, 176, "Secure Object Storage Access Control", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))
    node(draw, 18, 112, 92, 40, "Authorized User", "IAM role or user", fill=PALETTE["panel"])
    node(draw, 18, 44, 92, 40, "Unauthorized User", "Anonymous access", fill=PALETTE["rose"], stroke=PALETTE["red"])
    node(draw, 138, 112, 96, 40, "IAM Policy", "Allow required actions", fill=PALETTE["sand"], stroke=PALETTE["amber"])
    node(draw, 262, 90, 122, 62, "Amazon S3 Bucket", "Encryption, versioning,\nblock public access", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 396, 112, 70, 40, "HTTPS", "Secure transit", fill=PALETTE["mint"], stroke=PALETTE["teal"])
    draw.add(Line(110, 64, 138, 132, strokeColor=PALETTE["red"], strokeWidth=2))
    draw.add(Line(138, 64, 110, 132, strokeColor=PALETTE["red"], strokeWidth=2))
    draw.add(String(275, 64, "Access denied for public requests", fontName="Helvetica-Bold", fontSize=7.5, fillColor=PALETTE["red"]))
    arrow(draw, 110, 132, 138, 132, PALETTE["navy"])
    arrow(draw, 234, 132, 262, 121, PALETTE["navy"])
    arrow(draw, 384, 132, 396, 132, PALETTE["teal"])
    return draw


def diagram_practical_5():
    draw = Drawing(480, 190)
    draw.add(String(240, 176, "Auto Scaling Group with Dynamic Capacity", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))
    node(draw, 16, 112, 74, 40, "Users", "Variable load", fill=PALETTE["panel"])
    node(draw, 108, 112, 94, 40, "ALB", "Routes traffic", fill=PALETTE["sand"], stroke=PALETTE["amber"])
    zone(draw, 224, 86, 242, 78, "Auto Scaling Group")
    node(draw, 242, 110, 64, 34, "EC2-1", "Running", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 318, 110, 64, 34, "EC2-2", "Running", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 394, 110, 64, 34, "EC2-3", "Scale out", fill=PALETTE["mint"], stroke=PALETTE["teal"])
    node(draw, 148, 30, 92, 40, "CloudWatch", "CPU alarm", fill=PALETTE["panel"])
    draw.add(String(259, 82, "Minimum: 2  Desired: 2  Maximum: 4", fontName="Helvetica-Bold", fontSize=7.3, fillColor=PALETTE["muted"]))
    draw.add(Line(258, 56, 442, 56, strokeColor=PALETTE["blue"], strokeWidth=1.6))
    draw.add(Line(258, 56, 258, 38, strokeColor=PALETTE["blue"], strokeWidth=1.6))
    draw.add(Line(304, 56, 304, 44, strokeColor=PALETTE["blue"], strokeWidth=1.6))
    draw.add(Line(350, 56, 350, 30, strokeColor=PALETTE["blue"], strokeWidth=1.6))
    draw.add(Line(396, 56, 396, 18, strokeColor=PALETTE["teal"], strokeWidth=1.6))
    draw.add(Line(442, 56, 442, 12, strokeColor=PALETTE["teal"], strokeWidth=1.6))
    arrow(draw, 90, 132, 108, 132, PALETTE["navy"])
    arrow(draw, 202, 132, 242, 127, PALETTE["navy"])
    arrow(draw, 240, 50, 318, 50, PALETTE["teal"])
    return draw


def diagram_practical_6():
    draw = Drawing(480, 190)
    draw.add(String(240, 176, "Security Groups and NACLs in Layered Network Security", textAnchor="middle", fontName="Helvetica-Bold", fontSize=11.4, fillColor=PALETTE["navy"]))
    node(draw, 16, 112, 86, 40, "Allowed IP", "HTTP/HTTPS", fill=PALETTE["mint"], stroke=PALETTE["teal"])
    node(draw, 16, 48, 86, 40, "Blocked IP", "Unauthorized", fill=PALETTE["rose"], stroke=PALETTE["red"])
    zone(draw, 126, 34, 330, 126, "VPC subnet boundary with NACL rules")
    node(draw, 154, 104, 92, 40, "Web Server", "SG: 80/443, 22", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 306, 104, 112, 40, "Database", "SG: app access only", fill=PALETTE["panel"])
    node(draw, 186, 48, 98, 34, "NACL", "Allow/deny by port", fill=PALETTE["sand"], stroke=PALETTE["amber"])
    draw.add(Line(102, 68, 126, 124, strokeColor=PALETTE["red"], strokeWidth=2))
    draw.add(Line(126, 68, 102, 124, strokeColor=PALETTE["red"], strokeWidth=2))
    draw.add(String(314, 84, "Only app tier can reach DB", fontName="Helvetica-Bold", fontSize=7.2, fillColor=PALETTE["blue"]))
    arrow(draw, 102, 132, 154, 124, PALETTE["teal"])
    arrow(draw, 246, 124, 306, 124, PALETTE["navy"])
    return draw


def diagram_practical_7():
    draw = Drawing(480, 190)
    draw.add(String(240, 176, "Backup, Replication and Recovery Workflow", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))
    node(draw, 16, 112, 88, 40, "Application", "Live workload", fill=PALETTE["panel"])
    node(draw, 128, 112, 94, 40, "Storage / DB", "Primary data", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 250, 112, 104, 40, "Snapshots", "Point-in-time copy", fill=PALETTE["sand"], stroke=PALETTE["amber"])
    node(draw, 378, 112, 90, 40, "Replica", "Secondary region", fill=PALETTE["mint"], stroke=PALETTE["teal"])
    node(draw, 250, 34, 104, 40, "Restore Test", "Recovery drill", fill=PALETTE["panel"])
    draw.add(String(384, 96, "Cross-region recovery", fontName="Helvetica-Bold", fontSize=7.5, fillColor=PALETTE["green"]))
    arrow(draw, 104, 132, 128, 132, PALETTE["navy"])
    arrow(draw, 222, 132, 250, 132, PALETTE["navy"])
    arrow(draw, 354, 132, 378, 132, PALETTE["teal"])
    arrow(draw, 302, 112, 302, 74, PALETTE["navy"])
    arrow(draw, 302, 74, 104, 74, PALETTE["navy"])
    return draw


DIAGRAMS = {
    1: diagram_practical_1,
    2: diagram_practical_2,
    3: diagram_practical_3,
    4: diagram_practical_4,
    5: diagram_practical_5,
    6: diagram_practical_6,
    7: diagram_practical_7,
}


def on_first_page(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(PALETTE["navy"])
    canvas.rect(0, height - 5.1 * cm, width, 5.1 * cm, stroke=0, fill=1)
    canvas.setFillColor(PALETTE["sky"])
    canvas.rect(0, height - 5.5 * cm, width, 0.4 * cm, stroke=0, fill=1)
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(PALETTE["muted"])
    canvas.drawCentredString(width / 2, 1.5 * cm, "Prepared from the scanned cloud practical workbook")
    canvas.restoreState()


def on_later_pages(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setStrokeColor(PALETTE["line"])
    canvas.line(1.7 * cm, height - 1.2 * cm, width - 1.7 * cm, height - 1.2 * cm)
    canvas.line(1.7 * cm, 1.2 * cm, width - 1.7 * cm, 1.2 * cm)
    canvas.setFont("Helvetica", 8.3)
    canvas.setFillColor(PALETTE["muted"])
    canvas.drawString(1.8 * cm, height - 0.92 * cm, "Cloud Practical Workbook Completion")
    canvas.drawRightString(width - 1.8 * cm, height - 0.92 * cm, f"Page {doc.page}")
    canvas.drawString(1.8 * cm, 0.85 * cm, "AWS-based completion aligned to the scanned practical questions")
    canvas.restoreState()


def cover_table(styles):
    rows = [
        [p("<b>Institution</b>", styles["Meta"]), p("Silver Oak University", styles["Meta"])],
        [p("<b>Scope</b>", styles["Meta"]), p("Practical 1 to Practical 7 cloud workbook completion", styles["Meta"])],
        [p("<b>Output</b>", styles["Meta"]), p("Ready-to-write practical sections, expected output, post-practical answers, conclusions, and diagrams", styles["Meta"])],
        [p("<b>Approach</b>", styles["Meta"]), p("Single-provider completion using AWS terminology because the workbook question bank is AWS-oriented", styles["Meta"])],
        [p("<b>Generated On</b>", styles["Meta"]), p("20 March 2026", styles["Meta"])],
    ]
    table = Table(rows, colWidths=[4.2 * cm, 12.4 * cm])
    table.setStyle(
        TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 0.8, PALETTE["line"]),
                ("INNERGRID", (0, 0), (-1, -1), 0.45, PALETTE["line"]),
                ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    return table


def mcq_table(practical, styles):
    rows = [
        [
            p("<b>Question</b>", styles["BodySmall"]),
            p("<b>Correct Answer</b>", styles["BodySmall"]),
            p("<b>Why it is correct</b>", styles["BodySmall"]),
        ]
    ]
    for question, answer, reason in practical["mcqs"]:
        rows.append(
            [
                p(question, styles["BodySmall"]),
                p(answer, styles["BodySmall"]),
                p(reason, styles["BodySmall"]),
            ]
        )
    body_rows = []
    for row_index in range(1, len(rows)):
        body_rows.append((row_index, colors.white if row_index % 2 else PALETTE["panel"]))
    return simple_table(rows, [7.6 * cm, 3.5 * cm, 5.6 * cm], PALETTE["navy"], body_rows=body_rows)


def practical_story(practical, styles):
    flowables = []
    flowables.append(p(f"Practical {practical['number']}: {practical['title']}", styles["Section"]))
    flowables.append(info_box("Aim", practical["aim"], styles, bg=PALETTE["sky"], border=PALETTE["blue"]))
    flowables.append(Spacer(1, 0.18 * cm))
    flowables.append(p("Write this in the practical/code section", styles["SubSection"]))
    for paragraph in practical["writeup"]:
        flowables.append(p(paragraph, styles["Body"]))
    flowables.append(p("Suggested implementation steps", styles["SubSection"]))
    flowables.append(bullet_list(practical["steps"], styles["BodySmall"], color=PALETTE["blue"]))
    flowables.append(Spacer(1, 0.12 * cm))
    drawing = DIAGRAMS[practical["number"]]()
    flowables.append(KeepTogether([drawing, p("Suggested diagram/visual for the practical record", styles["Caption"])]))
    flowables.append(info_box("Expected output / observation", practical["output"], styles, bg=PALETTE["mint"], border=PALETTE["teal"]))
    flowables.append(Spacer(1, 0.18 * cm))
    flowables.append(p("Post practical answers", styles["SubSection"]))
    flowables.append(mcq_table(practical, styles))
    flowables.append(Spacer(1, 0.18 * cm))
    flowables.append(info_box("Conclusion", practical["conclusion"], styles, bg=PALETTE["sand"], border=PALETTE["amber"]))
    return flowables


def build_story(styles):
    story = []
    story.append(Spacer(1, 4.1 * cm))
    story.append(p("Cloud Practical Completion", styles["TitleLarge"]))
    story.append(p("Practical 1 to Practical 7 with ready-to-write answers, visuals, conclusions, and post-practical answer keys", styles["Subtitle"]))
    story.append(cover_table(styles))
    story.append(Spacer(1, 0.5 * cm))
    story.append(
        info_box(
            "How to use this PDF",
            "Each practical contains a copy-ready write-up for the blank practical/code section, a generated visual that can be redrawn or printed, an expected output paragraph for the output page, the correct post-practical answers with short explanations, and a final conclusion paragraph.",
            styles,
        )
    )
    story.append(Spacer(1, 0.3 * cm))
    practical_lines = [f"Practical {item['number']} - {item['title']}" for item in PRACTICALS]
    story.append(p("Included practicals", styles["SubSection"]))
    story.append(bullet_list(practical_lines, styles["BodySmall"], color=PALETTE["navy"]))
    for practical in PRACTICALS:
        story.append(PageBreak())
        story.extend(practical_story(practical, styles))
    return story


def render_preview(pdf_path: Path) -> None:
    for png_path in PREVIEW_DIR.glob("*.png"):
        png_path.unlink()
    doc = fitz.open(pdf_path)
    for page_index in range(len(doc)):
        page = doc.load_page(page_index)
        pix = page.get_pixmap(matrix=fitz.Matrix(1.6, 1.6), alpha=False)
        pix.save(PREVIEW_DIR / f"page_{page_index + 1}.png")
    doc.close()


def build_pdf() -> Path:
    ensure_dirs()
    styles = build_styles()
    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=A4,
        topMargin=1.9 * cm,
        bottomMargin=1.7 * cm,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        title="Cloud Practical Completion",
        author="OpenAI Codex",
        subject="Cloud practicals 1 to 7 completed with diagrams and answer keys",
    )
    story = build_story(styles)
    doc.build(story, onFirstPage=on_first_page, onLaterPages=on_later_pages)
    render_preview(OUTPUT_PDF)
    return OUTPUT_PDF


if __name__ == "__main__":
    path = build_pdf()
    print(path)
