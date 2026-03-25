from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Note
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)


@app.route('/')
def index():
    notes = Note.query.order_by(Note.created_at.desc()).all()
    return render_template('index.html', notes=notes)


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title   = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        if not title or not content:
            flash('Both title and content are required.', 'danger')
            return render_template('add.html')
        note = Note(title=title, content=content)
        db.session.add(note)
        db.session.commit()
        flash('Note added successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('add.html')


@app.route('/edit/<int:note_id>', methods=['GET', 'POST'])
def edit(note_id):
    note = Note.query.get_or_404(note_id)
    if request.method == 'POST':
        note.title   = request.form.get('title', '').strip()
        note.content = request.form.get('content', '').strip()
        db.session.commit()
        flash('Note updated successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('edit.html', note=note)


@app.route('/delete/<int:note_id>', methods=['POST'])
def delete(note_id):
    note = Note.query.get_or_404(note_id)
    db.session.delete(note)
    db.session.commit()
    flash('Note deleted.', 'info')
    return redirect(url_for('index'))


@app.route('/search')
def search():
    query   = request.args.get('q', '').strip()
    results = []
    if query:
        results = Note.query.filter(
            Note.title.ilike(f'%{query}%') |
            Note.content.ilike(f'%{query}%')
        ).order_by(Note.created_at.desc()).all()
    return render_template('search.html', notes=results, query=query)


@app.route('/note/<int:note_id>')
def view_note(note_id):
    note = Note.query.get_or_404(note_id)
    return render_template('note_detail.html', note=note)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=False)
