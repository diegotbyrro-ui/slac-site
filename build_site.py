from pathlib import Path
from html import escape

ROOT = Path(__file__).parent

SVG = {
    'arrow': '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    'pin': '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    'phone': '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.7 19.7 0 0 1-8.6-3.1 19.3 19.3 0 0 1-6-6A19.7 19.7 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 2 .7 2.8a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.2-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2.1z"/></svg>',
    'whatsapp': '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20 15.5A8.4 8.4 0 0 1 12.4 20a8.5 8.5 0 0 1-4.2-1.1L4 20l1.1-4A8.5 8.5 0 1 1 20 15.5z"/><path d="M9 9.5c.5 2 2 3.5 4 4l1.3-1.1c.2-.2.5-.2.7-.1l2 .9"/></svg>',
    'lab': '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M9 3h6M10 3v6l-5 8a3 3 0 0 0 2.6 4.5h8.8A3 3 0 0 0 19 17l-5-8V3"/><path d="M7.5 15h9"/></svg>',
    'image': '<svg aria-hidden="true" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 16l3-4 3 2 4-6M7 8h.01"/></svg>',
    'doctor': '<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="7" r="4"/><path d="M5.5 21a6.5 6.5 0 0 1 13 0M9 14.5V18l3 2 3-2v-3.5"/></svg>',
    'search': '<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
    'clock': '<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    'check': '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M5 12l4 4L19 6"/></svg>',
}

UNITS = [
    dict(city='Porto Calvo', badge='Matriz', address='R. Prof. Guedes de Miranda, 04 — Centro', cep='Porto Calvo/AL — 57900-000', phone='(82) 3292-2010 / 3292-1229', phone_href='tel:+558232922010', whatsapp='(82) 99409-9797', wa='5582994099797', hours='Seg. a sex.: 6h30 às 17h · Sáb.: 7h às 12h', services=['Consultas', 'Laboratório', 'Imagem']),
    dict(city='Maceió', badge='Diagnóstico', address='Rua São Paulo — Tabuleiro do Martins', cep='Maceió/AL — consulte o número com a unidade', phone='', phone_href='', whatsapp='(82) 99829-0966', wa='5582998290966', hours='Atendimentos conforme agenda da unidade', services=['Consultas', 'Laboratório', 'Tomografia', 'Imagem']),
    dict(city='Maragogi', badge='Unidade', address='R. José Buarque Sampaio', cep='Maragogi/AL — 57955-000', phone='', phone_href='', whatsapp='Central: (82) 99409-9797', wa='5582994099797', hours='Consulte dias e horários pelo WhatsApp', services=['Laboratório', 'Coleta']),
    dict(city='Matriz de Camaragibe', badge='Unidade', address='R. Dr. Luiz Moreira, 335 — Centro', cep='Matriz de Camaragibe/AL — 57910-000', phone='', phone_href='', whatsapp='Central: (82) 99409-9797', wa='5582994099797', hours='Consulte dias e horários pelo WhatsApp', services=['Laboratório', 'Coleta']),
    dict(city='Porto de Pedras', badge='Unidade', address='Ladeira Antônio Francisco Ramos, S/N', cep='Porto de Pedras/AL', phone='', phone_href='', whatsapp='Central: (82) 99409-9797', wa='5582994099797', hours='Consulte dias e horários pelo WhatsApp', services=['Laboratório', 'Coleta']),
    dict(city='Joaquim Gomes', badge='Unidade', address='R. Dr. Teófilo de Barros, 22 — Centro', cep='Joaquim Gomes/AL — 57980-000', phone='', phone_href='', whatsapp='Central: (82) 99409-9797', wa='5582994099797', hours='Consulte dias e horários pelo WhatsApp', services=['Laboratório', 'Coleta']),
    dict(city='Novo Lino', badge='Unidade', address='R. do Comércio — Centro', cep='Novo Lino/AL — 57970-000', phone='', phone_href='', whatsapp='Central: (82) 99409-9797', wa='5582994099797', hours='Consulte dias e horários pelo WhatsApp', services=['Laboratório', 'Coleta']),
    dict(city='São Luís do Quitunde', badge='Unidade', address='R. Dr. Coelho Cavalcante', cep='São Luís do Quitunde/AL — 57920-000', phone='', phone_href='', whatsapp='Central: (82) 99409-9797', wa='5582994099797', hours='Consulte dias e horários pelo WhatsApp', services=['Laboratório', 'Coleta']),
    dict(city='Flexeiras', badge='Unidade', address='R. Cel. Alcântara, 35 — Centro', cep='Flexeiras/AL — 57995-000', phone='', phone_href='', whatsapp='Central: (82) 99409-9797', wa='5582994099797', hours='Consulte dias e horários pelo WhatsApp', services=['Laboratório', 'Coleta']),
]

SPECIALTIES = [
    ('Clínico geral', 'Avaliação inicial, acompanhamento e orientação para diferentes necessidades de saúde.'),
    ('Cardiologia', 'Cuidado clínico direcionado à saúde do coração e do sistema cardiovascular.'),
    ('Dermatologia', 'Avaliação de alterações da pele, cabelos e unhas.'),
    ('Endocrinologia', 'Acompanhamento de alterações hormonais, metabólicas e da tireoide.'),
    ('Gastroenterologia', 'Investigação e acompanhamento do aparelho digestivo.'),
    ('Ginecologia', 'Cuidado integral da saúde da mulher em diferentes fases da vida.'),
    ('Neurologia', 'Avaliação de condições relacionadas ao cérebro, nervos e sistema neurológico.'),
    ('Oftalmologia', 'Avaliação da visão e acompanhamento da saúde ocular.'),
    ('Ortopedia', 'Diagnóstico e acompanhamento de dores, lesões e alterações musculoesqueléticas.'),
    ('Otorrinolaringologia', 'Cuidado com ouvidos, nariz, garganta, voz e equilíbrio.'),
    ('Pediatria', 'Acompanhamento da saúde e do desenvolvimento de crianças e adolescentes.'),
    ('Psicologia', 'Acolhimento e acompanhamento da saúde emocional.'),
    ('Urologia', 'Avaliação do sistema urinário e da saúde masculina.'),
    ('Odontologia', 'Prevenção, avaliação e cuidado com a saúde bucal.'),
]

LAB_EXAMS = ['Hemograma', 'Glicemia', 'Perfil lipídico', 'Função renal', 'Função hepática', 'Exames hormonais', 'Exames de urina', 'Exames preventivos', 'Testes rápidos', 'Exames ocupacionais']
IMAGE_EXAMS = ['Tomografia de crânio', 'Tomografia dos seios da face', 'Tomografia de órbitas', 'Tomografia de mastoides e ouvidos', 'Tomografia de articulações', 'Tomografia da coluna cervical', 'Tomografia da coluna torácica', 'Tomografia da coluna lombar', 'Ultrassonografia', 'Outros exames de imagem conforme unidade']

NAV = [
    ('Serviços', 'servicos.html'),
    ('Especialidades', 'especialidades.html'),
    ('Unidades', 'unidades.html'),
    ('A SLAC', 'sobre.html'),
    ('Contato', 'contato.html'),
]


def header(active=''):
    links = ''.join(f'<a href="{href}" class="{"active" if label == active else ""}" {"aria-current=\"page\"" if label == active else ""}>{label}</a>' for label, href in NAV)
    mobile = ''.join(f'<a href="{href}" class="{"active" if label == active else ""}">{label}</a>' for label, href in NAV)
    return f'''<a class="skip-link" href="#conteudo">Ir para o conteúdo</a>
  <div class="topbar">
    <div class="container topbar__inner">
      <p><span class="status-dot"></span> Atendimento em diferentes cidades de Alagoas</p>
      <a href="https://portal.softeasy.com.br/" target="_blank" rel="noopener">{SVG['check']} Resultado de exames</a>
    </div>
  </div>
  <header class="site-header">
    <div class="container nav-wrap">
      <a class="brand" href="index.html" aria-label="SLAC — página inicial"><img src="assets/logo-slac-transparent.png" alt="SLAC Centro Médico Diagnóstico e Análises Clínicas" /></a>
      <nav class="desktop-nav" aria-label="Navegação principal">{links}</nav>
      <div class="nav-actions">
        <a class="button button--ghost desktop-only" href="https://portal.softeasy.com.br/" target="_blank" rel="noopener">Resultados</a>
        <button class="button button--primary desktop-only" data-open-schedule>Agendar atendimento {SVG['arrow']}</button>
        <button class="menu-button" aria-label="Abrir menu" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span><span></span></button>
      </div>
    </div>
    <div class="mobile-menu" id="mobile-menu" hidden><div class="container mobile-menu__inner">{mobile}<a href="https://portal.softeasy.com.br/" target="_blank" rel="noopener">Resultado de exames</a><button class="button button--primary" data-open-schedule>Agendar atendimento</button></div></div>
  </header>'''


def footer():
    return f'''<footer class="footer">
    <div class="container footer__grid">
      <div class="footer__brand">
        <img src="assets/logo-slac-transparent.png" alt="SLAC" />
        <p>Centro Médico Diagnóstico e Análises Clínicas. Cuidado, tecnologia e proximidade para a saúde de Alagoas.</p>
        <div class="footer-socials">
          <a href="https://www.instagram.com/slaccentromedico/" target="_blank" rel="noopener" class="social-link" aria-label="Instagram da SLAC Porto Calvo"><svg aria-hidden="true" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".7" fill="currentColor" stroke="none"/></svg></a>
          <a href="https://www.instagram.com/slacmaceio/" target="_blank" rel="noopener" class="social-link" aria-label="Instagram da SLAC Maceió"><svg aria-hidden="true" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".7" fill="currentColor" stroke="none"/></svg></a>
        </div>
      </div>
      <div><h3>Navegação</h3><a href="servicos.html">Serviços</a><a href="especialidades.html">Especialidades</a><a href="unidades.html">Unidades</a><a href="sobre.html">Conheça a SLAC</a><a href="contato.html">Contato</a></div>
      <div><h3>Atendimento</h3><button data-open-schedule>Agendar atendimento</button><a href="https://portal.softeasy.com.br/" target="_blank" rel="noopener">Resultado de exames</a><a href="contato.html#duvidas">Dúvidas frequentes</a></div>
      <div><h3>Contatos principais</h3><p><strong>Porto Calvo</strong><br />R. Prof. Guedes de Miranda, 04</p><a href="tel:+558232922010">(82) 3292-2010 / 3292-1229</a><a href="https://wa.me/5582994099797" target="_blank" rel="noopener">WhatsApp: (82) 99409-9797</a><p class="footer-unit"><strong>Maceió</strong><br />Rua São Paulo — Tabuleiro</p><a href="https://wa.me/5582998290966" target="_blank" rel="noopener">WhatsApp: (82) 99829-0966</a></div>
    </div>
    <div class="container footer__bottom"><p>© <span data-current-year>2026</span> SLAC Centro Médico. Todos os direitos reservados.</p><div><a href="https://slaccentromedico.com.br/politica-de-privacidade/" target="_blank" rel="noopener">Política de privacidade</a><a href="https://slaccentromedico.com.br/politica-de-cookies-br/" target="_blank" rel="noopener">Política de cookies</a></div></div>
  </footer>
  <button class="whatsapp-float" data-open-schedule aria-label="Agendar pelo WhatsApp">{SVG['whatsapp']}</button>
  {schedule_modal()}
  <div class="cookie-banner" data-cookie-banner hidden><p>Usamos apenas recursos essenciais nesta versão do site. Consulte nossa política para entender como os dados são tratados.</p><div><a href="https://slaccentromedico.com.br/politica-de-cookies-br/" target="_blank" rel="noopener">Saiba mais</a><button type="button" data-accept-cookies>Entendi</button></div></div>'''


def schedule_modal():
    unit_options = ''.join(f'<option>{escape(u["city"])}</option>' for u in UNITS)
    services = ['Consulta médica', 'Exames laboratoriais', 'Diagnóstico por imagem', 'Tomografia', 'Ultrassonografia', 'Informações sobre convênios', 'Outro atendimento']
    service_options = ''.join(f'<option>{s}</option>' for s in services)
    return f'''<dialog class="schedule-modal" id="schedule-modal">
    <button class="modal-close" aria-label="Fechar janela" data-close-modal>×</button>
    <div class="modal-header"><span class="modal-icon">{SVG['whatsapp']}</span><div><small>Atendimento SLAC</small><h2>Vamos direcionar você</h2></div></div>
    <p>Selecione a unidade e o serviço. Ao continuar, uma mensagem pronta será aberta no WhatsApp.</p>
    <form id="schedule-form"><label for="schedule-unit">Unidade</label><select id="schedule-unit" required><option value="">Escolha a cidade</option>{unit_options}</select><label for="schedule-service">O que você procura?</label><select id="schedule-service" required><option value="">Escolha o atendimento</option>{service_options}</select><button class="button button--whatsapp button--large" type="submit">Continuar no WhatsApp {SVG['arrow']}</button></form>
    <small class="modal-note">Maceió é direcionada ao WhatsApp próprio da unidade. As demais cidades são encaminhadas à central da SLAC.</small>
  </dialog>'''


def document(title, description, active, body, canonical):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="description" content="{escape(description)}" />
  <meta name="theme-color" content="#176fbd" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{escape(title)}" />
  <meta property="og:description" content="{escape(description)}" />
  <meta property="og:image" content="assets/logo-slac.png" />
  <link rel="canonical" href="https://slaccentromedico.com.br/{canonical}" />
  <link rel="icon" href="assets/logo-slac-transparent.png" type="image/png" />
  <link rel="manifest" href="manifest.webmanifest" />
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  {header(active)}
  <main id="conteudo">{body}</main>
  {footer()}
  <script src="script.js" defer></script>
</body>
</html>'''


def inner_hero(eyebrow, title, text, image='assets/medico.png', image_alt='Equipe e estrutura da SLAC'):
    return f'''<section class="inner-hero"><div class="inner-hero__orb"></div><div class="container inner-hero__grid"><div class="inner-hero__copy reveal"><div class="eyebrow"><span></span>{eyebrow}</div><h1>{title}</h1><p>{text}</p><div class="inner-hero__actions"><button class="button button--primary button--large" data-open-schedule>Agendar atendimento {SVG['arrow']}</button><a class="button button--soft button--large" href="unidades.html">Encontrar uma unidade</a></div></div><div class="inner-hero__visual reveal reveal--delay"><div class="inner-hero__image"><img src="{image}" alt="{image_alt}" /></div><div class="inner-hero__badge"><strong>Desde 2011</strong><span>Cuidado próximo em Alagoas</span></div></div></div></section>'''


def cta():
    return f'''<section class="cta-section"><div class="container cta-card reveal"><div class="cta-card__orb cta-card__orb--one"></div><div class="cta-card__copy"><span>Atendimento simples e rápido</span><h2>Fale com a SLAC pelo WhatsApp.</h2><p>Escolha a unidade e o serviço para ser direcionado ao canal correto.</p></div><button class="button button--white button--large" data-open-schedule>Agendar atendimento {SVG['arrow']}</button></div></section>'''


def services_page():
    service_cards = f'''<section class="section"><div class="container"><div class="section-heading section-heading--center reveal"><div class="eyebrow"><span></span>Principais áreas</div><h2>Serviços organizados para facilitar sua jornada.</h2><p>Consulte a disponibilidade na unidade desejada antes de se deslocar.</p></div><div class="feature-grid">
      <article class="feature-card reveal"><span class="feature-card__icon">{SVG['lab']}</span><h3>Exames laboratoriais</h3><p>Coleta e análises clínicas com orientação sobre preparo e acesso digital aos resultados.</p><button class="text-link" data-open-schedule data-service="Exames laboratoriais">Agendar exames {SVG['arrow']}</button></article>
      <article class="feature-card reveal"><span class="feature-card__icon">{SVG['image']}</span><h3>Diagnóstico por imagem</h3><p>Exames de imagem para auxiliar a investigação clínica e o acompanhamento médico.</p><button class="text-link" data-open-schedule data-service="Diagnóstico por imagem">Consultar disponibilidade {SVG['arrow']}</button></article>
      <article class="feature-card reveal"><span class="feature-card__icon">{SVG['doctor']}</span><h3>Consultas médicas</h3><p>Diferentes especialidades com agenda variável conforme a cidade e a unidade.</p><button class="text-link" data-open-schedule data-service="Consulta médica">Agendar consulta {SVG['arrow']}</button></article>
    </div></div></section>'''
    def chips(items): return ''.join(f'<li>{SVG["check"]}<span>{escape(item)}</span></li>' for item in items)
    details = f'''<section class="section section--soft"><div class="container service-detail-grid"><article class="service-detail reveal"><div class="service-detail__media"><img src="assets/laboratorio.jpg" alt="Profissional realizando análise laboratorial" /></div><div class="service-detail__content"><div class="eyebrow"><span></span>Análises clínicas</div><h2>Exames laboratoriais</h2><p>A equipe orienta sobre preparo, documentos necessários e prazo de resultado conforme o exame solicitado.</p><ul class="service-list">{chips(LAB_EXAMS)}</ul><button class="button button--primary" data-open-schedule data-service="Exames laboratoriais">Solicitar informações</button></div></article><article class="service-detail service-detail--reverse reveal"><div class="service-detail__media"><img src="assets/ultrassom.jpg" alt="Equipamento utilizado em exames de imagem" /></div><div class="service-detail__content"><div class="eyebrow"><span></span>Medicina diagnóstica</div><h2>Exames de imagem</h2><p>A disponibilidade varia entre as unidades. Confirme previamente o exame, preparo e documentação necessária.</p><ul class="service-list">{chips(IMAGE_EXAMS)}</ul><button class="button button--primary" data-open-schedule data-service="Diagnóstico por imagem">Consultar agenda</button></div></article></div></section>'''
    notice = '''<section class="section"><div class="container info-panel reveal"><div><span class="info-panel__icon">!</span><div><h2>Antes de realizar seu exame</h2><p>Confirme se há necessidade de jejum, suspensão de medicamentos, acompanhante, autorização do convênio ou solicitação médica. As orientações podem variar conforme o procedimento.</p></div></div><button class="button button--soft" data-open-schedule>Receber orientação</button></div></section>'''
    body = inner_hero('Exames e consultas', 'Cuidado completo em diferentes etapas da sua saúde.', 'Encontre consultas, exames laboratoriais e diagnóstico por imagem em uma rede regional preparada para orientar você.', 'assets/ultrassom.jpg', 'Estrutura para exames de imagem da SLAC') + service_cards + details + notice + cta()
    return document('Serviços e exames | SLAC Centro Médico', 'Conheça os serviços da SLAC: consultas médicas, exames laboratoriais, tomografia, ultrassonografia e diagnóstico por imagem.', 'Serviços', body, 'servicos/')


def specialties_page():
    cards = ''.join(f'''<article class="specialty-card reveal" data-specialty="{escape(name.lower())}"><span class="specialty-card__icon">{SVG['doctor']}</span><h2>{escape(name)}</h2><p>{escape(desc)}</p><button class="text-link" data-open-schedule data-service="{escape(name)}">Consultar agenda {SVG['arrow']}</button></article>''' for name, desc in SPECIALTIES)
    body = inner_hero('Especialidades médicas', 'Profissionais para cuidar de você e da sua família.', 'A agenda de especialidades varia por unidade. Use a busca abaixo e fale com a equipe para confirmar cidade, profissional e horário.', 'assets/oftalmo.jpg', 'Atendimento médico especializado na SLAC')
    body += f'''<section class="section"><div class="container"><div class="catalog-toolbar reveal"><div><h2>Encontre uma especialidade</h2><p>Digite o nome da área que você procura.</p></div><label class="search-field">{SVG['search']}<input type="search" id="specialty-search" placeholder="Ex.: cardiologia" aria-label="Buscar especialidade" /></label></div><div class="specialty-grid" id="specialty-grid">{cards}</div><p class="no-results" id="specialty-no-results" hidden>Nenhuma especialidade encontrada.</p><div class="availability-note reveal"><strong>Importante:</strong> a disponibilidade de profissionais e dias de atendimento deve ser confirmada diretamente com cada unidade.</div></div></section>''' + cta()
    return document('Especialidades médicas | SLAC Centro Médico', 'Consulte as especialidades médicas disponíveis na rede SLAC e fale com a equipe para confirmar a agenda da sua unidade.', 'Especialidades', body, 'especialidades/')


def unit_card(u):
    search = u['city'].lower().replace('ã','a').replace('á','a').replace('ç','c').replace('í','i').replace('ó','o').replace('ú','u')
    map_query = '+'.join((u['address'] + ' ' + u['city'] + ' AL').replace('—',' ').replace(',','').split())
    phone = f'<a href="{u["phone_href"]}">{SVG["phone"]}<span><small>Telefone</small><strong>{escape(u["phone"])}</strong></span></a>' if u['phone'] else ''
    service_tags = ''.join(f'<span>{escape(s)}</span>' for s in u['services'])
    return f'''<article class="location-card reveal" data-city="{escape(search)}"><div class="location-card__header"><span class="unit-badge">{escape(u['badge'])}</span><h2>{escape(u['city'])}</h2></div><p class="location-card__address">{SVG['pin']}<span>{escape(u['address'])}<small>{escape(u['cep'])}</small></span></p><div class="location-card__contacts">{phone}<a href="https://wa.me/{u['wa']}" target="_blank" rel="noopener">{SVG['whatsapp']}<span><small>WhatsApp</small><strong>{escape(u['whatsapp'])}</strong></span></a><div>{SVG['clock']}<span><small>Horário</small><strong>{escape(u['hours'])}</strong></span></div></div><div class="unit-card__services">{service_tags}</div><div class="location-card__actions"><button class="button button--primary" data-open-schedule data-unit="{escape(u['city'])}">Agendar</button><a class="button button--soft" href="https://www.google.com/maps/search/?api=1&query={map_query}" target="_blank" rel="noopener">Abrir mapa</a></div></article>'''


def units_page():
    cards = ''.join(unit_card(u) for u in UNITS)
    body = inner_hero('Nossas unidades', 'Saúde perto de casa faz diferença.', 'A SLAC está presente em nove cidades de Alagoas. Encontre endereço, contato e o canal de atendimento mais adequado.', 'assets/laboratorio.jpg', 'Profissional da SLAC em atividade laboratorial')
    body += f'''<section class="section"><div class="container"><div class="catalog-toolbar reveal"><div><h2>Encontre a unidade mais próxima</h2><p>Busque pelo nome da cidade.</p></div><label class="search-field">{SVG['search']}<input type="search" id="unit-search" placeholder="Ex.: Maragogi" aria-label="Buscar unidade por cidade" /></label></div><div class="location-grid" id="unit-grid">{cards}</div><p class="no-results" id="no-results" hidden>Nenhuma unidade encontrada com esse nome.</p><div class="availability-note reveal"><strong>Confirme antes de sair:</strong> serviços e horários podem variar. Entre em contato com a unidade para verificar disponibilidade, preparo e documentos.</div></div></section>''' + cta()
    return document('Unidades | SLAC Centro Médico', 'Encontre as unidades da SLAC em Porto Calvo, Maceió, Maragogi, Matriz de Camaragibe e outras cidades de Alagoas.', 'Unidades', body, 'unidades/')


def about_page():
    body = inner_hero('Conheça a SLAC', 'Uma história construída com proximidade, responsabilidade e cuidado.', 'Desde 2011, a SLAC amplia o acesso a análises clínicas, consultas e medicina diagnóstica em diferentes cidades de Alagoas.', 'assets/medico.png', 'Profissional médico da SLAC')
    body += f'''<section class="section"><div class="container about-story"><div class="about-story__copy reveal"><div class="eyebrow"><span></span>Nossa história</div><h2>Crescer mantendo o cuidado próximo.</h2><p>A SLAC nasceu com atuação em análises clínicas e expandiu sua presença regional ao longo dos anos. O desenvolvimento da rede incorporou novas unidades, consultas e recursos de medicina diagnóstica.</p><p>O objetivo do novo site é refletir essa evolução: informação clara, acesso rápido aos canais corretos e uma experiência mais simples para o paciente.</p><button class="button button--primary" data-open-schedule>Falar com a equipe</button></div><div class="principles-grid reveal reveal--delay"><article><span>{SVG['check']}</span><h3>Acolhimento</h3><p>Atendimento próximo, respeitoso e orientado às necessidades de cada pessoa.</p></article><article><span>{SVG['image']}</span><h3>Tecnologia</h3><p>Estrutura e processos voltados para apoiar diagnósticos e decisões clínicas.</p></article><article><span>{SVG['pin']}</span><h3>Presença regional</h3><p>Unidades em diferentes cidades para facilitar o acesso da população.</p></article><article><span>{SVG['lab']}</span><h3>Qualidade</h3><p>Cuidado com cada etapa, da orientação inicial ao resultado do exame.</p></article></div></div></section>
    <section class="section section--soft"><div class="container"><div class="section-heading section-heading--center reveal"><div class="eyebrow"><span></span>Marcos da SLAC</div><h2>Uma rede em evolução.</h2></div><div class="timeline"><article class="reveal"><span>2011</span><div><h3>Início da história</h3><p>Fundação da SLAC com atuação em análises clínicas.</p></div></article><article class="reveal"><span>Expansão</span><div><h3>Mais cidades atendidas</h3><p>Crescimento da rede para ampliar o acesso no Litoral Norte e em outras regiões.</p></div></article><article class="reveal"><span>Diagnóstico</span><div><h3>Novos serviços</h3><p>Incorporação de consultas e exames de imagem à jornada de cuidado.</p></div></article><article class="reveal"><span>Hoje</span><div><h3>Nove cidades</h3><p>Uma presença regional que continua evoluindo para atender melhor.</p></div></article></div></div></section>''' + cta()
    return document('Conheça a SLAC | Centro Médico em Alagoas', 'Conheça a história da SLAC Centro Médico, fundada em 2011 e presente em diferentes cidades de Alagoas.', 'A SLAC', body, 'sobre/')


def contact_page():
    body = inner_hero('Contato e atendimento', 'Estamos prontos para orientar você.', 'Escolha o canal mais conveniente para agendar, confirmar serviços, consultar horários ou tirar dúvidas.', 'assets/medico.png', 'Atendimento e equipe da SLAC')
    body += f'''<section class="section"><div class="container contact-grid"><div class="contact-options reveal"><article><span>{SVG['whatsapp']}</span><div><small>Central SLAC</small><h2>WhatsApp Porto Calvo e região</h2><p>(82) 99409-9797</p><a class="button button--whatsapp" href="https://wa.me/5582994099797?text=Ol%C3%A1%21%20Vim%20pelo%20site%20da%20SLAC." target="_blank" rel="noopener">Iniciar conversa</a></div></article><article><span>{SVG['whatsapp']}</span><div><small>Unidade Maceió</small><h2>WhatsApp Maceió</h2><p>(82) 99829-0966</p><a class="button button--whatsapp" href="https://wa.me/5582998290966?text=Ol%C3%A1%21%20Vim%20pelo%20site%20da%20SLAC." target="_blank" rel="noopener">Iniciar conversa</a></div></article><article><span>{SVG['phone']}</span><div><small>Telefones</small><h2>SLAC Porto Calvo</h2><p>(82) 3292-2010 / 3292-1229</p><a class="button button--soft" href="tel:+558232922010">Ligar agora</a></div></article></div><div class="contact-form-card reveal reveal--delay"><div class="eyebrow"><span></span>Mensagem direcionada</div><h2>Encontre o canal certo</h2><p>Preencha os campos para gerar uma mensagem personalizada no WhatsApp.</p><form id="contact-whatsapp-form"><label for="contact-name">Seu nome</label><input id="contact-name" name="name" autocomplete="name" required placeholder="Como podemos chamar você?" /><label for="contact-unit">Unidade</label><select id="contact-unit" required><option value="">Escolha a cidade</option>{''.join(f'<option>{escape(u["city"])}</option>' for u in UNITS)}</select><label for="contact-subject">Assunto</label><select id="contact-subject" required><option value="">Escolha uma opção</option><option>Agendamento de consulta</option><option>Agendamento de exame</option><option>Resultado de exame</option><option>Convênios</option><option>Horários e endereço</option><option>Outro assunto</option></select><label for="contact-message">Mensagem</label><textarea id="contact-message" rows="4" placeholder="Escreva sua dúvida (opcional)"></textarea><button class="button button--primary button--large" type="submit">Continuar no WhatsApp {SVG['arrow']}</button></form></div></div></section>
    <section class="section section--soft faq" id="duvidas"><div class="container faq__grid"><div class="faq__intro reveal"><div class="eyebrow"><span></span>Dúvidas frequentes</div><h2>Informação também faz parte do cuidado.</h2><p>As respostas abaixo ajudam na preparação para o atendimento.</p></div><div class="accordion reveal reveal--delay"><details open><summary>Preciso agendar para realizar exames?<span></span></summary><p>Alguns exames exigem agendamento, preparo ou confirmação prévia. Consulte a unidade desejada.</p></details><details><summary>Como acesso o resultado do meu exame?<span></span></summary><p>Use o botão “Resultado de exames” e informe os dados de acesso fornecidos no atendimento.</p></details><details><summary>Quais documentos devo levar?<span></span></summary><p>Em geral, documento com foto, cartão do convênio quando aplicável e solicitação médica. Confirme previamente.</p></details><details><summary>Todas as unidades oferecem os mesmos serviços?<span></span></summary><p>Não. A disponibilidade varia conforme estrutura, profissionais e agenda de cada unidade.</p></details><details><summary>A SLAC atende convênios?</summary><p>A disponibilidade pode variar por serviço e unidade. Confirme diretamente com a equipe.</p></details></div></div></section>''' + cta()
    return document('Contato | SLAC Centro Médico', 'Entre em contato com a SLAC Centro Médico para agendar consultas, exames e confirmar os serviços disponíveis em cada unidade.', 'Contato', body, 'contato/')


def update_home():
    path = ROOT / 'index.html'
    html = path.read_text(encoding='utf-8')
    replacements = {
        'href="#inicio" aria-label="SLAC - página inicial"': 'href="index.html" aria-label="SLAC - página inicial"',
        'href="#servicos"': 'href="servicos.html"',
        'href="#especialidades"': 'href="especialidades.html"',
        'href="#unidades"': 'href="unidades.html"',
        'href="#sobre"': 'href="sobre.html"',
        'href="#duvidas"': 'href="contato.html#duvidas"',
        '<script src="script.js"></script>': '<script src="script.js" defer></script>',
        '<a href="#">Política de privacidade</a><a href="#">Política de cookies</a>': '<a href="https://slaccentromedico.com.br/politica-de-privacidade/" target="_blank" rel="noopener">Política de privacidade</a><a href="https://slaccentromedico.com.br/politica-de-cookies-br/" target="_blank" rel="noopener">Política de cookies</a>',
        '© 2026 SLAC Centro Médico. Todos os direitos reservados.': '© <span data-current-year>2026</span> SLAC Centro Médico. Todos os direitos reservados.',
    }
    for old, new in replacements.items():
        html = html.replace(old, new)
    meta_anchor = '<meta name="theme-color" content="#176fbd" />'
    if 'manifest.webmanifest' not in html:
        html = html.replace(meta_anchor, meta_anchor + '\n  <meta property="og:type" content="website" />\n  <meta property="og:title" content="SLAC Centro Médico | Cuidado completo perto de você" />\n  <meta property="og:description" content="Consultas, exames laboratoriais e diagnóstico por imagem em diferentes cidades de Alagoas." />\n  <meta property="og:image" content="assets/logo-slac.png" />\n  <link rel="canonical" href="https://slaccentromedico.com.br/" />\n  <link rel="icon" href="assets/logo-slac-transparent.png" type="image/png" />\n  <link rel="manifest" href="manifest.webmanifest" />')
    if 'data-cookie-banner' not in html:
        html = html.replace('  <script src="script.js" defer></script>', '  <div class="cookie-banner" data-cookie-banner hidden><p>Usamos apenas recursos essenciais nesta versão do site. Consulte nossa política para entender como os dados são tratados.</p><div><a href="https://slaccentromedico.com.br/politica-de-cookies-br/" target="_blank" rel="noopener">Saiba mais</a><button type="button" data-accept-cookies>Entendi</button></div></div>\n\n  <script src="script.js" defer></script>')
    path.write_text(html, encoding='utf-8')


def write_misc():
    (ROOT / 'manifest.webmanifest').write_text('''{\n  "name": "SLAC Centro Médico",\n  "short_name": "SLAC",\n  "start_url": "./index.html",\n  "display": "standalone",\n  "background_color": "#ffffff",\n  "theme_color": "#176fbd",\n  "icons": [{"src": "assets/logo-slac-transparent.png", "sizes": "1216x510", "type": "image/png", "purpose": "any"}]\n}\n''', encoding='utf-8')
    (ROOT / 'robots.txt').write_text('''User-agent: *\nAllow: /\nSitemap: https://slaccentromedico.com.br/sitemap.xml\n''', encoding='utf-8')
    urls = ['', 'servicos/', 'especialidades/', 'unidades/', 'sobre/', 'contato/']
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>https://slaccentromedico.com.br/{u}</loc><changefreq>monthly</changefreq><priority>{"1.0" if not u else "0.8"}</priority></url>\n' for u in urls) + '</urlset>\n'
    (ROOT / 'sitemap.xml').write_text(sitemap, encoding='utf-8')
    (ROOT / '.htaccess').write_text('''Options -Indexes\nRewriteEngine On\nRewriteCond %{HTTPS} !=on\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\n\n<IfModule mod_headers.c>\n  Header always set X-Content-Type-Options "nosniff"\n  Header always set X-Frame-Options "SAMEORIGIN"\n  Header always set Referrer-Policy "strict-origin-when-cross-origin"\n  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"\n</IfModule>\n\n<IfModule mod_expires.c>\n  ExpiresActive On\n  ExpiresByType image/jpeg "access plus 1 year"\n  ExpiresByType image/png "access plus 1 year"\n  ExpiresByType text/css "access plus 1 month"\n  ExpiresByType application/javascript "access plus 1 month"\n</IfModule>\n''', encoding='utf-8')
    (ROOT / 'README.md').write_text('''# SLAC Centro Médico — novo site\n\nSite institucional estático, responsivo e preparado para hospedagem Apache/Hostinger.\n\n## Páginas\n- `index.html` — página inicial\n- `servicos.html` — exames e consultas\n- `especialidades.html` — catálogo pesquisável\n- `unidades.html` — nove unidades e contatos\n- `sobre.html` — história e posicionamento\n- `contato.html` — canais, formulário para WhatsApp e FAQ\n\n## Como testar\nExecute na pasta do projeto:\n\n```bash\npython -m http.server 8000\n```\n\nAbra `http://localhost:8000`.\n\n## Antes de publicar\n1. Confirmar o número oficial do endereço da unidade Maceió.\n2. Confirmar horários e serviços de todas as unidades.\n3. Confirmar especialidades e profissionais atualmente disponíveis.\n4. Revisar políticas de privacidade/cookies e dados empresariais.\n5. Configurar Google Analytics, Tag Manager e Search Console somente após aprovação.\n''', encoding='utf-8')


if __name__ == '__main__':
    update_home()
    (ROOT / 'servicos.html').write_text(services_page(), encoding='utf-8')
    (ROOT / 'especialidades.html').write_text(specialties_page(), encoding='utf-8')
    (ROOT / 'unidades.html').write_text(units_page(), encoding='utf-8')
    (ROOT / 'sobre.html').write_text(about_page(), encoding='utf-8')
    (ROOT / 'contato.html').write_text(contact_page(), encoding='utf-8')
    write_misc()
    print('Site gerado com sucesso.')
