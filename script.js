(() => {
  'use strict';

  const $ = (selector, scope = document) => scope.querySelector(selector);
  const $$ = (selector, scope = document) => [...scope.querySelectorAll(selector)];

  const normalizeText = (value = '') => value
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLocaleLowerCase('pt-BR')
    .trim();

  const whatsappByUnit = {
    'Maceió': '5582998290966'
  };

  const getWhatsappForUnit = (unit) => whatsappByUnit[unit] || '5582994099797';
  const openWhatsapp = (phone, message) => {
    const url = `https://wa.me/${phone}?text=${encodeURIComponent(message)}`;
    window.open(url, '_blank', 'noopener,noreferrer');
  };

  // Ano automático
  $$('[data-current-year]').forEach((element) => {
    element.textContent = String(new Date().getFullYear());
  });

  // Cabeçalho e menu mobile
  const header = $('.site-header');
  const menuButton = $('.menu-button');
  const mobileMenu = $('.mobile-menu');

  const syncHeader = () => {
    if (header) header.classList.toggle('scrolled', window.scrollY > 10);
  };
  syncHeader();
  window.addEventListener('scroll', syncHeader, { passive: true });

  if (menuButton && mobileMenu) {
    menuButton.addEventListener('click', () => {
      const isOpen = menuButton.getAttribute('aria-expanded') === 'true';
      menuButton.setAttribute('aria-expanded', String(!isOpen));
      mobileMenu.hidden = isOpen;
    });

    $$('a, button', mobileMenu).forEach((item) => {
      item.addEventListener('click', () => {
        menuButton.setAttribute('aria-expanded', 'false');
        mobileMenu.hidden = true;
      });
    });
  }

  // Modal de agendamento
  const modal = $('#schedule-modal');
  const scheduleForm = $('#schedule-form');
  const unitSelect = $('#schedule-unit');
  const serviceSelect = $('#schedule-service');

  const openScheduleModal = (trigger) => {
    if (!modal || !unitSelect || !serviceSelect) return;

    const selectedUnit = trigger?.dataset.unit;
    const selectedService = trigger?.dataset.service;

    if (selectedUnit) unitSelect.value = selectedUnit;

    serviceSelect.dataset.customService = '';
    if (selectedService) {
      const exactOption = [...serviceSelect.options].find((option) =>
        normalizeText(option.textContent) === normalizeText(selectedService)
      );
      if (exactOption) {
        serviceSelect.value = exactOption.value;
      } else {
        serviceSelect.value = 'Consulta médica';
        serviceSelect.dataset.customService = selectedService;
      }
    }

    if (typeof modal.showModal === 'function') {
      modal.showModal();
      document.body.classList.add('modal-open');
      window.setTimeout(() => unitSelect.focus(), 50);
    }
  };

  const closeScheduleModal = () => {
    if (!modal) return;
    modal.close();
    document.body.classList.remove('modal-open');
  };

  $$('[data-open-schedule]').forEach((button) => {
    button.addEventListener('click', () => openScheduleModal(button));
  });

  $('[data-close-modal]')?.addEventListener('click', closeScheduleModal);

  modal?.addEventListener('click', (event) => {
    if (event.target === modal) closeScheduleModal();
  });

  modal?.addEventListener('close', () => {
    document.body.classList.remove('modal-open');
  });

  serviceSelect?.addEventListener('change', () => {
    serviceSelect.dataset.customService = '';
  });

  scheduleForm?.addEventListener('submit', (event) => {
    event.preventDefault();
    if (!scheduleForm.reportValidity() || !unitSelect || !serviceSelect) return;

    const unit = unitSelect.value;
    const service = serviceSelect.dataset.customService || serviceSelect.value;
    const message = `Olá! Vim pelo site da SLAC. Gostaria de informações para agendar ${service} na unidade de ${unit}.`;
    openWhatsapp(getWhatsappForUnit(unit), message);
  });

  // Busca de unidades — funciona na home e na página dedicada
  const unitSearch = $('#unit-search');
  const unitCards = $$('.unit-card, .location-card');
  const unitNoResults = $('#no-results');
  const showAllButton = $('#show-all-units');
  let allUnitsVisible = false;

  const filterUnits = () => {
    if (!unitSearch || unitCards.length === 0) return;

    const query = normalizeText(unitSearch.value);
    let visibleCount = 0;

    unitCards.forEach((card) => {
      const city = normalizeText(card.dataset.city || card.textContent);
      const matches = city.includes(query);
      const isExtraHomeCard = card.classList.contains('extra-unit');
      const hideExtra = !query && !allUnitsVisible && isExtraHomeCard;
      card.hidden = !matches || hideExtra;
      if (!card.hidden) visibleCount += 1;
    });

    if (unitNoResults) unitNoResults.hidden = visibleCount !== 0;
  };

  unitSearch?.addEventListener('input', filterUnits);

  showAllButton?.addEventListener('click', () => {
    allUnitsVisible = !allUnitsVisible;
    if (unitSearch) unitSearch.value = '';
    filterUnits();
    showAllButton.textContent = allUnitsVisible
      ? 'Mostrar menos unidades'
      : 'Ver todas as 9 unidades';

    if (!allUnitsVisible) {
      $('#unidades')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });

  // Busca de especialidades
  const specialtySearch = $('#specialty-search');
  const specialtyCards = $$('.specialty-card');
  const specialtyNoResults = $('#specialty-no-results');

  specialtySearch?.addEventListener('input', () => {
    const query = normalizeText(specialtySearch.value);
    let visibleCount = 0;

    specialtyCards.forEach((card) => {
      const content = normalizeText(`${card.dataset.specialty || ''} ${card.textContent}`);
      const matches = content.includes(query);
      card.hidden = !matches;
      if (matches) visibleCount += 1;
    });

    if (specialtyNoResults) specialtyNoResults.hidden = visibleCount !== 0;
  });

  // Formulário de contato que gera mensagem no WhatsApp
  const contactForm = $('#contact-whatsapp-form');
  contactForm?.addEventListener('submit', (event) => {
    event.preventDefault();
    if (!contactForm.reportValidity()) return;

    const name = $('#contact-name')?.value.trim();
    const unit = $('#contact-unit')?.value;
    const subject = $('#contact-subject')?.value;
    const details = $('#contact-message')?.value.trim();

    const lines = [
      `Olá! Meu nome é ${name}. Vim pelo site da SLAC.`,
      `Unidade de interesse: ${unit}.`,
      `Assunto: ${subject}.`
    ];
    if (details) lines.push(`Mensagem: ${details}`);

    openWhatsapp(getWhatsappForUnit(unit), lines.join('\n'));
  });

  // FAQ: mantém um item aberto por vez
  $$('.accordion details').forEach((detail) => {
    detail.addEventListener('toggle', () => {
      if (!detail.open) return;
      $$('.accordion details').forEach((other) => {
        if (other !== detail) other.removeAttribute('open');
      });
    });
  });

  // Animações progressivas e fallback para navegadores antigos
  const revealElements = $$('.reveal');
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -30px' });

    revealElements.forEach((element) => observer.observe(element));
  } else {
    revealElements.forEach((element) => element.classList.add('is-visible'));
  }

  // Consentimento simples — nenhuma ferramenta de marketing é carregada nesta versão
  const cookieBanner = $('[data-cookie-banner]');
  const cookieKey = 'slac-cookie-notice-v1';
  try {
    if (cookieBanner && !localStorage.getItem(cookieKey)) cookieBanner.hidden = false;
  } catch {
    if (cookieBanner) cookieBanner.hidden = false;
  }

  $('[data-accept-cookies]')?.addEventListener('click', () => {
    try { localStorage.setItem(cookieKey, 'accepted'); } catch { /* armazenamento indisponível */ }
    if (cookieBanner) cookieBanner.hidden = true;
  });
})();
