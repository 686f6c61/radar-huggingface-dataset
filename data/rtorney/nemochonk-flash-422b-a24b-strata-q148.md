# RTorney/NemoChonk-Flash-422B-A24B-Strata-Q148

## Resumen
NemoChonk-Flash-422B-A24B-Strata-Q148 es una cuantización asimétrica de tres niveles del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario RTorney (Ruben Torney). El modelo base es un Mixture-of-Experts (MoE) de arquitectura Mistral 5 Flash con 422.000 millones de parámetros totales y 24.000 millones activos por token, ventana de contexto de 1.048.576 tokens y capacidad de visión (pipeline image-text-to-text). El objetivo de esta versión es reducir el peso del modelo original de 240,57 GiB a 149,65 GiB en texto (155,15 GiB con el módulo de predicción multi-token y el codificador de visión), de modo que pueda ejecutarse en estaciones de trabajo locales con 48 GiB de VRAM y 128 GiB de RAM sin recurrir a paginación en NVMe.

La cuantización mantiene el tronco denso en FP8-E4M3 con bloques de 32 (UE8M0), conserva embeddings, lm_head, normalizaciones, routers e hyper-connections en BF16/F32 sin pérdida, y aplica tres niveles de precisión a los expertos enrutados según su frecuencia de activación: los expertos "calientes" (top-56 por capa, 2.016 en total) se mantienen en MXFP4 nativo sin pérdida (4,25 bpw), los "templados" pasan a Strata S3_K (3,25 bpw) y los "fríos" a Strata S2_K (2,25 bpw). El autor reporta una fidelidad media de 19,97 dB de SQNR y 0,99417 de similitud coseno en la salida de las 36 capas MoE.

Es relevante porque propone una alternativa práctica a la inferencia en la nube para un modelo de 422B: la cuantización asimétrica basada en telemetría real de enrutamiento (distribución Zipf) permite que el 52,66 % del tráfico de tokens recaiga sobre expertos que caben íntegros en GPU, mientras el resto se reparte entre RAM y VRAM. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamaño del repo figura como 0,0 GB, por lo que la disponibilidad efectiva de los pesos no está confirmada por los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Mistral 5 Flash), 92 subcapas, 52 bloques: 12 bloques DSA (topk=2048) + 40 bloques GDP |
| Parametros totales | 422B |
| Parametros activos | 24B (10 de 512 expertos enrutados + 1 experto compartido siempre activo, en 36 capas MoE) |
| Longitud de contexto | 1.048.576 tokens (1M), con caché KV en FP8 e indexador DSA en FP8 |
| Tipos de cuantizacion | FP8-E4M3 block-32 (UE8M0) en tronco denso y mixers; MXFP4 nativo sin pérdida (4,25 bpw) en expertos calientes; Strata S3_K (3,25 bpw) en expertos templados; Strata S2_K (2,25 bpw) en expertos fríos; BF16/F32 sin pérdida en embeddings, lm_head, normas, routers e hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Strata nativo (sin GGML); shards separados strata-mtp y strata-vision |
| Tamano texto | 149,65 GiB (frente a 235+ GiB del upstream) |
| Tamano completo | 155,15 GiB (incluye MTP de 3,82 GiB y visión de 1,69 GiB) |
| Fidelidad MoE | 19,97 dB SQNR medio, 0,99417 coseno de salida medio (mín. 15,76 dB / 0,98668; máx. 27,65 dB / 0,99914) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo base es un MoE de Mistral 5 Flash con 422B de parámetros totales y 24B activos, compuesto por 52 bloques y 92 subcapas. Doce bloques emplean DSA (atención dispersa con topk=2048) y cuarenta emplean GDP. Cada token se enruta a 10 de 512 expertos enrutados más un experto compartido siempre activo, lo que da un total de 18.432 expertos enrutados repartidos en 36 capas MoE. El checkpoint upstream se distribuye en BF16 + MXFP4 y pesa 240,57 GiB.

La innovación de esta versión es la cuantización asimétrica en tres niveles calibrada con tráfico real: el autor ejecutó un forward exacto sobre 32 secuencias de 384 tokens y observó que la activación de expertos sigue una ley de potencias Zipf. Los 2.016 expertos más frecuentes (10,9 % del total) absorben el 52,66 % del tráfico de enrutamiento (hasta el 65,4 % en la capa L33) y se conservan en MXFP4 sin pérdida (21,96 GiB, fijados en VRAM). Los 6.432 expertos templados (35,65 % del tráfico) se cuantizan con Strata S3_K (53,59 GiB) usando fwht64 + Block-LDL + MACaQ, y los 9.984 expertos fríos (11,69 % del tráfico, 0 % en capas de borde) con Strata S2_K (57,58 GiB). No se practica poda ni eliminación de capas. El paquete incluye además un shard de predicción multi-token (MTP, profundidad 3) de 3,82 GiB con 64 expertos MXFP4, 128 S3_K y 320 S2_K (coseno 0,98278), y un codificador de visión ViT de 30 capas de 1,69 GiB con patch-merge nativo a 1540 px.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en un modelo MoE de 422B con 24B activos.
- Capacidad de visión: pipeline image-text-to-text con codificador ViT de 30 capas y patch-merge nativo a 1540 px.
- Predicción multi-token (MTP, profundidad 3) para decodificación especulativa, con shard dedicado de 3,82 GiB.
- Ventana de contexto de 1.048.576 tokens, con caché KV en FP8 e indexador DSA en FP8 para atender contextos largos.
- Atención dispersa (DSA, topk=2048) en 12 de los 52 bloques, orientada a eficiencia en contexto largo.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repositorio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso
- Inferencia local de un modelo de 422B en estaciones de trabajo de doble GPU: el formato Strata-Q148 reduce el peso a 149,65 GiB (155,15 GiB con MTP y visión), lo que permite cargarlo en 48 GiB de VRAM más 128 GiB de RAM sin paginación en NVMe. Es el escenario principal declarado por el autor.
- Procesamiento de documentos extensos y análisis de repositorios completos: la ventana de 1M tokens con caché KV en FP8 y atención DSA (topk=2048) permite pasar manuales, bases de código o expedientes largos en una sola petición sin troceado.
- Decodificación especulativa acelerada: el shard MTP de profundidad 3 (3,82 GiB, 53,41 % de tráfico MXFP4, coseno 0,98278) puede usarse como borrador para reducir la latencia de generación en el modelo principal.
- Tareas multimodal imagen-texto: el codificador de visión ViT de 30 capas (1,69 GiB, 1540 px) permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas y documentos escaneados.
- Despliegue en una sola GPU de 96 GiB (RTX PRO 6000) con 128 GiB de RAM: el tronco denso, los 2.016 expertos calientes y unos 4.500 expertos templados caben en VRAM, lo que reduce la latencia de los tokens que caen en esos expertos.
- Despliegue en estaciones con memoria unificada de 192–256 GiB: el paquete completo (texto, MTP y visión) queda residente al 100 % en memoria unificada, útil para prototipado e investigación sin infraestructura de centro de datos.
- Evaluación de técnicas de cuantización asimétrica: el repositorio publica telemetría por capa (SQNR, coseno de salida, coseno latente) y el mapa de colocación de memoria, lo que sirve como referencia reproducible para investigar cuantización guiada por enrutamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio MoE (36 capas) | 19,97 dB |
| Coseno de salida medio | 0,99417 |
| SQNR mínimo / máximo | 15,76 dB (0,98668) / 27,65 dB (0,99914) |
| Coseno latente medio | 0,99745 |
| Coseno del shard MTP (d=3) | 0,98278 |
| Trafico absorbido por expertos calientes | 52,66 % (pico 65,4 % en L33) |
| Trafico absorbido por expertos templados | 35,65 % |
| Trafico absorbido por expertos fríos | 11,69 % |

## Requisitos de hardware
- VRAM y memoria: 176 GiB de memoria rápida total (48 GiB VRAM + 128 GiB RAM) para el objetivo principal, con 38,5 GiB de VRAM ocupados por el tronco denso y los 2.016 expertos calientes MXFP4, 111,2 GiB de RAM para S3_K y S2_K, y unos 9,5 GiB de VRAM libres para la caché KV en FP8.
- GPU recomendadas: 2x RTX 3090 o 2x RTX 4090 (48 GiB VRAM) con 128 GiB RAM como configuración objetivo; 1x RTX PRO 6000 (96 GiB VRAM) con 128 GiB RAM para mayor residencia en VRAM; 2x RTX 5090 (64 GiB VRAM) con 128 GiB RAM para hardware FP4 nativo; 1x RTX 3090/4090 (24 GiB VRAM) con 192 GiB RAM en modo de descarga intensiva a RAM.
- Memoria unificada: estaciones con 192–256 GiB o más pueden mantener el paquete completo residente al 100 %.
- Cabe en GPU de consumo: sí, en configuraciones de doble RTX 3090/4090 o doble RTX 5090; en una sola GPU de 24 GiB solo con descarga parcial a RAM.
- Opciones de despliegue: el formato es Strata nativo y el autor indica explícitamente "Zero GGML", por lo que no hay soporte GGUF declarado; no se especifican motores de inferencia compatibles (vLLM, llama.cpp, Ollama, TGI: no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Strata-Q148 (este) | 422B totales / 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Repo HF, 0 descargas, 1 like, tamaño de repo 0,0 GB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (upstream) | 422B totales / 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Checkpoint oficial de Mistral; 240,57 GiB en BF16 + MXFP4 |
| Otras cuantizaciones del mismo modelo base | 422B totales / 24B activos | 1.048.576 | dependiente del autor | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La cuantización introduce pérdida: el SQNR mínimo por capa es de 15,76 dB (coseno 0,98668), por debajo de la media de 19,97 dB; las tareas sensibles a la precisión numérica pueden degradarse.
- El formato es Strata nativo sin soporte GGML, lo que limita las opciones de despliegue a los motores que implementen ese formato; no se documentan motores compatibles.
- El repositorio muestra 0 descargas, 1 like y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o accesibles; conviene verificar antes de planificar su uso.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other": las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE.md del repositorio.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni evaluación en tareas estándar; no se han publicado benchmarks de calidad del modelo base ni de la versión cuantizada.
- El requisito de 48 GiB de VRAM más 128 GiB de RAM (176 GiB de memoria rápida) queda fuera del alcance de estaciones de trabajo convencionales; en configuraciones de una sola GPU de 24 GiB la mayor parte de los expertos se sirve desde RAM, con la latencia asociada.
- El modelo base es una versión "Preview", por lo que su comportamiento y su licencia pueden cambiar en versiones posteriores.
- No se especifican capacidades de tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/RTorney/NemoChonk-Flash-422B-A24B-Strata-Q148
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Sitio del autor: https://rubentorney.com
- Licencia: LICENSE.md en el repositorio de Hugging Face (no se proporciona URL directa)
