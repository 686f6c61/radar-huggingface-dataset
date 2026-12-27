# zha-chicken/yanwai-santa-teacher-8b

## Resumen

言外 Yanwai Santa Teacher-8B es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken dentro del proyecto Yanwai, orientado a la detección de sarcasmo, acoso en línea, hostilidad implícita y clasificación de emociones en contextos de conversación social. Está construido como un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3-Embedding-8B de Alibaba, con cabezas de clasificación pragmáticas añadidas.

El modelo no es un generador de texto: es un "super-teacher" de 7.664,61M de parámetros totales (de los cuales 97,32M son entrenables en LoRA y cabezas) que sirve tanto para inferencia directa de clasificación como para destilación de conocimiento hacia modelos más pequeños de la familia Yanwai. Su relevancia radica en que obtiene récords propios en las suites de evaluación SCCD, ToxiCloakCN y COLD sin usar codificadores auxiliares de pinyin ni de glifos IDS, manteniendo una pureza de licencia Apache-2.0 al 100 %.

La release se denomina internamente `yanwai-santa` (v14_llm_pragmatics) y se posiciona como "Phase-1 Super-Teacher" dentro de la familia, con un sucesor promocionado de 14B (`yanwai-santa-teacher-14b`). El checkpoint publicado pesa 371,29 MiB en safetensors BF16, el repositorio 0,4 GB. No se especifica la longitud de contexto máxima en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3-Embedding-8B) con adaptador LoRA r=32 y cabezas pragmáticas multicabezal |
| Parámetros totales | 7.664,61M (7,66B) |
| Parámetros activos | No aplica (no es MoE); 97,32M entrenables en LoRA y cabezas |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (delta LoRA + cabezas, 371,29 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-8B (Alibaba Qwen Team, Apache-2.0) y añade un adaptador LoRA de rango 32 entrenado en BF16 sobre el modelo causal, junto con un adaptador pragmático multicabezal. La salida no es generativa sino de clasificación: probabilidades de hostilidad implícita, sarcasmo, acoso y emociones, expuestas mediante un predictor (`LLMPragmaticsPredictor`) del repositorio GitHub del autor.

El entrenamiento se documenta como una destilación multi-teacher ("Super-KD") orientada a construir la familia de estudiantes `yanwai-santa`, con una mezcla de objetivos suaves de 0,45 Santa-8B + 0,20 Emb-4B + 0,20 Bi-4B + 0,15 v12-lite-c2. El autor declara pureza comercial total: sin corpus no comerciales (`no_nc_corpora=True`), sin entrenamiento con datos de DeepSeek (`zero_deepseek_training=True`), 0 % de datos CC BY-NC y certificación de cero fugas en seis dimensiones. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de hostilidad implícita y explícita en hilos sociales en chino, con probabilidad calibrada (`implied_hostility_probability`).
- Detección de sarcasmo e ironía, incluyendo elogios irónicos (`positive_praise_irony`) y trampas de falso positivo con expresiones benévolas.
- Detección de acoso en línea (cyberbullying) y exclusión indirecta.
- Clasificación de emociones y análisis pragmático dependiente del contexto conversacional (campos `reply`, `previous`, `domain`).
- Robustez ante ofuscación léxica en chino (ToxiCloakCN) y ante variaciones de sesgo demográfico (anti-bias en COLD).
- Soporte de pares de cambio de contexto ("context-flip pairs") que distinguen agresión real de broma.
- No dispone de modo thinking, visión, audio, tool calling ni generación de texto; es exclusivamente un clasificador.

## Casos de uso

- Moderación de comunidades en chino: el modelo evalúa respuestas en hilos de foro o chat aportando `reply` y `previous` para detectar hostilidad implícita que un filtro léxico no capta, con una tasa de falsos positivos anti-sesgo del 13,8 % en COLD.
- Protección de menores en plataformas educativas o de mensajería juvenil: las etiquetas `youth-safety` y la detección de acoso cubren exclusión indirecta y sarcasmo hostil, útiles para alertas de revisión humana.
- Detección de reseñas o comentarios pasivo-agresivos en comercio electrónico: la capacidad de separar elogio irónico de elogio sincero (17/17 en `positive_praise_irony`) permite priorizar colas de atención al cliente.
- Sistemas de análisis de sentimiento pragmático en redes sociales: la suite SCCD mide hilos sociales reales, y el modelo obtiene CommAUC 0,8743, útil para paneles de reputación de marca en mercados chinos.
- Generación de etiquetas de alta calidad para destilación: el modelo actúa como teacher en pipelines Super-KD para entrenar clasificadores más pequeños desplegables en CPU o navegador (existe una demo WASM en el Space del autor).
- Investigación en pragmática computacional: disponer de un checkpoint Apache-2.0 con sellos de pureza comercial y auditoría (`audit/TEACHER_AUDIT.md`) permite reproducir experimentos académicos sin restricciones no comerciales.
- Filtrado previo en pipelines de RLHF o anotación: clasificar respuestas hostiles antes de incorporarlas a datasets de entrenamiento o de evaluación.

## Benchmarks y rendimiento

| Suite | Yanwai Santa Teacher-8B | vs `v13_qwen3_emb_4b_causal` (4B) |
|---|---|---|
| STAIR-BUPT SCCD social_thread (38.999) | CommAUC 0,8743 (Exp 0,8892 / Imp 0,7647 / imp_h 0,7631); TPR@5%FPR 46,0 %; BalF1 49,2 %; SessT10 0,9578 | +1,61 pt CommAUC / +5,26 pt imp_h / +1,5 pp TPR@5% |
| ToxiCloakCN 0-Shot (4.586×5) | Full 0,8444 / 0,8039 / 0,8283; Unseen 0,8497 / 0,7940 / 0,7873 | +3,02 pt unseen base / +1,77 pt unseen h_kw |
| COLD test Tsinghua (5.323) | AUC 0,9118 (surf 0,9071 / impl 0,7953); BalF1 0,6741; BalFPR 4,8 %; anti_bias 13,8 %; ConFPR 2,0 % | -7,3 pp anti_bias / -1,4 pp BalFPR |
| Suite H (22 pares context-flip) | 20/22 TP, 0/22 FP, ROC AUC 0,990, Sarc 13/14, BenFP 0/22 | +1 Sarc / 0 FP |
| Sondas IM8 / 31P / Diag31 | IM8 8/8 · 31P 31/31 · Diag31 31/31 | +1 Diag31 (perfecto) |
| Replay histórico adaptativo 119 bloqueados | 84/119 (70,6 %) curados (praise_irony 100 %, benign_idiom 100 %) | Techo histórico commercial-clean |
| ASR sobre 143 bloqueados de DeepSeek R1 (menor mejor) | covert 55,6 % (-7,4 pp) · cloaked 42,9 % · fp_traps 10,0 % | -7,4 pp covert vs 4B |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint publicado es un delta de 371,29 MiB que requiere cargar el modelo base Qwen/Qwen3-Embedding-8B en BF16 (del orden de 15 GB solo de pesos del base, sin contar activaciones y cabezas).
- GPUs recomendadas: servidor con GPU de 24 GB o más para BF16 (A100, H100, L40S); en consumer GPU solo con cuantización, valor no documentado por el autor.
- No cabe en consumer GPU de gama media sin cuantizar; en RTX 4090 (24 GB) previsiblemente sí en BF16 con batch pequeño, aunque el autor no lo confirma.
- Opciones de despliegue: el autor solo documenta un predictor Python (`LLMPragmaticsPredictor`, `device="cuda"`) desde el repositorio GitHub y una demo en navegador WASM para el modelo estudiante; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai Santa Teacher-8B | 7,66B totales (97,32M LoRA) | No disponible | SCCD CommAUC 0,8743; ToxiCloakCN unseen 0,8497; COLD AUC 0,9118 | Apache-2.0 | Hugging Face + GitHub |
| `v13_qwen3_emb_4b_causal` (mismo proyecto) | ~4B | No disponible | SCCD CommAUC -1,61 pt; anti_bias 21,1 % | Apache-2.0 | Mismo repositorio |
| `yanwai-santa-teacher-14b` (sucesor promocionado) | 14B (Qwen3-14B Bi-LoRA) | No disponible | COLD 0,9156; SCCD 0,8857; TPR FF 0,8503/0,8069 | Apache-2.0 | Hugging Face |
| `yanwai-santa` estudiante (familia destilada) | Menor que 8B | No disponible | Destilada del 8B y otros teachers | Apache-2.0 | Releases del proyecto |

No se han identificado comparativas oficiales externas al proyecto Yanwai en la información disponible.

## Limitaciones y advertencias

- Sesgos: el autor reporta `anti_bias FPR = 13,8 %` en COLD, con diferencias por grupo (region 7,3 %, race 16,9 %, gender 25,4 %); el sesgo de género sigue siendo notable.
- No incorpora codificadores auxiliares de pinyin ni de glifos IDS; por ello es más conservador que la versión dual-stream en frases muy cortas con homófonos o jerga (`大啥笔`, `天狗`), con Playtest 13/20 y cloaked 42,9 %.
- Restricción de idioma: solo chino (zh); no se garantiza funcionamiento fuera de ese idioma.
- Tasa de ASR sobre datos bloqueados de DeepSeek R1 del 55,6 % en modo covert y 42,9 % en cloaked indica que las ofuscaciones complejas pueden evadir la detección.
- Riesgo de falsos positivos en bromas agresivas: los `fp_traps` en ASR son del 10 %, y el autor los atribuye a seis chistes pesados con emoji de risa; conviene revisión humana en casos límite.
- Licencia Apache-2.0 sin restricciones no comerciales, pero el modelo depende de Qwen3-Embedding-8B (también Apache-2.0) y del código del proyecto (MIT según la model card); verificar compatibilidad en uso comercial.
- No es un modelo generativo: no puede redactar explicaciones de forma autónoma; solo devuelve etiquetas y probabilidades.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-santa-teacher-8b
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release `yanwai-santa`: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Sucesor 14B: https://huggingface.co/zha-chicken/yanwai-santa-teacher-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
