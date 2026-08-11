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
            data.logs.forEach(log => {
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td><strong>${log.patient_name}</strong> (${log.age} / ${log.gender})</td>
                    <td>${log.glucose} mg/dL</td>
                    <td>${log.blood_pressure} mmHg</td>
                    <td>${log.cholesterol} mg/dL</td>
                    <td>
                        <span class="risk-badge ${log.risk_level === 'High' ? 'badge-high' : log.risk_level === 'Moderate' ? 'badge-moderate' : 'badge-low'}">
                            ${log.risk_score}% (${log.risk_level})
                        </span>
                    </td>
                    <td>${log.predicted_condition}</td>
                `;
                tableBody.appendChild(tr);
            });
        }
    } catch (e) {
        console.error('Could not load logs:', e);
    }
}
