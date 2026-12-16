# Arc Angel Shield

**Phishing triage and local AI security** · Independent project by [Gabriel Honório](https://github.com/TrabalhoGh)

[**Interactive demo ↗**](https://trabalhogh.github.io/arc-angel-shield-docs/) · [RC2 documentation](https://github.com/TrabalhoGh/arc-angel-shield-docs) · [Português](#em-português)

Arc Angel Shield started with a simple question. When a message asks someone to act urgently, which signals justify a closer look? This repository preserves the original FastAPI and React prototype. The [interactive guide](https://trabalhogh.github.io/arc-angel-shield-docs/) shows how the newer Windows pilot scores three sample messages.

> **Historical prototype.** Treat this code as a reference only. Do not deploy it with real data or reuse its original configuration. The current Windows pilot is distributed separately.

## Explore the original code

| Component | What to look for |
|---|---|
| [API](./backend/main.py) | Registration, authentication, message analysis and event history |
| [Detection rules](./services/security/phishing_detector.py) | Keyword weights, URL checks and verdict thresholds |
| [Security dashboard](./services/security/dashboard.py) | Event totals, daily activity and user counts |
| [Summary](./services/security/ai_analyst.py) | A rule-based report using stored events |
| [React interface](./frontend/src) | Sign-in, registration and dashboard views |

## A regression worth fixing

A Portuguese message threatened to lock an account and asked the reader to enter a password through a link. The original English keyword list only caught the link. The RC2 rules also recognize the threat and the request for credentials.

| Same synthetic example | Score | Decision |
|---|---:|---|
| Original prototype | 25/100 | Allow |
| Windows pilot RC2 | 85/100 | Block |

This comparison describes one regression test. It does not measure overall accuracy. See the [evaluation notes and architecture](https://github.com/TrabalhoGh/arc-angel-shield-docs#evidence-and-limitations) for more context.

## Em português

Este repositório preserva o primeiro protótipo do Arc Angel Shield. Para conhecer a versão atual, [abra a demonstração em português](https://trabalhogh.github.io/arc-angel-shield-docs/) e alterne entre **Fraude**, **Link externo** e **Rotina**. Os exemplos são fictícios e usam resultados pré-calculados. A edição Windows segue em avaliação controlada.

[Perfil profissional](https://www.linkedin.com/in/gabriel-silva-8218471a5) · Não publique senhas, mensagens privadas ou dados de clientes em issues.
