# Gabrielly.dev
Abra index.html no navegador ou execute `python -m http.server 8000` nesta pasta e acesse http://localhost:8000.

Antes de publicar:
- Edite `contacts` no início de script.js com WhatsApp (DDI+DDD+número, só dígitos), e-mail e URLs completas de GitHub e LinkedIn. O e-mail está configurado; o formulário abre um rascunho no aplicativo de e-mail do visitante, sem envio automático.
- O Café Aurora está incluído em projects/aurora. É fictício e seus contatos são demonstrativos. As fotos do site ainda dependem do Unsplash; confira as licenças e use o script de download incluído se desejar armazená-las localmente. A captura do portfólio já é local.
- As fontes Google são opcionais, com fontes de sistema como alternativa.
- Para adicionar projetos, duplique o article.project e atualize imagem, texto e link.
- Publique a pasta inteira em hospedagem estática. Nenhum backend é necessário.

## FinanFlow 3.0
O card aponta para projects/finanflow/index.html, com capturas reais e ZIP do código. A aplicação Streamlit não roda no servidor estático. Após hospedá-la, adicione o link público na página do projeto. Preserve seu script.js local caso já tenha configurado contatos.

## AgendaFlow 3.1
Página em `projects/agendaflow/index.html`, com galeria anonimizada e link para o GitHub. A aplicação Flask precisa de hospedagem própria. Preserve sua configuração local de contatos ao atualizar o portfólio.

## Version 5.0 — International Edition / English
Portuguese and English static pages, with a language selector on every page, browser language detection and localStorage preference. English pages use `en.html`; Portuguese pages use `index.html`. Screenshots and downloadable applications retain their original language. Contact requests use the selected language.

Run `python -m http.server 8000` from this directory and open http://localhost:8000. Configure your real contact details in `script.js` before publishing; email is configured; other channels are optional. Publish all files to GitHub Pages. FinanFlow and AgendaFlow require separate hosting for their interactive backends. Café Aurora uses illustrative remote photos; verify licenses and availability. When updating text, maintain both language pages. Existing local contact settings should be copied into the new script without replacing its translated logic.

## Versão 5.0 — Português
Seletor PT/EN em todas as páginas, preferência salva e detecção do idioma do navegador. As capturas e os aplicativos originais permanecem em português. Mantenha as duas versões HTML sincronizadas ao editar conteúdo. Copie seus contatos reais para o novo script sem substituir a lógica bilíngue.
