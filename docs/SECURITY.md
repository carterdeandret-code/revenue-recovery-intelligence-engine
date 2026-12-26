# Security

Standard fixture and demonstration execution is local and synthetic.
Credentials are supplied only through environment variables or approved secret
stores. Never commit `.env`, database URLs, tokens, passwords, private keys, or
real customer data.

Cloud integrations remain optional and must be configured explicitly. Real-data
integration is not enabled by this implementation. Future production use requires
authorization, access control, encryption, audit logging, retention controls,
schema review, and compliance validation.
