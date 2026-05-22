/**
 * AI Resume Analyzer - Fixed Frontend Logic
 */

document.addEventListener('DOMContentLoaded', () => {

    const form = document.getElementById('analysis-form')

    const resumeInput =
        document.getElementById('resume-upload')

    const fileNameDisplay =
        document.getElementById('file-name-display')

    const analyzeBtn =
        document.getElementById('analyze-btn')

    const loadingOverlay =
        document.getElementById('loading-overlay')

    const resultsDashboard =
        document.getElementById('results-dashboard')

    const scoreRing =
        document.getElementById('score-ring')

    // FILE DISPLAY
    resumeInput.addEventListener('change', (e) => {

        const file = e.target.files[0]

        if (file) {

            fileNameDisplay.textContent =
                `Selected: ${file.name}`

            fileNameDisplay.style.color =
                'var(--primary)'
        }
    })

    // FORM SUBMIT
    form.addEventListener('submit', async (e) => {

        e.preventDefault()

        analyzeBtn.disabled = true

        loadingOverlay.classList.remove('hidden')

        resultsDashboard.classList.add('hidden')

        try {

            const formData = new FormData()

            formData.append(
                'resume',
                resumeInput.files[0]
            )

            formData.append(
                'job_description',
                document.getElementById('job-description').value
            )

            // SINGLE API CALL
            const response = await fetch('/api/analyze', {

                method: 'POST',

                body: formData
            })

            // HANDLE NON-JSON RESPONSE
            const text = await response.text()

            let data

            try {

                data = JSON.parse(text)

            } catch {

                console.error(text)

                throw new Error(
                    'Server returned invalid response'
                )
            }

            if (!response.ok) {

                throw new Error(
                    data.error || 'Analysis failed'
                )
            }

            renderDashboard(data)

        } catch (error) {

            console.error(error)

            alert(`Error: ${error.message}`)

        } finally {

            analyzeBtn.disabled = false

            loadingOverlay.classList.add('hidden')
        }

    })

    // DASHBOARD RENDER
    function renderDashboard(data) {

        resultsDashboard.classList.remove('hidden')

        // BACKEND STRUCTURE
        const matchData =
            data.match_analysis || {}

        // SCORE
        document.getElementById(
            'match-score-val'
        ).textContent =
            matchData.match_score || 0

        // VERDICT
        document.getElementById(
            'hiring-verdict'
        ).textContent =
            matchData.hiring_recommendation || ''

        // SUMMARY
        document.getElementById(
            'analysis-summary'
        ).textContent =
            'AI Resume Analysis Completed Successfully'

        // CAREER OBJECTIVE
        document.getElementById(
            'career-objective'
        ).textContent =
            'Improve missing skills to increase match score.'

        // ATS SCORE
        document.getElementById(
            'ats-score'
        ).textContent =
            matchData.match_score || 0

        // RING
        const score =
            matchData.match_score || 0

        const offset =
            326.72 - (score / 100) * 326.72

        scoreRing.style.strokeDashoffset =
            offset

        // COLORS
        const verdict =
            document.getElementById(
                'hiring-verdict'
            )

        if (score >= 70) {

            verdict.style.color = 'green'

        } else {

            verdict.style.color = 'orange'
        }

        // LIST HELPER
        const populateList = (id, items) => {

            const list =
                document.getElementById(id)

            list.innerHTML = ''

            if (!items) return

            items.forEach(item => {

                const li =
                    document.createElement('li')

                li.textContent = item

                list.appendChild(li)
            })
        }

        // TAG HELPER
        const populateTags = (id, items) => {

            const container =
                document.getElementById(id)

            container.innerHTML = ''

            if (!items) return

            items.forEach(item => {

                const span =
                    document.createElement('span')

                span.className = 'tag'

                span.textContent = item

                container.appendChild(span)
            })
        }

        // POPULATE
        populateList(
            'strengths-list',
            matchData.strengths
        )

        populateList(
            'weaknesses-list',
            matchData.weaknesses
        )

        populateTags(
            'matching-skills-tags',
            matchData.matching_skills
        )

        populateTags(
            'missing-skills-tags',
            matchData.missing_skills
        )

        // ATS TIPS
        const tipsContainer =
            document.getElementById('ats-tips')

        tipsContainer.innerHTML = ''

        if (matchData.weaknesses) {

            matchData.weaknesses.forEach(tip => {

                const div =
                    document.createElement('div')

                div.className = 'tip-item'

                div.textContent = tip

                tipsContainer.appendChild(div)
            })
        }

        // ROADMAP
        const roadmapContainer =
            document.getElementById('roadmap-container')

        roadmapContainer.innerHTML = ''

        if (matchData.missing_skills) {

            matchData.missing_skills.forEach((skill, index) => {

                const div =
                    document.createElement('div')

                div.className = 'roadmap-step'

                div.innerHTML = `
                    <h4>Step ${index + 1}</h4>
                    <p>Learn ${skill}</p>
                    <small>Recommended for better job match</small>
                `

                roadmapContainer.appendChild(div)
            })
        }

        resultsDashboard.scrollIntoView({
            behavior: 'smooth'
        })
    }

})