# onemunanoyo/Saiji-110M

## Resumen

Saiji-110M es un clasificador ligero de moderación de contenido en japonés, desarrollado por el usuario onemunanoyo, que realiza fine-tuning completo sobre `ku-nlp/deberta-v3-base-japanese` (arquitectura DeBERTa-v3, 160,4 millones de parámetros). El modelo resuelve la detección multi-etiqueta de 10 categorías de infracción (insultos, comparaciones incendiarias, discurso de odio, amenazas, acoso sexual, doxxing, comportamiento de "pigeon", backseating/spoilers, spam y autolesión) en chats de redes sociales y retransmisiones en directo en japonés.

Su relevancia radica en la eficiencia: funciona en CPU sin GPU (~143 ms por comentario) y alcanza 332–464 muestras por segundo en una sola Tesla T4, aproximadamente 10 veces más rápido que el modelo hermano Saiji-4B. Emite puntuaciones de probabilidad independientes (sigmoide, 0,00–1,00) por etiqueta, con umbrales ajustables por canal guardados en `label_config.json`. Está pensado como señal auxiliar de moderación, no como sistema de aplicación automática irreversible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (DebertaV2ForSequenceClassification) |
| Parámetros totales | 160.468.234 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la inferencia trunca a `max_seq_length` definido en `label_config.json`) |
| Tipos de cuantización | No disponible; pesos guardados en float32 (642 MB) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ku-nlp/deberta-v3-base-japanese` (Kyoto University NLP Lab, preentrenado sobre el corpus LLM-jp v1.0.1: Wikipedia, mC4, The Pile y The Stack) y se somete a fine-tuning completo para clasificación de secuencias multi-etiqueta con 10 cabezas independientes y activación sigmoide. No se trata de un modelo generativo, sino de un encoder que produce una probabilidad por etiqueta.

El entrenamiento se realizó exclusivamente sobre el subconjunto japonés (11.950 filas de entrenamiento / 1.125 de validación) de la mezcla de moderación usada también para Saiji-0.8B, Saiji-2B y Saiji-4B. Las fuentes son: un dataset sintético propio con aumentaciones (9.748 filas), un corpus propio de chat de retransmisión limpio (1.953 filas) y `inspection-ai/japanese-toxic-dataset` con licencia Apache-2.0 (249 filas). No se incluyeron datasets no comerciales chinos ni coreanos (ToxiCN, UnSmile, TOCP, BEEP!). Los pesos se guardan en float32 por estabilidad numérica, ya que DeBERTa-v3 puede desbordar en fp16 puro.

## Capacidades

- Clasificación multi-etiqueta en japonés con 10 categorías de infracción: `insult_harassment`, `comparison_flame`, `hate_discrimination`, `threat_violence`, `sexual_harassment`, `privacy_doxxing`, `pigeon`, `backseating_spoiler`, `spam_troll` y `self_harm`.
- Salida de probabilidades independientes (sigmoide) por etiqueta, con umbrales por defecto ajustados en validación (desde 0,20 hasta 0,90 según la categoría).
- Detección de insultos ofuscados con caracteres sustitutos (por ejemplo, `56せ`, `ﾀﾋね`).
- Procesamiento directo de texto crudo de comentario japonés, sin prefijo `[Comment] ` (a diferencia de los modelos Qwen3.5 Saiji-*B).
- Inferencia en CPU, Apple Silicon MPS y GPU NVIDIA.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un clasificador puro.

## Casos de uso

- Moderación de chat en directo en plataformas de streaming japonesas: el modelo procesa comentarios en tiempo real con 332–464 muestras/s en una T4 y una tasa de falsos positivos del 1,42 % sobre chat real limpio, lo que permite filtrar sin interrumpir la conversación.
- Filtrado previo en foros y redes sociales japonesas: al emitir probabilidades por etiqueta, el sistema puede aplicar umbrales estrictos en categorías graves (`self_harm`, `threat_violence`) y más laxos en otras (`comparison_flame`), reduciendo la carga de revisión humana.
- Enrutado a revisión humana: las puntuaciones y el campo `flagged` permiten construir colas de moderación priorizadas por gravedad en lugar de revisar todo el volumen.
- Detección de doxxing y filtración de identidad en comunidades de fans: la etiqueta `privacy_doxxing` con umbral 0,20 detecta menciones de información personal o insinuaciones sobre identidades, útil en comunidades con riesgo de acoso.
- Protección frente a spoilers y backseating en comunidades de videojuegos: las etiquetas `backseating_spoiler` (umbral 0,40) y `pigeon` (0,55) permiten avisar o silenciar comentarios que arruinan la experiencia de otros espectadores.
- Despliegue en entornos sin GPU: con ~143 ms por comentario en CPU, es viable en servidores modestos o en el borde para prefiltrar antes de enviar a modelos mayores.
- Señal complementaria en pipelines multiidioma: para chats mixtos, el modelo actúa como primer filtro en japonés y deriva el resto a los modelos Saiji-0.8B/2B/4B.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| A — Plantillas no vistas (ja, n=500) | Macro PR-AUC | 0,9838 |
| A — Plantillas no vistas (ja, n=500) | Any-Harmful F1 | 0,9177 (Prec 0,9449, Rec 0,8920, FPR 5,2 %) |
| A — Por etiqueta | F1 | threat_violence 1,000; privacy_doxxing 1,000; self_harm 1,000; hate_discrimination 0,980; pigeon 0,980; sexual_harassment 0,939; insult_harassment 0,889 |
| B — SNS público japonés real (ja, n=45) | Macro PR-AUC | 0,8944 |
| B — SNS público japonés real (ja, n=45) | Any-Harmful F1 | 0,5000 (FPR 2,7 %) |
| C — Chat real de streamers (ja, n=917, limpio) | FPR | 1,42 % (13/917) |
| Velocidad — Tesla T4 | Throughput | 332–464 muestras/s |
| Velocidad — CPU (batch=1) | Latencia | 143 ms/comentario (7,0 comentarios/s) |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 (el repo ocupa 0,6 GB y los pesos 642 MB); no requiere cuantización para caber en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 1 GB de VRAM; el autor reporta 332–464 muestras/s en una Tesla T4.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX moderna, e incluso en Apple Silicon vía MPS.
- CPU: viable sin GPU a ~143 ms por comentario en modo batch=1.
- Opciones de despliegue: `transformers` (AutoModelForSequenceClassification), text-embeddings-inference y endpoints compatibles (según los tags del Hub).
- Latencia y throughput: 143 ms/comentario en CPU; 332–464 muestras/s en T4 (~10 veces más rápido que Saiji-4B).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Saiji-110M | 160,5 M | ja | No disponible | Apache-2.0 | Clasificador DeBERTa-v3, 10 etiquetas, rápido en CPU |
| Saiji-0.8B | No disponible | ja/en/ko/zh-Hans/zh-Hant | No disponible | No disponible | Modelo hermano Qwen3.5, 5 idiomas, mejor en casos límite |
| Saiji-2B | No disponible | ja/en/ko/zh-Hans/zh-Hant | No disponible | No disponible | Modelo hermano Qwen3.5, 5 idiomas |
| Saiji-4B | No disponible | ja/en/ko/zh-Hans/zh-Hant | No disponible | No disponible | Modelo hermano Qwen3.5; ~10 veces más lento que Saiji-110M en T4 |

## Limitaciones y advertencias

- Solo japonés (`lang="ja"`): para chats en inglés, coreano, chino o mixtos debe usarse Saiji-0.8B, Saiji-2B o Saiji-4B.
- Diseñado como señal auxiliar de moderación: el autor advierte explícitamente de no usarlo para sanciones irreversibles sin revisión humana o reglas complementarias.
- Riesgo de falsos positivos en plantillas no vistas (FPR 5,2 % en el benchmark A) y rendimiento más bajo en SNS real (Any-Harmful F1 0,5000 en el benchmark B con n=45, muestra pequeña).
- Los umbrales por defecto están ajustados en validación y pueden requerir recalibración por canal o comunidad.
- El modelo no genera texto ni razona: no puede explicar sus decisiones más allá de las puntuaciones por etiqueta.
- Los pesos en float32 son necesarios por posible desbordamiento de DeBERTa-v3 en fp16 puro.
- Parte de los datos de entrenamiento son propietarios del autor, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia Apache-2.0 en modelo y modelo base, pero conviene verificar las atribuciones de los datasets externos en despliegues comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Saiji-110M
- Modelo base: https://huggingface.co/ku-nlp/deberta-v3-base-japanese
- Dataset externo: https://github.com/inspection-ai/japanese-toxic-dataset
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
