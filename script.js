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

  // Delegação permite que botões criados dinamicamente também abram o agendamento
  document.addEventListener('click', (event) => {
    const trigger = event.target.closest('[data-open-schedule]');
    if (!trigger) return;
    event.preventDefault();
    openScheduleModal(trigger);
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


  // Localizador interativo de unidades na página inicial
  const interactiveUnitsRoot = $('.interactive-units');
  if (interactiveUnitsRoot) {
    const homeUnits = [
      {
        key: 'maceio',
        city: 'Maceió',
        type: 'Diagnóstico',
        address: 'Rua São Paulo — Tabuleiro do Martins, Maceió/AL',
        shortAddress: 'Rua São Paulo — Tabuleiro do Martins',
        phoneLabel: 'Central de atendimento',
        phone: '(82) 99409-9797',
        phoneHref: 'tel:+5582994099797',
        whatsapp: '(82) 99829-0966',
        whatsappNumber: '5582998290966',
        hours: 'Consulte a agenda semanal',
        services: ['Consultas', 'Laboratório', 'Tomografia', 'Imagem'],
        mapQuery: 'SLAC Centro Médico Maceió Rua São Paulo Tabuleiro do Martins'
      },
      {
        key: 'porto-calvo',
        city: 'Porto Calvo',
        type: 'Matriz',
        address: 'R. Prof. Guedes de Miranda, 04 — Centro, Porto Calvo/AL',
        shortAddress: 'R. Prof. Guedes de Miranda, 04 — Centro',
        phoneLabel: 'Telefone',
        phone: '(82) 3292-2010 / 3292-1229',
        phoneHref: 'tel:+558232922010',
        whatsapp: '(82) 99409-9797',
        whatsappNumber: '5582994099797',
        hours: 'Seg. a sex.: 6h30–17h · Sáb.: 7h–12h',
        services: ['Consultas', 'Laboratório', 'Imagem'],
        mapQuery: 'R. Prof. Guedes de Miranda 04 Porto Calvo AL'
      },
      {
        key: 'maragogi',
        city: 'Maragogi',
        type: 'Unidade',
        address: 'R. José Buarque Sampaio, Maragogi/AL',
        shortAddress: 'R. José Buarque Sampaio',
        phoneLabel: 'Central de atendimento',
        phone: '(82) 99409-9797',
        phoneHref: 'tel:+5582994099797',
        whatsapp: '(82) 99409-9797',
        whatsappNumber: '5582994099797',
        hours: 'Consulte dias e horários',
        services: ['Laboratório', 'Coleta'],
        mapQuery: 'Rua José Buarque Sampaio Maragogi AL'
      },
      {
        key: 'matriz-de-camaragibe',
        city: 'Matriz de Camaragibe',
        type: 'Unidade',
        address: 'R. Dr. Luiz Moreira, 335 — Centro, Matriz de Camaragibe/AL',
        shortAddress: 'R. Dr. Luiz Moreira, 335 — Centro',
        phoneLabel: 'Central de atendimento',
        phone: '(82) 99409-9797',
        phoneHref: 'tel:+5582994099797',
        whatsapp: '(82) 99409-9797',
        whatsappNumber: '5582994099797',
        hours: 'Consulte dias e horários',
        services: ['Laboratório', 'Coleta'],
        mapQuery: 'Rua Dr Luiz Moreira 335 Matriz de Camaragibe AL'
      },
      {
        key: 'porto-de-pedras',
        city: 'Porto de Pedras',
        type: 'Unidade',
        address: 'Ladeira Antônio Francisco Ramos, S/N, Porto de Pedras/AL',
        shortAddress: 'Ladeira Antônio Francisco Ramos, S/N',
        phoneLabel: 'Central de atendimento',
        phone: '(82) 99409-9797',
        phoneHref: 'tel:+5582994099797',
        whatsapp: '(82) 99409-9797',
        whatsappNumber: '5582994099797',
        hours: 'Consulte dias e horários',
        services: ['Laboratório', 'Coleta'],
        mapQuery: 'Ladeira Antônio Francisco Ramos Porto de Pedras AL'
      },
      {
        key: 'sao-luis-do-quitunde',
        city: 'São Luís do Quitunde',
        type: 'Unidade',
        address: 'R. Dr. Coelho Cavalcante, São Luís do Quitunde/AL',
        shortAddress: 'R. Dr. Coelho Cavalcante',
        phoneLabel: 'Central de atendimento',
        phone: '(82) 99409-9797',
        phoneHref: 'tel:+5582994099797',
        whatsapp: '(82) 99409-9797',
        whatsappNumber: '5582994099797',
        hours: 'Consulte dias e horários',
        services: ['Laboratório', 'Coleta'],
        mapQuery: 'Rua Dr Coelho Cavalcante São Luís do Quitunde AL'
      },
      {
        key: 'joaquim-gomes',
        city: 'Joaquim Gomes',
        type: 'Unidade',
        address: 'R. Dr. Teófilo de Barros, 22 — Centro, Joaquim Gomes/AL',
        shortAddress: 'R. Dr. Teófilo de Barros, 22 — Centro',
        phoneLabel: 'Central de atendimento',
        phone: '(82) 99409-9797',
        phoneHref: 'tel:+5582994099797',
        whatsapp: '(82) 99409-9797',
        whatsappNumber: '5582994099797',
        hours: 'Consulte dias e horários',
        services: ['Laboratório', 'Coleta'],
        mapQuery: 'Rua Dr Teófilo de Barros 22 Joaquim Gomes AL'
      },
      {
        key: 'novo-lino',
        city: 'Novo Lino',
        type: 'Unidade',
        address: 'R. do Comércio — Centro, Novo Lino/AL',
        shortAddress: 'R. do Comércio — Centro',
        phoneLabel: 'Central de atendimento',
        phone: '(82) 99409-9797',
        phoneHref: 'tel:+5582994099797',
        whatsapp: '(82) 99409-9797',
        whatsappNumber: '5582994099797',
        hours: 'Consulte dias e horários',
        services: ['Laboratório', 'Coleta'],
        mapQuery: 'Rua do Comércio Novo Lino AL'
      },
      {
        key: 'flexeiras',
        city: 'Flexeiras',
        type: 'Unidade',
        address: 'R. Cel. Alcântara, 35 — Centro, Flexeiras/AL',
        shortAddress: 'R. Cel. Alcântara, 35 — Centro',
        phoneLabel: 'Central de atendimento',
        phone: '(82) 99409-9797',
        phoneHref: 'tel:+5582994099797',
        whatsapp: '(82) 99409-9797',
        whatsappNumber: '5582994099797',
        hours: 'Consulte dias e horários',
        services: ['Laboratório', 'Coleta'],
        mapQuery: 'Rua Coronel Alcântara 35 Flexeiras AL'
      }
    ];

    const interactiveSearch = $('#interactive-unit-search');
    const interactiveFilters = $$('[data-unit-filter]', interactiveUnitsRoot);
    const interactiveTabs = $$('[data-unit-tab]', interactiveUnitsRoot);
    const interactiveGrid = $('#interactive-unit-grid');
    const interactiveEmpty = $('#interactive-units-empty');
    const interactiveShowAll = $('#interactive-units-show-all');
    const featuredBadge = $('#featured-unit-badge');
    const featuredCity = $('#featured-unit-city');
    const featuredAddress = $('#featured-unit-address');
    const featuredPhone = $('#featured-unit-phone');
    const featuredPhoneLabel = $('#featured-unit-phone-label');
    const featuredPhoneValue = $('#featured-unit-phone-value');
    const featuredWhatsapp = $('#featured-unit-whatsapp');
    const featuredWhatsappValue = $('#featured-unit-whatsapp-value');
    const featuredHours = $('#featured-unit-hours');
    const featuredServices = $('#featured-unit-services');
    const featuredSchedule = $('#featured-unit-schedule');
    const featuredMapLink = $('#featured-unit-map-link');
    const featuredMap = $('#featured-unit-map');
    const mapUnitCity = $('#map-unit-city');
    const mapUnitAddress = $('#map-unit-address');
    const mapUnitDetails = $('#map-unit-details');

    let selectedUnitKey = 'maceio';
    let activeServiceFilter = 'todos';
    let showAllInteractiveUnits = false;

    const getUnitByKey = (key) => homeUnits.find((unit) => unit.key === key) || homeUnits[0];
    const getMapUrl = (unit, embed = false) => embed
      ? `https://www.google.com/maps?q=${encodeURIComponent(unit.mapQuery)}&output=embed`
      : `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(unit.mapQuery)}`;

    const badgeClassFor = (type) => {
      const normalized = normalizeText(type);
      if (normalized.includes('matriz')) return 'interactive-unit-card__tag--matriz';
      if (normalized.includes('diagnostico')) return 'interactive-unit-card__tag--diagnostico';
      return '';
    };

    const renderFeaturedUnit = () => {
      const unit = getUnitByKey(selectedUnitKey);
      featuredBadge.textContent = unit.type;
      featuredCity.textContent = unit.city;
      featuredAddress.textContent = unit.address;
      featuredPhone.href = unit.phoneHref;
      featuredPhoneLabel.textContent = unit.phoneLabel;
      featuredPhoneValue.textContent = unit.phone;
      featuredWhatsapp.href = `https://wa.me/${unit.whatsappNumber}?text=${encodeURIComponent(`Olá! Vim pelo site da SLAC e gostaria de informações sobre a unidade de ${unit.city}.`)}`;
      featuredWhatsappValue.textContent = unit.whatsapp;
      featuredHours.textContent = unit.hours;
      featuredServices.innerHTML = unit.services.map((service) => `<span>${service}</span>`).join('');
      featuredSchedule.dataset.unit = unit.city;
      featuredMapLink.href = getMapUrl(unit);
      featuredMap.title = `Mapa da unidade SLAC ${unit.city}`;
      if (featuredMap.dataset.unitKey !== unit.key) {
        featuredMap.src = getMapUrl(unit, true);
        featuredMap.dataset.unitKey = unit.key;
      }
      mapUnitCity.textContent = unit.city;
      mapUnitAddress.textContent = unit.shortAddress;
      mapUnitDetails.href = getMapUrl(unit);

      interactiveTabs.forEach((tab) => {
        const isActive = tab.dataset.unitTab === unit.key;
        tab.classList.toggle('is-active', isActive);
        tab.setAttribute('aria-selected', String(isActive));
      });
    };

    const unitMatchesFilters = (unit) => {
      const query = normalizeText(interactiveSearch?.value || '');
      const searchable = normalizeText(`${unit.city} ${unit.type} ${unit.address} ${unit.services.join(' ')}`);
      const matchesSearch = !query || searchable.includes(query);
      const matchesService = activeServiceFilter === 'todos'
        || unit.services.some((service) => normalizeText(service).includes(activeServiceFilter));
      return matchesSearch && matchesService;
    };

    const renderInteractiveUnitCards = () => {
      if (!interactiveGrid) return;
      const query = normalizeText(interactiveSearch?.value || '');
      const matchingUnits = homeUnits.filter(unitMatchesFilters);
      let cardUnits = matchingUnits.filter((unit) => unit.key !== selectedUnitKey);
      const onlySelectedMatches = matchingUnits.length === 1 && matchingUnits[0].key === selectedUnitKey;
      const visibleUnits = showAllInteractiveUnits ? cardUnits : cardUnits.slice(0, 5);

      interactiveGrid.innerHTML = visibleUnits.map((unit) => `
        <article class="interactive-unit-card" data-interactive-unit-card="${unit.key}">
          <span class="interactive-unit-card__tag ${badgeClassFor(unit.type)}">${unit.type}</span>
          <button class="interactive-unit-card__select" type="button" data-select-interactive-unit="${unit.key}" aria-label="Destacar unidade ${unit.city}">
            <h3>${unit.city}</h3>
            <p class="interactive-unit-card__address">${unit.shortAddress}<br />${unit.city}/AL</p>
          </button>
          <a class="interactive-unit-card__phone" href="${unit.phoneHref}">
            <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.7 19.7 0 0 1-8.6-3.1 19.3 19.3 0 0 1-6-6A19.7 19.7 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 2 .7 2.8a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.2-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2.1z"/></svg>
            ${unit.phone}
          </a>
          <div class="interactive-unit-card__services">${unit.services.map((service) => `<span>${service}</span>`).join('')}</div>
          <div class="interactive-unit-card__actions">
            <button type="button" data-open-schedule data-unit="${unit.city}">
              <svg aria-hidden="true" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 10h18"/></svg>
              Agendar
            </button>
            <a href="${getMapUrl(unit)}" target="_blank" rel="noopener">
              <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0z"/><circle cx="12" cy="10" r="2.5"/></svg>
              Ver mapa
            </a>
          </div>
        </article>
      `).join('');

      if (interactiveEmpty) {
        interactiveEmpty.hidden = cardUnits.length !== 0;
        if (onlySelectedMatches) {
          interactiveEmpty.textContent = 'A unidade encontrada já está em destaque acima.';
        } else if (query || activeServiceFilter !== 'todos') {
          interactiveEmpty.textContent = 'Nenhuma outra unidade encontrada com esses filtros.';
        } else {
          interactiveEmpty.textContent = 'Nenhuma unidade encontrada.';
        }
      }

      if (interactiveShowAll) {
        const needsToggle = cardUnits.length > 5;
        interactiveShowAll.hidden = !needsToggle;
        interactiveShowAll.classList.toggle('is-open', showAllInteractiveUnits);
        interactiveShowAll.innerHTML = showAllInteractiveUnits
          ? 'Mostrar menos unidades <span>⌄</span>'
          : `Ver todas as ${homeUnits.length} unidades <span>⌄</span>`;
      }
    };

    const selectInteractiveUnit = (key, shouldScroll = false) => {
      selectedUnitKey = key;
      renderFeaturedUnit();
      renderInteractiveUnitCards();
      if (shouldScroll) {
        $('#interactive-unit-feature')?.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    };

    interactiveTabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        if (interactiveSearch) interactiveSearch.value = '';
        activeServiceFilter = 'todos';
        interactiveFilters.forEach((filter) => {
          const isActive = filter.dataset.unitFilter === 'todos';
          filter.classList.toggle('is-active', isActive);
          filter.setAttribute('aria-pressed', String(isActive));
        });
        showAllInteractiveUnits = false;
        selectInteractiveUnit(tab.dataset.unitTab);
      });
    });

    interactiveFilters.forEach((filter) => {
      filter.addEventListener('click', () => {
        activeServiceFilter = filter.dataset.unitFilter;
        interactiveFilters.forEach((item) => {
          const isActive = item === filter;
          item.classList.toggle('is-active', isActive);
          item.setAttribute('aria-pressed', String(isActive));
        });
        showAllInteractiveUnits = false;

        const selected = getUnitByKey(selectedUnitKey);
        if (!unitMatchesFilters(selected)) {
          const firstMatch = homeUnits.find(unitMatchesFilters);
          if (firstMatch) selectedUnitKey = firstMatch.key;
        }
        renderFeaturedUnit();
        renderInteractiveUnitCards();
      });
    });

    interactiveSearch?.addEventListener('input', () => {
      showAllInteractiveUnits = false;
      const matches = homeUnits.filter(unitMatchesFilters);
      if (matches.length === 1) {
        selectedUnitKey = matches[0].key;
        renderFeaturedUnit();
      }
      renderInteractiveUnitCards();
    });

    interactiveGrid?.addEventListener('click', (event) => {
      const selectButton = event.target.closest('[data-select-interactive-unit]');
      if (!selectButton) return;
      selectInteractiveUnit(selectButton.dataset.selectInteractiveUnit, true);
    });

    interactiveShowAll?.addEventListener('click', () => {
      showAllInteractiveUnits = !showAllInteractiveUnits;
      renderInteractiveUnitCards();
    });

    renderFeaturedUnit();
    renderInteractiveUnitCards();
  }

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
