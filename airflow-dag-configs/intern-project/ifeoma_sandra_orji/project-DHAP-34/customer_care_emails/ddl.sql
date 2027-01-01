CREATE SCHEMA crm;

CREATE TABLE customer_care_emails (
    subject TEXT NOT NULL,
    sender TEXT NOT NULL,
    receiver TEXT NOT NULL,
    timestamp DATE,
    message_body TEXT NOT NULL,
    thread_id VARCHAR(100),
    email_types VARCHAR(100),
    email_status VARCHAR(100),
    email_criticality VARCHAR(100),
    product_types VARCHAR(100),
    agent_effectivity VARCHAR(100),
    customer_satisfaction FLOAT
);