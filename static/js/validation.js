// ============================================
// FORM VALIDATION UTILITIES
// ============================================

/**
 * Validate email format
 */
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

/**
 * Validate phone number
 */
function validatePhone(phone) {
    const re = /^[0-9]{10}$/;
    return re.test(phone);
}

/**
 * Validate password strength
 */
function validatePassword(password) {
    return {
        length: password.length >= 8,
        hasUpperCase: /[A-Z]/.test(password),
        hasLowerCase: /[a-z]/.test(password),
        hasNumber: /[0-9]/.test(password),
        isStrong: function() {
            return this.length && this.hasUpperCase && this.hasLowerCase && this.hasNumber;
        }
    };
}

/**
 * Validate form fields
 */
function validateFormField(fieldName, fieldValue) {
    let error = null;

    switch (fieldName) {
        case 'email':
            if (!fieldValue) {
                error = 'Email is required';
            } else if (!validateEmail(fieldValue)) {
                error = 'Invalid email format';
            }
            break;

        case 'password':
            if (!fieldValue) {
                error = 'Password is required';
            } else if (fieldValue.length < 8) {
                error = 'Password must be at least 8 characters';
            } else if (!validatePassword(fieldValue).isStrong()) {
                error = 'Password must contain uppercase, lowercase, and numbers';
            }
            break;

        case 'phone':
            if (!fieldValue) {
                error = 'Phone number is required';
            } else if (!validatePhone(fieldValue)) {
                error = 'Phone number must be 10 digits';
            }
            break;

        case 'name':
            if (!fieldValue) {
                error = 'Name is required';
            } else if (fieldValue.length < 2) {
                error = 'Name must be at least 2 characters';
            }
            break;

        case 'location':
            if (!fieldValue) {
                error = 'Location is required';
            }
            break;

        case 'number':
            if (!fieldValue || isNaN(fieldValue)) {
                error = 'Must be a valid number';
            } else if (parseFloat(fieldValue) <= 0) {
                error = 'Must be greater than 0';
            }
            break;

        case 'date':
            if (!fieldValue) {
                error = 'Date is required';
            } else if (new Date(fieldValue) > new Date()) {
                error = 'Date cannot be in the future';
            }
            break;

        case 'required':
            if (!fieldValue) {
                error = 'This field is required';
            }
            break;
    }

    return error;
}

/**
 * Display validation error
 */
function displayError(fieldId, errorMessage) {
    const field = document.getElementById(fieldId);
    if (!field) return;

    // Remove existing error
    const existingError = field.parentElement.querySelector('.error-message');
    if (existingError) {
        existingError.remove();
    }

    if (errorMessage) {
        field.classList.add('error');
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        errorDiv.style.color = '#d32f2f';
        errorDiv.style.fontSize = '12px';
        errorDiv.style.marginTop = '5px';
        errorDiv.textContent = errorMessage;
        field.parentElement.appendChild(errorDiv);
    } else {
        field.classList.remove('error');
    }
}

/**
 * Validate entire form
 */
function validateForm(formId, fieldRules) {
    const form = document.getElementById(formId);
    if (!form) return false;

    let isValid = true;
    const formData = new FormData(form);

    for (const [fieldName, rules] of Object.entries(fieldRules)) {
        const field = form.querySelector(`[name="${fieldName}"]`);
        const fieldValue = formData.get(fieldName);

        let error = null;
        for (const rule of rules) {
            error = validateFormField(rule, fieldValue);
            if (error) break;
        }

        if (field) {
            displayError(field.id || fieldName, error);
            if (error) isValid = false;
        }
    }

    return isValid;
}

/**
 * Clear all form errors
 */
function clearFormErrors(formId) {
    const form = document.getElementById(formId);
    if (!form) return;

    form.querySelectorAll('.error').forEach(field => {
        field.classList.remove('error');
    });

    form.querySelectorAll('.error-message').forEach(error => {
        error.remove();
    });
}

/**
 * Real-time field validation
 */
function setupRealTimeValidation(fieldId, validationType) {
    const field = document.getElementById(fieldId);
    if (!field) return;

    field.addEventListener('blur', function() {
        const error = validateFormField(validationType, this.value);
        displayError(fieldId, error);
    });

    field.addEventListener('input', function() {
        const error = validateFormField(validationType, this.value);
        if (!error) {
            displayError(fieldId, null);
        }
    });
}

/**
 * Compare two fields (e.g., password confirmation)
 */
function compareFields(fieldId1, fieldId2, errorId) {
    const field1 = document.getElementById(fieldId1);
    const field2 = document.getElementById(fieldId2);
    const errorElement = document.getElementById(errorId);

    if (!field1 || !field2) return true;

    const match = field1.value === field2.value;

    if (errorElement) {
        if (match) {
            errorElement.style.display = 'none';
        } else {
            errorElement.style.display = 'block';
            errorElement.textContent = 'Fields do not match';
        }
    }

    return match;
}

// ============================================
// CSS FOR VALIDATION
// ============================================

// Add this to your CSS file:
/*
.error {
    border-color: #d32f2f !important;
    background-color: #ffebee !important;
}

.error-message {
    color: #d32f2f;
    font-size: 12px;
    margin-top: 5px;
}

.success {
    border-color: #4caf50 !important;
    background-color: #e8f5e9 !important;
}

input.valid,
select.valid,
textarea.valid {
    border-color: #4caf50 !important;
}
*/