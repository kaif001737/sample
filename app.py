from flask import Flask, render_template, request, jsonify
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime

app = Flask(__name__)

# Email Configuration
ADMIN_EMAIL = "shaadibackoffice@gmail.com"
APP_PASSWORD = "pzvm kwjp vyqc zpvh"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def send_email(to_email, subject, html_body):
    """Send an email using Gmail SMTP."""
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = ADMIN_EMAIL
        msg["To"] = to_email
        msg.attach(MIMEText(html_body, "html"))

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(ADMIN_EMAIL, APP_PASSWORD)
            server.sendmail(ADMIN_EMAIL, to_email, msg.as_string())
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False


def send_admin_notification(data):
    """Send feedback details to admin."""
    subject = f"New Customer Feedback – {data['name']} | Rating: {'⭐' * int(data['rating'])}"
    submitted_at = datetime.now().strftime("%d %B %Y, %I:%M %p")

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <style>
        body {{ font-family: 'Segoe UI', sans-serif; background: #f4f4f4; margin: 0; padding: 20px; }}
        .card {{ background: #ffffff; max-width: 600px; margin: auto; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.1); }}
        .header {{ background: linear-gradient(135deg, #1a1a2e, #16213e); padding: 30px; text-align: center; color: #fff; }}
        .header h1 {{ margin: 0; font-size: 24px; letter-spacing: 2px; text-transform: uppercase; }}
        .header p {{ margin: 8px 0 0; color: #a0aec0; font-size: 13px; }}
        .body {{ padding: 30px; }}
        .row {{ display: flex; border-bottom: 1px solid #f0f0f0; padding: 14px 0; }}
        .row:last-child {{ border-bottom: none; }}
        .label {{ width: 140px; font-weight: 600; color: #555; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; }}
        .value {{ flex: 1; color: #1a1a2e; font-size: 15px; }}
        .rating {{ color: #f6ad55; font-size: 20px; }}
        .message-box {{ background: #f8f9ff; border-left: 4px solid #667eea; padding: 16px; border-radius: 0 8px 8px 0; margin-top: 6px; color: #333; line-height: 1.7; }}
        .footer {{ background: #f8f9ff; padding: 20px 30px; text-align: center; color: #999; font-size: 12px; border-top: 1px solid #eee; }}
        .badge {{ display: inline-block; background: #667eea; color: #fff; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600; }}
      </style>
    </head>
    <body>
      <div class="card">
        <div class="header">
          <h1>📬 New Feedback Received</h1>
          <p>Submitted on {submitted_at}</p>
        </div>
        <div class="body">
          <div class="row">
            <div class="label">Name</div>
            <div class="value">{data['name']}</div>
          </div>
          <div class="row">
            <div class="label">Email</div>
            <div class="value">{data['email']}</div>
          </div>
          <div class="row">
            <div class="label">Phone</div>
            <div class="value">{data.get('phone', 'Not provided')}</div>
          </div>
          <div class="row">
            <div class="label">Category</div>
            <div class="value"><span class="badge">{data['category']}</span></div>
          </div>
          <div class="row">
            <div class="label">Rating</div>
            <div class="value rating">{'⭐' * int(data['rating'])} <span style="color:#555;font-size:14px;">({data['rating']}/5)</span></div>
          </div>
          <div class="row">
            <div class="label">Message</div>
            <div class="value">
              <div class="message-box">{data['message']}</div>
            </div>
          </div>
        </div>
        <div class="footer">
          This email was auto-generated from the Customer Feedback Portal
        </div>
      </div>
    </body>
    </html>
    """
    return send_email(ADMIN_EMAIL, subject, html)


def send_user_acknowledgement(data):
    """Send acknowledgement email to the user."""
    subject = "Thank You for Your Feedback! 🌟"
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <style>
        body {{ font-family: 'Segoe UI', sans-serif; background: #f4f4f4; margin: 0; padding: 20px; }}
        .card {{ background: #fff; max-width: 600px; margin: auto; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.1); }}
        .header {{ background: linear-gradient(135deg, #1a1a2e, #16213e); padding: 40px 30px; text-align: center; color: #fff; }}
        .icon {{ font-size: 52px; margin-bottom: 10px; }}
        .header h1 {{ margin: 0; font-size: 26px; letter-spacing: 1px; }}
        .header p {{ margin: 8px 0 0; color: #a0aec0; font-size: 14px; }}
        .body {{ padding: 36px 30px; }}
        .greeting {{ font-size: 20px; font-weight: 700; color: #1a1a2e; margin-bottom: 14px; }}
        .text {{ color: #555; line-height: 1.8; font-size: 15px; margin-bottom: 20px; }}
        .summary {{ background: #f8f9ff; border-radius: 10px; padding: 20px 24px; margin: 24px 0; }}
        .summary-title {{ font-weight: 700; color: #667eea; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 14px; }}
        .summary-row {{ display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid #eef0ff; font-size: 14px; }}
        .summary-row:last-child {{ border-bottom: none; }}
        .summary-key {{ color: #888; }}
        .summary-val {{ font-weight: 600; color: #1a1a2e; }}
        .rating {{ color: #f6ad55; }}
        .cta {{ text-align: center; margin: 28px 0 10px; }}
        .btn {{ display: inline-block; background: linear-gradient(135deg, #667eea, #764ba2); color: #fff; padding: 14px 36px; border-radius: 30px; text-decoration: none; font-weight: 700; font-size: 15px; letter-spacing: 1px; }}
        .footer {{ background: #f8f9ff; padding: 20px 30px; text-align: center; color: #aaa; font-size: 12px; border-top: 1px solid #eee; }}
      </style>
    </head>
    <body>
      <div class="card">
        <div class="header">
          <div class="icon">🎉</div>
          <h1>Feedback Received!</h1>
          <p>We truly appreciate you taking the time</p>
        </div>
        <div class="body">
          <div class="greeting">Hello, {data['name']}! 👋</div>
          <p class="text">
            Thank you for sharing your valuable feedback with us. Your thoughts help us grow and serve you better.
            Our team will carefully review your submission and get back to you if needed.
          </p>
          <div class="summary">
            <div class="summary-title">📋 Your Submission Summary</div>
            <div class="summary-row">
              <span class="summary-key">Category</span>
              <span class="summary-val">{data['category']}</span>
            </div>
            <div class="summary-row">
              <span class="summary-key">Rating Given</span>
              <span class="summary-val rating">{'⭐' * int(data['rating'])} ({data['rating']}/5)</span>
            </div>
            <div class="summary-row">
              <span class="summary-key">Submitted At</span>
              <span class="summary-val">{datetime.now().strftime('%d %b %Y, %I:%M %p')}</span>
            </div>
          </div>
          <p class="text">
            If you have any questions or urgent concerns, feel free to reach out to us directly at
            <a href="mailto:{ADMIN_EMAIL}" style="color:#667eea;">{ADMIN_EMAIL}</a>.
          </p>
        </div>
        <div class="footer">
          © {datetime.now().year} Customer Feedback Portal · All rights reserved
        </div>
      </div>
    </body>
    </html>
    """
    return send_email(data['email'], subject, html)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    try:
        data = {
            "name": request.form.get("name", "").strip(),
            "email": request.form.get("email", "").strip(),
            "phone": request.form.get("phone", "").strip(),
            "category": request.form.get("category", "").strip(),
            "rating": request.form.get("rating", "5").strip(),
            "message": request.form.get("message", "").strip(),
        }

        # Validate required fields
        if not all([data["name"], data["email"], data["category"], data["message"]]):
            return jsonify({"success": False, "error": "Please fill in all required fields."}), 400

        # Send emails
        admin_sent = send_admin_notification(data)
        user_sent = send_user_acknowledgement(data)

        if admin_sent and user_sent:
            return jsonify({"success": True, "message": "Feedback submitted! Check your email for confirmation."})
        elif admin_sent:
            return jsonify({"success": True, "message": "Feedback submitted! (Acknowledgement email may be delayed.)"})
        else:
            return jsonify({"success": False, "error": "Failed to send email. Please try again."}), 500

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)