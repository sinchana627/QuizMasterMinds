// Timer functionality
function startTimer(duration, callback) {
    let timer = duration;
    const timerBar = document.querySelector('.timer-bar');
    
    const interval = setInterval(() => {
        if (timer <= 0) {
            clearInterval(interval);
            callback();
        }
        
        const percentage = (timer / duration) * 100;
        timerBar.style.width = percentage + '%';
        timer--;
    }, 1000);
    
    return interval;
}

// Quiz question handling
document.addEventListener('DOMContentLoaded', function() {
    const questionContainer = document.querySelector('.question-container');
    
    if (questionContainer) {
        // Start 10-second timer
        startTimer(10, function() {
            // Auto-submit form on timeout
            document.querySelector('.choice-form').submit();
        });
        
        // Handle answer clicks
        const choiceButtons = document.querySelectorAll('.choice-btn');
        choiceButtons.forEach(button => {
            button.addEventListener('click', function() {
                // Disable all buttons to prevent multiple clicks
                choiceButtons.forEach(btn => btn.disabled = true);
                
                const choiceId = this.dataset.choiceId;
                const isCorrect = this.dataset.isCorrect === 'True';
                
                // Visual feedback
                if (isCorrect) {
                    this.classList.add('correct-answer');
                    // Play correct sound
                    playSound('correct');
                } else {
                    this.classList.add('incorrect-answer');
                    // Play incorrect sound
                    playSound('incorrect');
                }
                
                // Wait a moment to show the result before proceeding
                setTimeout(() => {
                    document.getElementById('choice-id-input').value = choiceId;
                    document.querySelector('.choice-form').submit();
                }, 1000);
            });
        });
    }
    
    // Dark mode toggle
    const darkModeToggle = document.getElementById('dark-mode-toggle');
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', function() {
            document.body.classList.toggle('dark-mode');
            
            // Save preference to localStorage
            if (document.body.classList.contains('dark-mode')) {
                localStorage.setItem('darkMode', 'enabled');
            } else {
                localStorage.setItem('darkMode', 'disabled');
            }
        });
        
        // Check for saved preference
        if (localStorage.getItem('darkMode') === 'enabled') {
            document.body.classList.add('dark-mode');
        }
    }
});

// Sound effects
function playSound(type) {
    const sound = new Audio(`/static/sounds/${type}.mp3`);
    sound.play();
}