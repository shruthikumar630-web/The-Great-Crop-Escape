// ============================================
// ANIMATION UTILITIES
// ============================================

/**
 * Fade in element
 */
function fadeIn(element, duration = 300) {
    element.style.opacity = '0';
    element.style.transition = `opacity ${duration}ms ease`;

    setTimeout(() => {
        element.style.opacity = '1';
    }, 10);
}

/**
 * Fade out element
 */
function fadeOut(element, duration = 300) {
    element.style.transition = `opacity ${duration}ms ease`;
    element.style.opacity = '0';
}

/**
 * Slide down element
 */
function slideDown(element, duration = 300) {
    element.style.maxHeight = '0';
    element.style.overflow = 'hidden';
    element.style.transition = `max-height ${duration}ms ease`;

    setTimeout(() => {
        element.style.maxHeight = element.scrollHeight + 'px';
    }, 10);
}

/**
 * Slide up element
 */
function slideUp(element, duration = 300) {
    element.style.maxHeight = element.scrollHeight + 'px';
    element.style.overflow = 'hidden';
    element.style.transition = `max-height ${duration}ms ease`;

    setTimeout(() => {
        element.style.maxHeight = '0';
    }, 10);
}

/**
 * Toggle element visibility with slide
 */
function toggleSlide(element) {
    if (element.style.maxHeight === '0px' || !element.style.maxHeight) {
        slideDown(element);
    } else {
        slideUp(element);
    }
}

/**
 * Bounce animation
 */
function bounce(element) {
    element.style.animation = 'none';
    setTimeout(() => {
        element.style.animation = 'bounce 0.6s ease';
    }, 10);
}

/**
 * Shake animation
 */
function shake(element) {
    element.style.animation = 'shake 0.5s ease';
}

/**
 * Pulse animation
 */
function pulse(element) {
    element.style.animation = 'pulse 2s infinite';
}

/**
 * Add hover effect to elements
 */
function addHoverEffect(selector) {
    document.querySelectorAll(selector).forEach(element => {
        element.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.05)';
        });

        element.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
    });
}

/**
 * Scroll animation - animate elements as they come into view
 */
function observeElements(selector) {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-slideInUp');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll(selector).forEach(element => {
        observer.observe(element);
    });
}

/**
 * Count up animation (for numbers)
 */
function countUp(element, endValue, duration = 2000) {
    let current = 0;
    const increment = endValue / (duration / 16);

    const counter = setInterval(() => {
        current += increment;
        if (current >= endValue) {
            element.textContent = endValue;
            clearInterval(counter);
        } else {
            element.textContent = Math.floor(current);
        }
    }, 16);
}

/**
 * Typewriter effect
 */
function typeWriter(element, text, speed = 50) {
    element.textContent = '';
    let index = 0;

    const type = () => {
        if (index < text.length) {
            element.textContent += text.charAt(index);
            index++;
            setTimeout(type, speed);
        }
    };

    type();
}

/**
 * Progress bar animation
 */
function animateProgressBar(element, targetValue, duration = 1000) {
    const startValue = 0;
    const increment = (targetValue - startValue) / (duration / 16);
    let current = startValue;

    const animate = () => {
        current += increment;
        if (current >= targetValue) {
            element.style.width = targetValue + '%';
        } else {
            element.style.width = current + '%';
            requestAnimationFrame(animate);
        }
    };

    requestAnimationFrame(animate);
}

/**
 * Parallax effect
 */
function setupParallax(selector, speed = 0.5) {
    const elements = document.querySelectorAll(selector);

    window.addEventListener('scroll', () => {
        elements.forEach(element => {
            const scrollPosition = window.pageYOffset;
            element.style.backgroundPosition = `center ${scrollPosition * speed}px`;
        });
    });
}

/**
 * Smooth scroll to element
 */
function smoothScroll(targetSelector) {
    const target = document.querySelector(targetSelector);
    if (!target) return;

    target.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });
}

/**
 * Add CSS animations to document
 */
function injectAnimationStyles() {
    const style = document.createElement('style');
    style.textContent = `
        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-20px); }
        }
        
        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            25% { transform: translateX(-10px); }
            75% { transform: translateX(10px); }
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        @keyframes glow {
            0%, 100% { box-shadow: 0 0 5px rgba(76, 175, 80, 0.5); }
            50% { box-shadow: 0 0 20px rgba(76, 175, 80, 1); }
        }
        
        @keyframes slideInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes slideInDown {
            from {
                opacity: 0;
                transform: translateY(-30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes slideInLeft {
            from {
                opacity: 0;
                transform: translateX(-30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        @keyframes slideInRight {
            from {
                opacity: 0;
                transform: translateX(30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
    `;
    document.head.appendChild(style);
}

// Initialize animations on page load
document.addEventListener('DOMContentLoaded', injectAnimationStyles);