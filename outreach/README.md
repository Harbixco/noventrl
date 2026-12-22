Noventrl USA Cold Outreach Engine (75 Daily Emails)

A zero-budget, high-deliverability cold email system specifically engineered for Noventrl (noventrl.com) targeting local service businesses across the United States.

=== Market Focus ===
- Primary Target: United States local service contractors and practices matching our 5 demo templates:
  1. flooring (https://noventrl.com/demos/flooring)
  2. landscaping (https://noventrl.com/demos/landscaping)
  3. locksmith (https://noventrl.com/demos/locksmith)
  4. painting (https://noventrl.com/demos/painting)
  5. personal-injury (https://noventrl.com/demos/personal-injury)
- Key Metros: Texas (Houston, Dallas, Austin), Florida (Miami, Orlando, Tampa), California (Los Angeles, San Diego), Georgia (Atlanta), Arizona (Phoenix, Scottsdale), Colorado (Denver), Washington (Seattle), North Carolina (Charlotte).

=== System Overview ===
- Daily Volume: 75 emails total across 3 authenticated mailboxes (25 per account).
- Accounts: Configure SENDER_1_EMAIL / SENDER_2_EMAIL / SENDER_3_EMAIL and passwords in `outreach/.env`.
- Rhythm and Timing: Randomized 120 to 300 second delays (2 to 5 minutes) between consecutive sends to simulate authentic human activity and keep domain reputation high.
- Delivery: Direct Zoho Mail SSL SMTP (smtp.zoho.com:465).

=== Configuration (config.py) ===
Set your Zoho Mail credentials via environment variables or in `outreach/.env`:
ZOHO_PASSWORD=your_password_here
SENDER_1_EMAIL=you@noventrl.com
SENDER_2_EMAIL=you2@noventrl.com
SENDER_3_EMAIL=you3@noventrl.com

=== How to Run ===
1. Dry Run (Preview Mode - Zero Emails Sent):
   python send_outreach.py --dry-run

2. Send Test Email:
   python send_outreach.py --test your@email.com

3. Run Live Outreach Batch:
   python send_outreach.py --send

4. Automated US Lead Extraction:
   python extract_leads.py 25 painting

5. One-Click Web Dashboard:
   Open http://localhost:5173/outreach or https://noventrl.com/outreach
