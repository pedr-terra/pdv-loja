# Loja do Pedro Terra

Loja online com produtos do PDV, integrada com checkout InfinitePay.

## Stack
- HTML/CSS/JS puro (zero frameworks)
- Imagens melhoradas via Nano Banana (Gemini 2.5 Flash Image)
- Checkout via InfinitePay API (links pré-gerados)
- Dados de produtos vindos do BigQuery (pdvdb)

## Estrutura
```
├── index.html           # Site da loja
├── products.json        # Catálogo com links de checkout
├── checkout_links.json  # Links InfinitePay pré-gerados
├── catalog.csv          # Dados brutos do BigQuery
├── server.py            # Servidor local (dev)
├── img/                 # Fotos dos produtos (33)
└── scripts/             # Scripts auxiliares
    └── gerar_links.sh   # Regenera links de checkout
```

## Rodar local
```bash
python3 -m http.server 8080
# Abrir http://localhost:8080
```

## Regenerar links de checkout
```bash
bash scripts/gerar_links.sh
```

## TODO
- [ ] Produtos afiliados (Amazon Associates)
- [ ] Deploy (GitHub Pages ou Vercel)
- [ ] Domínio custom
- [ ] SEO básico
