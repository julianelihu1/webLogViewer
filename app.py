from flask import Flask, render_template, request
import os

app = Flask(__name__)

@app.route('/')
def home():
    try:
        # Set the file path for the log file
        file_path = os.path.join(os.path.dirname(__file__), 'sample.txt')

        if not os.path.exists(file_path):
            print(f"Error: The file '{file_path}' was not found.")
            return render_template('index.html', logs=[])

        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        logs = parse_log_data(content)

    except Exception as e:
        print(f"Error reading file: {e}")
        logs = []

    return render_template('index.html', logs=logs)

def parse_log_data(data):
    log_entries = []
    
    # Split the content by lines
    lines = data.splitlines()
    
    for line in lines:
        # Split each line into its respective fields
        fields = line.split()

        if len(fields) >= 10:
            # Structure the parsed data as a dictionary for each log entry
            log_entry = {
                'ip': fields[0].split(':')[0],
                'port': fields[0].split(':')[1],
                'timestamp': f'{fields[1]} {fields[2]} {fields[3]} {fields[4]}',
                'date': f'{fields[5]} {fields[6]}',
                'host': fields[7],
                'user': fields[8],
                'device': fields[9],
                'command': fields[10],
                'new_value': fields[11].split('=')[1],
                'old_value': fields[12].split('=')[1],
                'min_value': fields[13].split('=')[1] if len(fields) > 13 else 'N/A',
                'max_value': fields[14].split('=')[1] if len(fields) > 14 else 'N/A',
            }
            log_entries.append(log_entry)
        else:
            print(f"Skipping line: {line} - not enough fields to parse")
    
    return log_entries

if __name__ == '__main__':
    print("Starting Flask server...")
    app.run(debug=True)
