# M.E.R.I.T Chatbot - Quick Notes

## Flask Secret Key
`app.secret_key` session data ko secure banata hai. Session cookies ko encrypt aur sign karta hai, tampering se bachata hai. CSRF protection, flash messages aur security ke liye zaroori hai.

## Flask Sessions
`session['chat_history']` mein chat messages store kiye. Encrypted cookies mein save hote hain. User session ke dauraan data persist rahta hai.

## Routes
- `GET /` - Chat page with history
- `POST /chat` - Message process + redirect  
- `POST /clear` - Session clear + redirect
- `GET /data_upload` - Data upload form

## Jinja2 Templates
Server-side rendering se HTML dynamically generate hota hai. `{% for msg in chat_history %}` loop se messages render hote hain.

## Frontend
- **Semantic HTML** - `<main>`, `<header>`, `<section>`, `<footer>`
- **CSS Variables** - `:root` mein colors define

## Flow
```
Form Submit → Flask Process → Update Session → Redirect → Render (Page Reload)
```