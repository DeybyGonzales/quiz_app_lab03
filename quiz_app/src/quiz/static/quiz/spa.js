async function fetchExams() {
  const res = await fetch('/api/exams/');
  const data = await res.json();
  const container = document.getElementById('exams');
  container.innerHTML = '';
  data.forEach(exam => {
    const card = document.createElement('div');
    card.className = 'card';
    card.innerHTML = `
      <h3>${exam.title}</h3>
      <p class="muted">${exam.description || ''}</p>
      <button class="btn-outline" data-id="${exam.id}">Load questions</button>
      <div class="questions"></div>
      <details class="accordion-item" style="margin-top:8px;">
        <summary>Add question</summary>
        <form class="add-q" data-id="${exam.id}">
          <label>Question</label>
          <input class="input" name="text" required />
          <label>Choices (one per line, prefix the correct one with *)</label>
          <textarea class="textarea" name="choices" rows="4" placeholder="*Correct answer\nWrong 1\nWrong 2"></textarea>
          <button class="btn-secondary" type="submit">Add</button>
        </form>
      </details>
    `;
    container.appendChild(card);

    card.querySelector('button[data-id]').addEventListener('click', async () => {
      const id = card.querySelector('button').dataset.id;
      const res = await fetch(`/api/exams/${id}/`);
      const examDetail = await res.json();
      const qDiv = card.querySelector('.questions');
      qDiv.innerHTML = '';
      examDetail.questions.forEach(q => {
        const dl = document.createElement('details');
        dl.className = 'accordion-item';
        dl.innerHTML = `<summary>${q.text}</summary>`;
        const ul = document.createElement('ul');
        ul.className = 'list';
        q.choices.forEach(c => {
          const li = document.createElement('li');
          li.className = 'list-item' + (c.is_correct ? ' success' : '');
          li.textContent = c.text + (c.is_correct ? ' (correct)' : '');
          ul.appendChild(li);
        });
        dl.appendChild(ul);
        qDiv.appendChild(dl);
      });
    });

    card.querySelector('form.add-q').addEventListener('submit', async (e) => {
      e.preventDefault();
      const id = e.currentTarget.dataset.id;
      const text = e.currentTarget.querySelector('[name=text]').value;
      const raw = e.currentTarget.querySelector('[name=choices]').value.split('\n').filter(Boolean);
      const choices = raw.map(line => ({
        text: line.replace(/^\*/, '').trim(),
        is_correct: line.trim().startsWith('*')
      }));
      const res = await fetch(`/api/exams/${id}/questions/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text, choices })
      });
      if (res.ok) {
        e.currentTarget.reset();
        alert('Question added');
      } else {
        const err = await res.text();
        alert('Error: ' + err);
      }
    });
  });
}

document.getElementById('create-exam').addEventListener('submit', async (e) => {
  e.preventDefault();
  const fd = new FormData(e.currentTarget);
  const payload = Object.fromEntries(fd.entries());
  const res = await fetch('/api/exams/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  if (res.ok) {
    e.currentTarget.reset();
    fetchExams();
  } else {
    const err = await res.text();
    alert('Error: ' + err);
  }
});

fetchExams();
