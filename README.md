# Exercício de Data Engineering

Esses datasets simulam dados coletados por um e-commerce fictício para treinar práticas de **Data Engineering**.  
O objetivo é padronizar formatos, corrigir inconsistências e preparar os dados para inserção no banco do Supabase.

---

## 📊 Datasets Disponíveis

### 1. `ads_spend.csv`

**Formato:** CSV (separado por vírgula)  
**Tema:** Investimento diário em campanhas de mídia paga  
**Objetivo didático:** Mostrar estrutura bem-formada, mas com pequenos erros (datas diferentes, duplicatas, valores nulos)

#### Estrutura dos Dados
```csv
date,channel,campaign,spend_brl,clicks
2025-09-28,google_ads,Brand_Search,350.00,180
2025-09-28,meta_ads,Prospecting,200.00,120
2025-09-29,google_ads,Brand_Search,360.00,190
2025-09-29,meta_ads,Prospecting,210.00,110
2025-09-30,google_ads,Brand_Search,,""
2025-09-30,meta_ads,Prospecting,230.00,130
2025-09-30,meta_ads,Prospecting,230.00,130  # duplicated row
```

#### 📌 Problemas Intencionais
- Valor nulo em `spend_brl` e `clicks`
- Linha duplicada
- Datas inconsistentes (deve ser normalizado para UTC ISO)
- Campos numéricos como string

---

### 2. `site_events.tsv`

**Formato:** TSV (separado por `\t`)  
**Tema:** Eventos de navegação no site  
**Objetivo didático:** Mostrar diferença de separador e timestamps bagunçados

#### Estrutura dos Dados
```tsv
timestamp	user_id	event	product_id	price_brl
2025/09/28 13:05:22	u1	page_view	PRD01	0
2025/09/28 13:06:02	u1	add_to_cart	PRD01	120
2025/09/28 13:07:00	u1	purchase	PRD01	120
2025-09-29T14:11:00-03:00	u2	page_view	PRD02	0
2025-09-29T14:11:10-03:00	u2	add_to_cart	PRD02	90
2025-09-29T14:15:20-03:00	u3	page_view	PRD03	0
2025-09-29T14:15:21-03:00	u3	page_view	PRD03	0  # duplicated event
2025-09-29T14:15:22-03:00	u3	add_to_cart	PRD03	200
```

#### 📌 Problemas Intencionais
- Mistura de formatos de data (`YYYY/MM/DD HH:MM:SS` vs ISO 8601)
- Duplicata no evento `page_view`
- Campo `price_brl` às vezes 0 (não relevante para evento)

---

### 3. `sales.json`

**Formato:** JSON Lines (cada linha = uma venda)  
**Tema:** Vendas realizadas no checkout  
**Objetivo didático:** Mostrar formatação e tipos diferentes

#### Estrutura dos Dados
```json
{"sale_id": "s_001", "timestamp": "2025-09-28T13:07:00-03:00", "user_id": "u1", "revenue_brl": 120.0}
{"sale_id": "s_002", "timestamp": "2025/09/29 14:20:12", "user_id": "u2", "revenue_brl": 90.0}
{"sale_id": "s_003", "timestamp": "2025-09-29T14:22:45-03:00", "user_id": "u3", "revenue_brl": 200.0}
{"sale_id": "s_003", "timestamp": "2025-09-29T14:22:45-03:00", "user_id": "u3", "revenue_brl": 200.0}  # duplicate
{"sale_id": "s_004", "timestamp": "2025-09-30T09:00:00-03:00", "user_id": "u4", "revenue_brl": null}
```

#### 📌 Problemas Intencionais
- Mistura de formatações de data
- Duplicata (`s_003`)
- Valor nulo em `revenue_brl`