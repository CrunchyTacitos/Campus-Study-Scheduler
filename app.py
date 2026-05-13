from flask import Flask, render_template, request, redirect

app = Flask(__name__)

study_sessions = []

@app.route('/')
def home():
    total_sessions = len(study_sessions)
    completed_sessions = sum(1 for session in study_sessions if session['completed'])
    pending_sessions = total_sessions - completed_sessions

    return render_template(
        'index.html',
        total_sessions=total_sessions,
        completed_sessions=completed_sessions,
        pending_sessions=pending_sessions
    )

@app.route('/add-session', methods=['GET', 'POST'])
def add_session():
    success_message = None

    if request.method == 'POST':
        course = request.form.get('course')
        topic = request.form.get('topic')
        date = request.form.get('date')
        time = request.form.get('time')
        location = request.form.get('location')

        session = {
            'course': course,
            'topic': topic,
            'date': date,
            'time': time,
            'location': location,
            'completed': False
        }

        study_sessions.append(session)

        success_message = "Study session saved successfully!"

    return render_template(
        'add_session.html',
        success_message=success_message
    )

@app.route('/view-sessions')
def view_sessions():
    return render_template(
        'view_sessions.html',
        sessions=study_sessions
    )

@app.route('/complete-session/<int:session_id>')
def complete_session(session_id):
    if 0 <= session_id < len(study_sessions):
        study_sessions[session_id]['completed'] = True

    return redirect('/view-sessions')

@app.route('/delete-session/<int:session_id>')
def delete_session(session_id):
    if 0 <= session_id < len(study_sessions):
        study_sessions.pop(session_id)

    return redirect('/view-sessions')

if __name__ == '__main__':
    app.run(debug=True)