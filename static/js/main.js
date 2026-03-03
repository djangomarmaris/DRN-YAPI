/* =====================================================
   YapıTek İnşaat - Main JavaScript
   ===================================================== */

document.addEventListener('DOMContentLoaded', () => {

    // === Preloader ===
    const preloader = document.getElementById('preloader');
    window.addEventListener('load', () => {
        setTimeout(() => preloader.classList.add('hidden'), 800);
    });
    setTimeout(() => preloader.classList.add('hidden'), 3000);

    // === AOS Init ===
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 800,
            easing: 'ease-out-cubic',
            once: true,
            offset: 80,
        });
    }

    // === Header Scroll ===
    const header = document.getElementById('main-header');
    window.addEventListener('scroll', () => {
        header.classList.toggle('scrolled', window.scrollY > 80);
    });

    // === Mobile Menu ===
    const mobileToggle = document.getElementById('mobileToggle');
    const mobileMenu = document.getElementById('mobileMenu');
    if (mobileToggle && mobileMenu) {
        mobileToggle.addEventListener('click', () => {
            mobileToggle.classList.toggle('active');
            mobileMenu.classList.toggle('active');
            document.body.style.overflow = mobileMenu.classList.contains('active') ? 'hidden' : '';
        });
        mobileMenu.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                mobileToggle.classList.remove('active');
                mobileMenu.classList.remove('active');
                document.body.style.overflow = '';
            });
        });
    }

    // === Counter Animation ===
    const counters = document.querySelectorAll('.stat-number[data-count]');
    const counterObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const el = entry.target;
                animateCounter(el, parseInt(el.dataset.count));
                counterObserver.unobserve(el);
            }
        });
    }, { threshold: 0.5 });
    counters.forEach(c => counterObserver.observe(c));

    function animateCounter(el, target) {
        const duration = 2000;
        const start = performance.now();
        function update(now) {
            const progress = Math.min((now - start) / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3);
            el.textContent = Math.floor(eased * target).toLocaleString('tr-TR');
            if (progress < 1) {
                requestAnimationFrame(update);
            } else {
                el.textContent = target.toLocaleString('tr-TR') + '+';
            }
        }
        requestAnimationFrame(update);
    }

    // === Testimonial Slider ===
    const slider = document.getElementById('testimonialSlider');
    if (slider) {
        const cards = slider.querySelectorAll('.testimonial-card');
        const dotsContainer = document.getElementById('sliderDots');
        const prevBtn = document.getElementById('prevTestimonial');
        const nextBtn = document.getElementById('nextTestimonial');
        let currentSlide = 0;
        let autoPlay;

        cards.forEach((_, i) => {
            const dot = document.createElement('div');
            dot.className = `dot ${i === 0 ? 'active' : ''}`;
            dot.addEventListener('click', () => { goToSlide(i); resetAuto(); });
            dotsContainer.appendChild(dot);
        });

        function goToSlide(i) {
            cards[currentSlide].classList.remove('active');
            dotsContainer.children[currentSlide].classList.remove('active');
            currentSlide = (i + cards.length) % cards.length;
            cards[currentSlide].classList.add('active');
            dotsContainer.children[currentSlide].classList.add('active');
        }

        prevBtn?.addEventListener('click', () => { goToSlide(currentSlide - 1); resetAuto(); });
        nextBtn?.addEventListener('click', () => { goToSlide(currentSlide + 1); resetAuto(); });

        function startAuto() { autoPlay = setInterval(() => goToSlide(currentSlide + 1), 5000); }
        function resetAuto() { clearInterval(autoPlay); startAuto(); }
        if (cards.length > 1) startAuto();
    }

    // === Back to Top ===
    const backToTop = document.getElementById('backToTop');
    if (backToTop) {
        window.addEventListener('scroll', () => {
            backToTop.classList.toggle('visible', window.scrollY > 600);
        });
        backToTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
    }

    // === Contact Form (AJAX) ===
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const btn = contactForm.querySelector('.form-submit .btn');
            const msgEl = document.getElementById('formMessage');
            const originalText = btn.innerHTML;

            btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Gönderiliyor...';
            btn.disabled = true;
            msgEl.className = 'form-message';
            msgEl.style.display = 'none';

            const data = {
                name: contactForm.querySelector('[name="name"]').value,
                email: contactForm.querySelector('[name="email"]').value,
                phone: contactForm.querySelector('[name="phone"]')?.value || '',
                subject: contactForm.querySelector('[name="subject"]').value,
                message: contactForm.querySelector('[name="message"]').value,
                service: contactForm.querySelector('[name="service"]')?.value || '',
            };

            try {
                const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]')?.value || '';
                const response = await fetch(contactForm.action, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': csrfToken,
                    },
                    body: JSON.stringify(data),
                });

                const result = await response.json();

                if (result.success) {
                    msgEl.className = 'form-message success';
                    msgEl.textContent = result.message;
                    msgEl.style.display = 'block';
                    contactForm.reset();
                } else {
                    msgEl.className = 'form-message error';
                    msgEl.textContent = result.error || 'Bir hata oluştu.';
                    msgEl.style.display = 'block';
                }
            } catch (err) {
                msgEl.className = 'form-message error';
                msgEl.textContent = 'Bağlantı hatası, lütfen tekrar deneyin.';
                msgEl.style.display = 'block';
            } finally {
                btn.innerHTML = originalText;
                btn.disabled = false;
            }
        });
    }

    // === Smooth scroll for anchor links ===
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // === Parallax-like effects on scroll ===
    const parallaxElements = document.querySelectorAll('.hero-pattern');
    window.addEventListener('scroll', () => {
        const scrollY = window.scrollY;
        parallaxElements.forEach(el => {
            el.style.transform = `translate(${scrollY * 0.02}px, ${scrollY * 0.02}px)`;
        });
    });
});
