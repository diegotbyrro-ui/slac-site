# SLAC Centro Médico — novo site

Site institucional estático, responsivo e preparado para hospedagem Apache/Hostinger.

## Páginas
- `index.html` — página inicial
- `servicos.html` — exames e consultas
- `especialidades.html` — catálogo pesquisável
- `unidades.html` — nove unidades e contatos
- `sobre.html` — história e posicionamento
- `contato.html` — canais, formulário para WhatsApp e FAQ

## Como testar
Execute na pasta do projeto:

```bash
python -m http.server 8000
```

Abra `http://localhost:8000`.

## Antes de publicar
1. Confirmar o número oficial do endereço da unidade Maceió.
2. Confirmar horários e serviços de todas as unidades.
3. Confirmar especialidades e profissionais atualmente disponíveis.
4. Revisar políticas de privacidade/cookies e dados empresariais.
5. Configurar Google Analytics, Tag Manager e Search Console somente após aprovação.
