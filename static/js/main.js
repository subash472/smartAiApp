document.addEventListener('DOMContentLoaded', () => {
    const predictForm = document.getElementById('predictForm');
    if (predictForm) {
        predictForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const payload = {
                patient_name: document.getElementById('patient_name').value,
                age: document.getElementById('age').value,
                gender: document.getElementById('gender').value,
                glucose: document.getElementById('glucose').value,
                blood_pressure: document.getElementById('blood_pressure').value,
                cholesterol: document.getElementById('cholesterol').value,
                bmi: document.getElementById('bmi').value,
                heart_rate: document.getElementById('heart_rate').value,
                creatinine: document.getElementById('creatinine').value
            };
            
            try {
                const res = await fetch('/api/predict', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                
                const data = await res.json();
                if (data.success) {
                    const resultCard = document.getElementById('resultCard');
                    const badge = document.getElementById('riskBadge');
                    
                    document.getElementById('resPatient').innerText = data.patient_name;
                    document.getElementById('resScore').innerText = data.risk_score + '%';
                    document.getElementById('resCondition').innerText = data.predicted_condition;
                    document.getElementById('resRecommendation').innerText = data.recommendation;
                    
                    badge.innerText = data.risk_level + ' Risk';
                    badge.className = 'risk-badge ';
                    if (data.risk_level === 'High') badge.classList.add('badge-high');
                    else if (data.risk_level === 'Moderate') badge.classList.add('badge-moderate');
                    else badge.classList.add('badge-low');
                    
                    resultCard.style.display = 'block';
                    loadRecentLogs();
                } else {
                    alert('Error evaluating patient risk: ' + data.error);
                }
            } catch (err) {
                console.error(err);
                alert('Server error. Please ensure backend is running.');
            }
        });
    }

    const appointmentForm = document.getElementById('appointmentForm');
    if (appointmentForm) {
        appointmentForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const payload = {
                patient_name: document.getElementById('app_name').value,
                department: document.getElementById('app_dept').value,
                date: document.getElementById('app_date').value,
                time_slot: document.getElementById('app_slot').value
            };
            try {
                const res = await fetch('/api/book_appointment', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const data = await res.json();
                if (data.success) {
                    alert(data.message);
                    appointmentForm.reset();
                }
            } catch (err) {
                alert('Failed to book appointment.');
            }
        });
    }

    const resetDataButton = document.getElementById('resetDataButton');
    if (resetDataButton) {
        resetDataButton.addEventListener('click', async () => {
            const confirmed = window.confirm('Clear all saved patient records, patient profiles, and appointments? This cannot be undone.');
            if (!confirmed) return;

            try {
                const res = await fetch('/api/reset-data', { method: 'POST' });
                const data = await res.json();
                if (!data.success) throw new Error(data.error || 'Could not clear saved data.');
                await loadRecentLogs();
                alert(data.message);
            } catch (err) {
                alert(err.message || 'Could not clear saved data.');
            }
        });
    }

    loadRecentLogs();
});

async function loadRecentLogs() {
    const tableBody = document.getElementById('logsTableBody');
    if (!tableBody) return;
    
    try {
        const res = await fetch('/api/logs');
        const data = await res.json();
        if (data.success) {
            tableBody.innerHTML = '';
            if (data.logs.length === 0) {
                const emptyRow = document.createElement('tr');
                const emptyCell = document.createElement('td');
                emptyCell.colSpan = 7;
                emptyCell.textContent = 'No patient records saved.';
                emptyRow.appendChild(emptyCell);
                tableBody.appendChild(emptyRow);
                return;
            }
            data.logs.forEach(log => {
                const tr = document.createElement('tr');
                const patientCell = document.createElement('td');
                const patientName = document.createElement('strong');
                patientName.textContent = log.patient_name;
                patientCell.append(patientName, ` (${log.age} / ${log.gender})`);
                tr.appendChild(patientCell);

                [
                    `${log.glucose} mg/dL`,
                    `${log.blood_pressure} mmHg`,
                    `${log.cholesterol} mg/dL`
                ].forEach(value => {
                    const cell = document.createElement('td');
                    cell.textContent = value;
                    tr.appendChild(cell);
                });

                const riskCell = document.createElement('td');
                const riskBadge = document.createElement('span');
                riskBadge.className = `risk-badge ${log.risk_level === 'High' ? 'badge-high' : log.risk_level === 'Moderate' ? 'badge-moderate' : 'badge-low'}`;
                riskBadge.textContent = `${log.risk_score}% (${log.risk_level})`;
                riskCell.appendChild(riskBadge);
                tr.appendChild(riskCell);

                const conditionCell = document.createElement('td');
                conditionCell.textContent = log.predicted_condition;
                tr.appendChild(conditionCell);

                const actionCell = document.createElement('td');
                const deleteButton = document.createElement('button');
                deleteButton.type = 'button';
                deleteButton.className = 'btn btn-danger btn-small';
                deleteButton.textContent = 'Remove';
                deleteButton.setAttribute('aria-label', `Remove ${log.patient_name} record`);
                deleteButton.addEventListener('click', () => deletePatientLog(log.id, log.patient_name));
                actionCell.appendChild(deleteButton);
                tr.appendChild(actionCell);
                tableBody.appendChild(tr);
            });
        }
    } catch (e) {
        console.error('Could not load logs:', e);
    }
}

async function deletePatientLog(logId, patientName) {
    if (!window.confirm(`Remove the saved record for ${patientName}?`)) return;

    try {
        const res = await fetch(`/api/logs/${logId}`, { method: 'DELETE' });
        const data = await res.json();
        if (!data.success) throw new Error(data.error || 'Could not remove patient record.');
        await loadRecentLogs();
    } catch (err) {
        alert(err.message || 'Could not remove patient record.');
    }
}
