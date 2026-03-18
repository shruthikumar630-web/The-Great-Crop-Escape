// ============================================
// GLOBAL VARIABLES & CONSTANTS
// ============================================

const API_BASE = '/api';
const WEATHER_API_KEY = 'bcf2386eb59fe31bbe738cfac5ca69a8';

let currentUser = {
    id: null,
    name: null,
    role: null,
    location: null
};

// ============================================
// LANGUAGE TRANSLATIONS
// ============================================

const translations = {
    en: {
        welcome: "Welcome",
        logout: "Logout",
        home: "Home",
        dashboard: "Dashboard",
        cropVariety: "Crop Variety",
        weather: "Weather",
        marketPrice: "Market Price",
        chatBot: "Chat Bot",
        loading: "Loading...",
        error: "Error",
        success: "Success",
        cancel: "Cancel",
        save: "Save",
        delete: "Delete",
        edit: "Edit",
        add: "Add",
        noData: "No data available",
        confirmDelete: "Are you sure you want to delete?",
        loginSuccess: "Login successful!",
        logoutSuccess: "Logged out successfully",
        errorFetch: "Error fetching data",
        fieldRequired: "This field is required",
        invalidEmail: "Invalid email address",
        passwordMismatch: "Passwords do not match"
    },
    ta: {
        welcome: "வரவேற்கிறோம்",
        logout: "வெளியேறு",
        home: "வீடு",
        dashboard: "டாஷ்போர்டு",
        cropVariety: "பயிர் வகை",
        weather: "வானிலை",
        marketPrice: "சந்தை விலை",
        chatBot: "சாட் போட்",
        loading: "பதிவேற்றுகிறது...",
        error: "பிழை",
        success: "வெற்றி",
        cancel: "ரத்துசெய்யவும்",
        save: "சேமிக்கவும்",
        delete: "நீக்கவும்",
        edit: "திருத்தவும்",
        add: "சேர்க்கவும்",
        noData: "எந்த தரவும் கிடைக்கவில்லை",
        confirmDelete: "நீக்க விரும்புகிறீர்களா?",
        loginSuccess: "உள்நுழைவு வெற்றியடைந்தது!",
        logoutSuccess: "வெளியேறியுள்ளீர்",
        errorFetch: "தரவு பெறுவதில் பிழை",
        fieldRequired: "இந்த புலம் அவசியம்",
        invalidEmail: "செல்லுபடியாகாத ஈமெயில் முகவரி",
        passwordMismatch: "கடவுச்சொல் பொருந்தவில்லை"
    }
};

let currentLang = localStorage.getItem('lang') || 'en';

// ============================================
// UTILITY FUNCTIONS
// ============================================

/**
 * Get translation for a key
 */
function t(key) {
    return translations[currentLang][key] || key;
}

/**
 * Change language
 */
function changeLang(lang) {
    currentLang = lang;
    localStorage.setItem('lang', lang);

    // Reload page to apply translations
    location.reload();
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.textContent = message;

    // Create style for toast
    const style = document.createElement('style');
    style.textContent = `
        .toast {
            position: fixed;
            bottom: 20px;
            right: 20px;
            padding: 15px 20px;
            border-radius: 6px;
            color: white;
            z-index: 10000;
            animation: slideInRight 0.3s ease;
        }
        .toast-success { background: #4caf50; }
        .toast-error { background: #d32f2f; }
        .toast-info { background: #2196f3; }
        .toast-warning { background: #ff9800; }
    `;
    document.head.appendChild(style);

    document.body.appendChild(toast);

    setTimeout(() => {
        toast.style.animation = 'slideInLeft 0.3s ease';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

/**
 * Format currency
 */
function formatCurrency(amount) {
    return `₹${parseFloat(amount).toFixed(2)}`;
}

/**
 * Format date
 */
function formatDate(date) {
    return new Date(date).toLocaleDateString('en-IN');
}

/**
 * Format time
 */
function formatTime(date) {
    return new Date(date).toLocaleTimeString('en-IN');
}

/**
 * API call helper
 */
async function apiCall(endpoint, method = 'GET', data = null) {
    try {
        const config = {
            method: method,
            headers: {
                'Content-Type': 'application/json'
            }
        };

        if (data) {
            config.body = JSON.stringify(data);
        }

        const response = await fetch(`${API_BASE}${endpoint}`, config);

        if (!response.ok) {
            let errorMessage = "API Error";

            try {
                const error = await response.json();
                errorMessage = error.error || errorMessage;
            } catch {}

            throw new Error(errorMessage);
            throw new Error(error.error || 'API Error');
        }

        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        showToast(t('errorFetch'), 'error');
        throw error;
    }
}

/**
 * Debounce function
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Throttle function
 */
function throttle(func, limit) {
    let inThrottle;
    return function(...args) {
        if (!inThrottle) {
            func.apply(this, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

/**
 * Get current user from session
 */
async function getCurrentUser() {
    try {
        // This would be set by the backend when rendering the page
        const userInfo = document.querySelector('[data-user-id]');
        if (userInfo) {
            currentUser = {
                id: userInfo.getAttribute('data-user-id'),
                name: userInfo.getAttribute('data-user-name'),
                role: userInfo.getAttribute('data-user-role'),
                location: userInfo.getAttribute('data-user-location')
            };
        }
    } catch (error) {
        console.error('Error getting user:', error);
    }
}

/**
 * Check if user is logged in
 */
function isLoggedIn() {
    return !!currentUser.id;
}

/**
 * Check if user is adviser
 */
function isAdviser() {
    return currentUser.role === 'adviser';
}

/**
 * Close all modals
 */
function closeAllModals() {
    document.querySelectorAll('.modal').forEach(modal => {
        modal.classList.remove('show');
    });
}

// ============================================
// DOM READY INITIALIZATION
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    // Initialize user
    getCurrentUser();

    // Set up global event listeners
    setupGlobalListeners();

    // Apply current language
    applyLanguageTranslations();

    // Initialize tooltips (if using Popper.js)
    initializeTooltips();
});

/**
 * Setup global event listeners
 */
function setupGlobalListeners() {
    // Close modals on outside click
    document.addEventListener('click', function(event) {
        const modals = document.querySelectorAll('.modal');
        modals.forEach(modal => {
            if (event.target === modal) {
                modal.classList.remove('show');
            }
        });
    });

    // Close menu on link click (mobile)
    document.querySelectorAll('.sidebar a').forEach(link => {
        link.addEventListener('click', function() {
            const sidebar = document.getElementById('sidebar');
            if (sidebar) {
                sidebar.classList.remove('open');
            }
        });
    });

    // Handle responsive menu toggle
    const menuToggle = document.getElementById('menuToggle');
    if (menuToggle) {
        menuToggle.addEventListener('click', function() {
            const sidebar = document.getElementById('sidebar');
            if (sidebar) {
                sidebar.classList.toggle('open');
            }
        });
    }
}

/**
 * Apply language translations to DOM
 */
function applyLanguageTranslations() {
    document.querySelectorAll('[data-i18n]').forEach(element => {
        const key = element.getAttribute('data-i18n');
        element.textContent = t(key);
    });
}

/**
 * Initialize tooltips
 */
function initializeTooltips() {
    document.querySelectorAll('[title]').forEach(element => {
        element.addEventListener('mouseenter', showTooltip);
        element.addEventListener('mouseleave', hideTooltip);
    });
}

function showTooltip(e) {
    const tooltip = document.createElement('div');
    tooltip.className = 'tooltip';
    tooltip.textContent = e.target.title;
    document.body.appendChild(tooltip);

    const rect = e.target.getBoundingClientRect();
    tooltip.style.left = rect.left + 'px';
    tooltip.style.top = (rect.top - 40) + 'px';
}

function hideTooltip() {
    const tooltip = document.querySelector('.tooltip');
    if (tooltip) tooltip.remove();
}

// ============================================
// EXPORT FOR TESTING
// ============================================

if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        t,
        changeLang,
        showToast,
        apiCall,
        debounce,
        throttle,
        getCurrentUser,
        isLoggedIn,
        isAdviser
    };
}