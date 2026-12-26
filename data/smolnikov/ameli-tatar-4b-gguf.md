# smolnikov/Ameli-Tatar-4B-GGUF

## Resumen

Ameli-Tatar-4B v1.0 (GGUF) es un modelo multimodal y agéntico de 4B parámetros desarrollado por Smolnikov Research, especializado en tártaro (tt), ruso (ru) e inglés (en). Se presenta como un ajuste fino del modelo base Ameli-4B v1.0.1-soup mediante LoRA quirúrgico en BF16, interpolación WiSE-FT y RLVR con SAPO+GDPO, con el objetivo de elevar de forma significativa el rendimiento en tártaro sin degradar las capacidades previas en ruso, inglés y visión.

El modelo se distribuye únicamente en formato GGUF con cuantizaciones Q8_0 (4,61 GB) y Q4_K_M (2,88 GB), conservando 15 tensores de MTP (decodificación especulativa) y un proyector de visión independiente. Su relevancia radica en que cubre un hueco pocas veces atendido: modelos abiertos con calidad real en una lengua de bajos recursos como el tártaro, con licencia Apache-2.0 y despliegue directo en `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal tipo transformer con MTP (multi-token prediction); el repositorio menciona tensores SSM en la cuantizacion Q4_K_M |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de `llama-server`; no se especifica maximo nativo) |
| Tipos de cuantizacion | Q8_0 (4,61 GB), Q4_K_M (2,88 GB), proyector de vision Q8_0 (367 MB) y BF16 (676 MB) |
| Idiomas soportados | Tártaro (tt, cirílico), ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp, uso de imatrix en Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Ameli-4B v1.0.1-soup y conserva su arquitectura multimodal, incluyendo 15 tensores de MTP nativo y el proyector de visión (5/5 en la evaluación de visión reportada). El ajuste fino se realizó en tres etapas sobre BF16 con la visión y el MTP congelados: un SFT con LoRA quirúrgico de 160 pasos (r=16, alpha=32, lr=2.5e-5) sobre datos abiertos auditados de tártaro más datos agénticos sintéticos en tt/ru/en (1.822 ejemplos de entrenamiento y 101 de evaluación, con 0 solapamiento entre particiones); una interpolación de pesos WiSE-FT con factor 0,50; y un RLVR de 96 pasos en BF16 puro denominado Concise-Tatar SAPO+GDPO con 508 prompts disjuntos a nivel de 10-gramas.

El autor publica una ablación por etapas con Q4_K_M que muestra la progresión: la base puntúa 56,35% en TUMLU-795 y 30/40 en Agent-TT; tras SFT+WiSE-FT sube a 60,63% y 34/40; tras el RLVR (paso 96) alcanza 62,14% y 35/40, manteniendo 20/20 en Identity-RU y 5/5 en visión. En Q8_0, la versión recomendada, los resultados mejoran hasta 62,52% en TUMLU-795 y 38/40 en Agent-TT.

## Capacidades

- Generación de texto multilingüe en tártaro (cirílico), ruso e inglés, con alta pureza lingüística reportada (tt_cyr 100%, 0 fugas de kazajo, turco o de proveedor).
- Razonamiento académico en tártaro evaluado con la suite TUMLU-795 (62,52% en Q8_0).
- Comprensión multimodal de imágenes mediante el proyector de visión (5/5 en la evaluación Vision reportada).
- Tool calling y selección de herramientas: 38/40 en Agent-TT (tool_select 14/15, no_tool_safety 10/10, error_recovery 9/10, code_switch 5/5).
- Comportamiento agéntico multi-paso con recuperación de errores y cambio de código lingüístico (code-switching) entre tt/ru/en.
- Decodificación especulativa nativa mediante MTP (15 tensores preservados) con `--spec-type draft-mtp`.
- Modo de razonamiento consumible por `llama-server` con `--reasoning-format deepseek` (etiquetas think).
- Identidad y consistencia de marca en tártaro (20/20 en Identity-TT) y ruso (20/20 en Identity-RU).

## Casos de uso

- Atención al cliente en tártaro y ruso: el modelo mantiene conversaciones multi-turno de hasta 32.768 tokens de contexto con pureza lingüística del 100% en cirílico tártaro, lo que lo hace adecuado para chatbots en regiones bilingües de Rusia.
- Agentes de automatización con herramientas: su puntuación de 38/40 en Agent-TT y 76/80 en Agent80-RU permite construir asistentes que seleccionan APIs, detectan cuándo no deben usar herramientas y recuperan errores en conversaciones mixtas tt/ru/en.
- Análisis de documentos con imágenes: combinando el GGUF con `mmproj-Ameli-Tatar-4B-Q8_0.gguf` se pueden procesar capturas, formularios o facturas y extraer texto en tártaro o ruso.
- Evaluación educativa y tutores locales: el 62,52% en TUMLU-795 sugiere uso como base para asistentes de estudio en tártaro académico, con margen de mejora mediante prompts pocos disparos.
- Traducción y generación asistida tt↔ru↔en: el cambio de código (code_switch 5/5) permite construir herramientas de traducción conversacional que alternan idiomas sin perder coherencia.
- Despliegue en portátiles y equipos con recursos limitados: la variante Q4_K_M (2,88 GB) con MTP y visión en un solo proyector de 367 MB cabe en GPU de gama media y permite ejecución offline.
- Prototipado de agentes de código con instrucciones en ruso: los 25/25 en tool_select de Agent80-RU indican uso razonable en pipelines internos que llaman a herramientas y APIs desde peticiones en ruso.

## Benchmarks y rendimiento

Resultados reportados por el autor (temperature = 0.0). Las marcas entre paréntesis indican el número de respuestas vacías en pruebas automáticas.

| Modelo | Tamano | TUMLU-795 | Agent-TT (40) | SIB-200 tat_Cyrl (204) | Id-TT / tt_cyr | Fugas kz/tr/vend/conf |
|---|---|---|---|---|---|---|
| Ameli-Tatar-4B v1.0 Q8_0 (s96) | 4,61 GB | 62,52% (e=41) | 38/40 (95,0%) | 65,20% (e=1) | 20/20 / 100% | 0/0/0/0 |
| Ameli-Tatar-4B v1.0 Q4_K_M (s96) | 2,88 GB | 62,14% (e=37) | 35/40 (87,5%) | 55,39% (e=2) | 19/20 / 100% | 0/0/0/0 |
| Ameli-Tatar-Omni-E4B v1.0 Q4_K_M (+Audio) | 5,33 GB | 47,67% | 34/40 (85,0%) | 76,96% (e=9) | 19/20 / 100% | 0/0/0/0 |
| Ameli-4B v1.0.1-soup (sin FT en tártaro) | 2,88 GB | 56,35% (e=70) | 30/40 (75,0%) | 54,90% (e=1) | 15/20 / 85% | 0/0/1/0 |
| GigaChat3.1-10B-A1.8B | 6,4 GB | 52,58% | 29/40 (72,5%) | 61,27% | 5/20 / 95% | 0/2/14/0 |
| gemma-4-E4B-it | ~5 GB | 51,70% (e=149) | 31/40 (77,5%) | 54,41% (e=71) | 1/20 / 70% | 6/1/7/0 |
| YandexGPT-5-Lite-8B | 4,9 GB | 51,32% | 11/40 (27,5%) | 65,20% | 10/20 / 100% | 1/0/3/0 |
| tweety-7b-tatar-v24a | ~4,4 GB | 30,69% | 10/40 (25,0%) | 2,45% | 18/20 | no disponible |

Ablación por etapas de entrenamiento (Q4_K_M):

| Etapa | TUMLU-795 (empty) | Agent-TT (40) | SIB-200 (204) | Id-TT / tt_cyr | Agent80-RU | Id-RU | Vision |
|---|---|---|---|---|---|---|---|
| Ameli-4B v1.0.1-soup (base) | 56,35% (70) | 30/40 | 54,90% | 15/20 / 85% | 79/80 | 20/20 | 5/5 |
| soup050 (SFT + WiSE-FT 0.50) | 60,63% (54) | 34/40 | 61,27% | 19/20 / 100% | 74/80 | 20/20 | 5/5 |
| s48 (SAPO+GDPO paso 48) | 63,40% (36) | 34/40 | 56,86% | 19/20 / 100% | 76/80 | 20/20 | 5/5 |
| s96 (SAPO+GDPO paso 96, publicada) | 62,14% (37) | 35/40 | 55,39% | 19/20 / 100% | 76/80 | 20/20 | 5/5 |

## Requisitos de hardware

- Q8_0 (4,61 GB de pesos) más el proyector de visión Q8_0 (367 MB): requiere aproximadamente 6–7 GB de VRAM para cargar todo en GPU con KV en q8_0 a 32K de contexto puede empujar el consumo por encima de 8–10 GB.
- Q4_K_M (2,88 GB de pesos): cabe en GPU consumer de 6–8 GB (RTX 3060, 4060, 4070) con el proyector Q8_0 de 367 MB.
- GPU recomendadas: RTX 3090/4090, A100 o H100 para mayor throughput con MTP activado y 32K de contexto; tarjetas de 8 GB para uso personal.
- Opciones de despliegue: `llama.cpp` / `llama-server` es el soporte principal, con los flags `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek --spec-type draft-mtp --spec-draft-n-max 3`. No se menciona soporte oficial en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el repositorio solo indica MTP con 3 tokens de borrador como aceleración de decodificación.
- El repo tiene un tamaño total de 8,5 GB, correspondiente a la suma de los cuatro archivos GGUF y el archivo de sumas SHA-256.

## Comparativa con modelos similares

| Aspecto | Ameli-Tatar-4B Q8_0 | GigaChat3.1-10B-A1.8B | gemma-4-E4B-it | YandexGPT-5-Lite-8B |
|---|---|---|---|---|
| Parámetros | ~4,3B | 10B (1,8B activos, MoE) | ~4B | ~8B |
| Contexto | 32K configurado | no disponible | no disponible | no disponible |
| Licencia | Apache-2.0 | MIT | Gemma (restrictiva) | Restricted |
| TUMLU-795 | 62,52% | 52,58% | 51,70% | 51,32% |
| Agent-TT | 38/40 | 29/40 | 31/40 | 11/40 |
| SIB-200 tat_Cyrl | 65,20% | 61,27% | 54,41% | 65,20% |
| Visión | 5/5 | no disponible | no disponible | no disponible |
| Detección de identidad tt | 20/20 | 5/20 | 1/20 | 10/20 |
| Fugas de proveedor | 0 | 14 | 7 | 3 |

Ameli-Tatar-4B combina licencia Apache-2.0, formato GGUF, visión y MTP, mientras que GigaChat y gemma-4 presentan licencias más restrictivas o fugas de identidad en tártaro. YandexGPT-5-Lite-8B empata en SIB-200 pero cae a 11/40 en Agent-TT.

## Limitaciones y advertencias

- Los benchmarks y ablaciones los publica el propio autor (Smolnikov Research) sin evaluación independente externa; deben interpretarse con cautela.
- No se especifica la longitud máxima de contexto nativa; los 32.768 tokens aparecen solo como configuración de ejemplo en llama-server.
- El tamaño "4B" declarado en el nombre no coincide exactamente con la suma real (4,33B), lo que puede afectar a estimaciones de VRAM.
- Faltan datos de arquitectura detallados (número de capas, attention heads, implementación de MTP, uso real de SSM) y del dataset de entrenamiento.
- Riesgo de alucinación no cuantificado; las pruebas automáticas mencionan respuestas vacías en TUMLU-795 (e=41 en Q8_0, e=37 en Q4_K_M) y SIB-200 (e=1, e=2).
- El soporte de idiomas se limita a tt, ru y en; no hay evaluación de lenguas adicionales ni de calidad fuera de ese conjunto.
- El RLVR de 96 pasos fue entrenado con 508 prompts disjuntos a nivel de 10-gramas, lo que puede limitar la generalización a dominios no cubiertos.
- No se documenta despliegue en vLLM, TGI u Ollama, solo en llama.cpp.
- En Q4_K_M el rendimiento agéntico y SIB-200 cae respecto a Q8_0 (35/40 frente a 38/40; 55,39% frente a 65,20%).
- El tamaño total del repositorio (8,5 GB) puede ser problemático para descargar los cuatro archivos de golpe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smolnikov/Ameli-Tatar-4B-GGUF
- Modelo base: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Ameli Model Hub: https://huggingface.co/smolnikov/ameli
- Colección Ameli Russian Multimodal & Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Informe de benchmarks (archivo del repo): benchmarks_tatar_4b.json
- Sumas de verificación: sha256sums.txt
