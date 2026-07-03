document.addEventListener('DOMContentLoaded', function () {
    const navbar = document.querySelector('.navbar');
    const navLinks = Array.from(document.querySelectorAll('.navbar-nav .nav-link'));
    const navbarCollapse = document.querySelector('.navbar-collapse');

    const syncNavbarState = function () {
        if (!navbar) return;
        if (window.scrollY > 30) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    };

    syncNavbarState();
    window.addEventListener('scroll', syncNavbarState, { passive: true });

    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (event) {
            const href = anchor.getAttribute('href');
            if (!href || href === '#') return;

            const target = document.querySelector(href);
            if (!target) return;

            event.preventDefault();
            const y = target.getBoundingClientRect().top + window.scrollY - 90;
            window.scrollTo({ top: y, behavior: 'smooth' });
        });
    });

    navLinks.forEach(function (link) {
        link.addEventListener('click', function () {
            if (!navbarCollapse) return;
            if (window.innerWidth < 992 && navbarCollapse.classList.contains('show')) {
                const collapse = bootstrap.Collapse.getOrCreateInstance(navbarCollapse);
                collapse.hide();
            }
        });
    });

    const revealItems = document.querySelectorAll('.reveal-up');
    if (revealItems.length) {
        const revealObserver = new IntersectionObserver(function (entries, obs) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('is-visible');
                    obs.unobserve(entry.target);
                }
            });
        }, { threshold: 0.14 });

        revealItems.forEach(function (item) {
            revealObserver.observe(item);
        });
    }

    const sections = document.querySelectorAll('main section[id]');
    if (sections.length && navLinks.length) {
        const sectionObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                const id = entry.target.getAttribute('id');
                navLinks.forEach(function (link) {
                    const isActive = link.getAttribute('href') === '#' + id;
                    link.classList.toggle('active', isActive);
                });
            });
        }, { threshold: 0.4 });

        sections.forEach(function (section) {
            sectionObserver.observe(section);
        });
    }

    const counters = document.querySelectorAll('[data-counter]');
    if (counters.length) {
        const counterObserver = new IntersectionObserver(function (entries, obs) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;

                const el = entry.target;
                // Soporta valores con coma decimal (ej: 4,9) además de punto.
                const rawValue = (el.getAttribute('data-counter') || '').trim();
                const normalized = rawValue.replace(/\s/g, '').replace(',', '.');
                const target = Number(normalized) || 0;
                const duration = 1100;
                const startTime = performance.now();

                const tick = function (now) {
                    const progress = Math.min((now - startTime) / duration, 1);
                    const current = target % 1 === 0
                        ? Math.floor(progress * target)
                        : (progress * target).toFixed(1);
                    el.textContent = current;
                    if (progress < 1) {
                        requestAnimationFrame(tick);
                    }
                };

                requestAnimationFrame(tick);
                obs.unobserve(el);
            });
        }, { threshold: 0.5 });

        counters.forEach(function (counter) {
            counterObserver.observe(counter);
        });
    }
});
