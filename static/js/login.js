// Frontend Authentication logic for ComplaintIQ V2

document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('loginForm');
    const emailInput = document.getElementById('email');
    const passwordInput = document.getElementById('password');
    const togglePasswordBtn = document.getElementById('togglePasswordBtn');
    const eyeClosedIcon = togglePasswordBtn.querySelector('.eye-closed');
    const eyeOpenIcon = togglePasswordBtn.querySelector('.eye-open');
    
    const submitBtn = document.getElementById('submitBtn');
    const btnText = submitBtn.querySelector('.btn-text');
    const btnSpinner = document.getElementById('btnSpinner');
    
    const errorAlert = document.getElementById('errorAlert');
    const errorMessage = document.getElementById('errorMessage');

    // Show or Hide password functionality
    togglePasswordBtn.addEventListener('click', () => {
        const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
        passwordInput.setAttribute('type', type);
        
        if (type === 'password') {
            eyeClosedIcon.style.display = 'block';
            eyeOpenIcon.style.display = 'none';
        } else {
            eyeClosedIcon.style.display = 'none';
            eyeOpenIcon.style.display = 'block';
        }
    });

    // Form Submission
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Hide previous errors
        hideError();
        
        const email = emailInput.value.trim();
        const password = passwordInput.value;

        // Client-side validation: Empty fields
        if (!email || !password) {
            showError('Please enter both your work email and password.');
            return;
        }

        // Email format check
        if (!validateEmail(email)) {
            showError('Please enter a valid work email address.');
            return;
        }

        // Set Loading State
        setLoading(true);

        try {
            const response = await fetch('/api/auth/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ email, password })
            });

            const data = await response.json();

            if (response.ok && data.success) {
                // Redirect user to dashboard on success
                window.location.href = data.redirect || '/dashboard';
            } else {
                // Show API error message or fallback
                showError(data.message || 'Login failed. Please check your credentials and try again.');
                setLoading(false);
            }
        } catch (error) {
            console.error('Login error:', error);
            showError('A network error occurred. Please verify your connection and try again.');
            setLoading(false);
        }
    });

    // Helper functions
    function showError(message) {
        errorMessage.textContent = message;
        errorAlert.style.display = 'flex';
        // Smooth scroll to alert if necessary
        errorAlert.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function hideError() {
        errorAlert.style.display = 'none';
    }

    function setLoading(isLoading) {
        if (isLoading) {
            submitBtn.disabled = true;
            btnSpinner.style.display = 'block';
            btnText.style.opacity = '0.5';
        } else {
            submitBtn.disabled = false;
            btnSpinner.style.display = 'none';
            btnText.style.opacity = '1';
        }
    }

    function validateEmail(email) {
        const re = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
        return re.test(email);
    }
});
