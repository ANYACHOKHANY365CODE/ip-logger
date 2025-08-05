from flask import Flask, request, redirect
import datetime

app = Flask(__name__)

# Route to log IP and show a thank-you message
@app.route('/')
def log_ip():
    ip_address = request.remote_addr
    user_agent = request.headers.get('User-Agent')
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    # Log details to a file
    with open("ip_log.txt", "a") as f:
        f.write(f"{timestamp} - IP: {ip_address} - User-Agent: {user_agent}\n")

    return "Thanks for visiting! Your visit has been logged."

# Optional: Route to log IP and redirect
@app.route('/track')
def track_and_redirect():
    ip_address = request.remote_addr
    user_agent = request.headers.get('User-Agent')
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    # Log details to a file
    with open("ip_log.txt", "a") as f:
        f.write(f"{timestamp} - IP: {ip_address} - User-Agent: {user_agent} [Redirected]\n")

    return redirect("https://example.com")  # Change to your desired redirect URL

if __name__ == '__main__':
    app.run(debug=True)
