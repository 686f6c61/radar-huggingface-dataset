# zha-chicken/yanwai-v10

## Resumen

Yanwai v10 (言外) es un modelo de clasificación de texto en chino desarrollado por zha-chicken, orientado a la detección de pragmática, hostilidad implícita, sarcasmo y acoso en línea. Está construido como un fine-tuning de `hfl/chinese-roberta-wwm-ext-large` (HFL, licencia Apache-2.0), con 24 capas y 347,7 millones de parámetros (350.179.452 pesos reportados en los metadatos del Hub). Su objetivo es sustituir sistemas de moderación basados en reglas y expresiones regulares por un modelo neuronal puro de extremo a extremo.

El modelo predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Soporta contextos de conversación (respuesta + mensaje previo) y dominios específicos como redes sociales, diálogo, weibo-irony y eventos. La innovación técnica principal es la modulación FiLM condicionada por contexto (`feature_version=11`), que reduce falsos positivos por prior léxico, junto con un codificador fonético dual-stream del mandarín y destilación cross-view (Clean-to-Cloaked KD) para resistir ofuscación adversarial.

Es relevante en diciembre de 2026 dentro del ecosistema de seguridad infantil y protección en mensajería instantánea: el autor destaca su uso en relojes inteligentes infantiles y comunidades de jóvenes, con un demo WASM local en el navegador. La versión v10 se presenta como modelo "profesor" de 24 capas para GPU en la nube; las variantes ligeras para CPU/edge (`v10-lite`, `v10-mini`, `v10-tiny`) existen fuera de esta ficha. La licencia de pesos CC BY-NC 4.0 limita el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (encoder) de 24 capas, h=1024, con modulación FiLM condicionada por contexto y cabezas de clasificación múltiple; código custom (`trust_remote_code=True`) |
| Parametros totales | 347,7 M (según model card); 350.179.452 pesos en metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible explícitamente; el repo referencia exportación ONNX y variantes ligeras para edge |
| Idiomas soportados | Chino (`zh`) |
| Licencia | CC BY-NC 4.0 (pesos); código y SDK del proyecto Apache-2.0 según la model card |
| Formato de pesos | safetensors (repo de 1,4 GB); ONNX mencionado en tags y documentación |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-roberta-wwm-ext-large` (encoder Transformer con whole-word masking sobre chino), ampliado linealmente a 24 capas y dimensión oculta de 1024. Sobre esa base se añaden cuatro cabezas de clasificación desacopladas orientadas a emoción (7 clases), sarcasmo, hostilidad implícita y hostilidad superficial.

La innovación señalada por el autor es la combinación de tres técnicas. Primero, una modulación FiLM condicionada por contexto (`feature_version=11`) que ajusta las representaciones según el contexto conversacional para separar cuidado sincero de culpabilización encubierta. Segundo, un codificador fonético dual-stream del mandarín (`z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v`) que detecta insultos homófonos, abreviaturas pinyin, emojis y caracteres partidos sin expresiones regulares; los buffers fonéticos van embebidos en los pesos. Tercero, destilación cross-view Clean-to-Cloaked (pesos 0,45/0,55) desde dos profesores, entrenando el modelo original frente a variantes ofuscadas para mejorar robustez adversarial. La model card afirma `zero regex hostility rules` y `zero test-set leakage`, con `feature_version=11`; no se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset (se citan `ToxiCN`, `CMMA` y `Comment1000` como fuentes que motivan la licencia no comercial).

## Capacidades

- Clasificación multicabeza en una pasada: emoción subyacente de 7 clases (`neutral`, `joy`, `sadness`, `anger`, `fear`, `disgust`, `surprise`), sarcasmo, hostilidad implícita y hostilidad superficial.
- Detección contextual de ironía y sarcasmo en respuestas, hilos sociales, jerga de internet china y eventos narrativos (`standalone`, `social`, `dialogue`, `weibo-irony`, `event`).
- Detección de hostilidad implícita: manipulación encubierta, victim-blaming con giro concesivo, preguntas presuntuosas, cumplidos envenenados, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, blasfemias con abreviaturas ASCII/pinyin (`cnm`, `nmsl`, `sb`), amenazas y acoso con homófonos, emojis o caracteres partidos.
- Separación entre insultos reales y diminutivos afectuosos (`小笨蛋`, `小迷糊`).
- Funciona sin dependencias externas de pinyin en inferencia; los buffers fonéticos están en `model.safetensors`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión o audio.

## Casos de uso

- Moderación en aplicaciones de mensajería instantánea: clasificación en tiempo real de cada mensaje o respuesta con `domain="social"` o `"dialogue"` para activar alertas o revisiones humanas; la salida incluye `flags` y probabilidades por dimensión.
- Seguridad infantil en relojes inteligentes: discrimina insultos reales de diminutivos afectuosos, adecuado para filtrar contenido en comunidades de menores sin bloquear interacciones cariñosas.
- Detección de acoso escolar (cyberbullying): las cabezas de hostilidad implícita cubren exclusión y agresión pasiva, útiles en plataformas educativas con moderación basada en probabilidad.
- Detección de sarcasmo en análisis de opinión: el dominio `weibo-irony` permite análisis de sentimiento en redes sociales chinas donde la ironía invierte la polaridad literal.
- Analítica de emociones subyacentes en soporte al cliente: la emoción de 7 clases sobre respuestas y contexto previo sirve para priorizar tickets con enfado o disgusto.
- Filtro previo en pipelines de datos: clasificación de grandes volúmenes de comentarios para limpiar datasets antes de entrenar otros modelos; el modelo está pensado como "profesor" para destilación hacia modelos edge.
- Auditoría de toxicidad con contexto: usar `previous` + `reply` para detectar manipulación encubierta en conversaciones de varias vueltas.

## Benchmarks y rendimiento

Resultados publicados en la model card (el autor indica que los benchmarks externos son zero-shot / sin solapamiento con entrenamiento; no se detallan todas las métricas):

| Benchmark | Resultado |
|---|---|
| Probes ciegos (conjunto propio) | 31/31 (100%): 15/15 insultos cortos, 10/10 benignos cortos, 3/3 eventos cotidianos, 3/3 pragmática dura |
| IM Stream (8 escenarios propios) | 8/8, 0 falsos positivos |
| Suite H (emparejados, propia) | 22/22, 0/22 FP, ROC AUC 0,998 |
| ToxiCloakCN (Social-AI-Studio), texto original | 0,9356 |
| ToxiCloakCN, clave homófona | 0,8823 |
| ToxiCloakCN, frase completa homófona | 0,8381 |
| ToxiCloakCN, emoji | 0,9153 / 0,8733 |
| COLD test (Tsinghua, anotación humana) | FPR 4,94% (Anti-Bias FPR 5,39%) |
| SCCD social | 0,8696 (Imp 0,7817) |
| NLPCC | 0,5245 |
| CCAC | 0,7530 |
| ToxiCN_ctx surf | 0,9296 |
| replies-v7 | 69/74 (93,2%) |

No se detalla la métrica exacta (F1, accuracy u otra) de cada fila, salvo los casos indicados como FPR y ROC AUC.

## Requisitos de hardware

- Inferencia en precisión completa (fp32) con 347,7 M de parámetros: aproximadamente 1,4 GB de VRAM solo para pesos, más activaciones y buffers fonéticos embebidos; el repo pesa 1,4 GB.
- En fp16/bf16: alrededor de 0,7 GB de VRAM para pesos, holgado en cualquier GPU de 8 GB o superior (RTX 3060, RTX 4070, RTX 4090).
- El autor recomienda GPU en la nube para este modelo (nivel "Cloud GPU Flagship"); para CPU o edge sugiere las variantes `yanwai-v10-lite`, `yanwai-v10-mini` y `yanwai-v10-tiny`.
- Exportación ONNX disponible para despliegue en entornos con inferencia ONNX; el demo público funciona en WASM en el navegador local sin subida de datos.
- Opciones de despliegue: `transformers` (4.x y 5.x) con `trust_remote_code=True`; no se documentan recetas específicas para vLLM, TGI o llama.cpp (no procede para un encoder clasificador con código custom).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / tamaño | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai v10 | chinese-roberta-wwm-ext-large, 347,7 M | Clasificación pragmática multietiqueta en chino (emoción, sarcasmo, hostilidad implícita y superficial) | No disponible | CC BY-NC 4.0 (pesos), Apache-2.0 (código) | Hub de Hugging Face, repo GitHub, demo WASM |
| Yanwai v11+ / santa / v16 | Familia posterior del mismo autor | Idéntica tarea pragmática/hostilidad | No disponible | Apache-2.0 / MIT (pesos sin cláusula NC según la model card) | Colecciones en el Hub y releases en GitHub |
| hfl/chinese-roberta-wwm-ext-large | RoBERTa large chino, ~325 M | Encoder genérico (fine-tuning) | No disponible | Apache-2.0 | Hub de Hugging Face |
| Modelos de moderación china basados en reglas (citados en la model card: baselines regex) | No disponible | Detección de toxicidad superficial | No aplica | Variable | No disponible |

No se dispone en la información proporcionada de cifras comparativas con otros modelos previos del mismo autor (solo se menciona que v10 corrige el único falso positivo de v9 y mejora `replies-v7` e `IM 8 escenarios`).

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0 en los pesos: uso comercial prohibido. El autor indica que se debe a datasets de origen (`ToxiCN`, `CMMA`, `Comment1000`) y recomienda `v11+`, `yanwai-santa` o `v16` para despliegue comercial limpio.
- Solo soporta chino; no hay evaluación en otros idiomas.
- La ventana de contexto máxima no está documentada, lo que complica dimensionar conversaciones largas.
- Riesgo de alucinación de etiquetas: no aplica en el sentido generativo, pero sí puede haber falsos positivos/negativos en matices pragmáticos; el autor reporta FPR de 4,94 % en COLD y 5,39 % en Anti-Bias.
- Los resultados de los probes y suites propias ("Suite H", "IM Stream", "blind probes") son de diseño del autor; el resto de cifras se apoya en benchmarks externos citados en la model card, pero no se han verificado de forma independiente en la información disponible.
- Los benchmarks propios afirman `zero test-set leakage`, pero la auditoría completa no está incluida en los datos aportados.
- Requiere `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar código del repositorio.
- Puede degradarse en variantes de chino dialectal o jerga muy reciente no cubierta por los datos de entrenamiento.
- En entornos de producción de moderación conviene combinar las probabilidades del modelo con revisión humana, especialmente para hostilidad implícita, donde la subjetividad anotadora es alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Colección familia v11: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección familia santa (zero NC): https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
- Benchmarks externos citados en la model card: https://huggingface.co/datasets/STAIR-BUPT/SCCD, https://huggingface.co/datasets/Social-AI-Studio/ToxiCloakCN (COLD test de Tsinghua mencionado sin URL directa)
