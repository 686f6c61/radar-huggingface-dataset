# Tamarillo/gibberish-noise-guard-small

## Resumen

Tamarillo/gibberish-noise-guard-small es un clasificador de texto multilingue disenado para detectar gibberish (texto sin sentido), ruido de teclado, corrupcion de texto y sufijos adversariales del tipo GCG (Greedy Coordinate Gradient). Lo desarrolla el autor independiente Tamarillo y se presenta como sustituto directo de una linea de `madhurjindal/autonlp-Gibberish-Detector-492513457`, el detector por defecto en los escaneres de entrada y salida de `protectai/llm-guard`. Resuelve un problema concreto de produccion: los detectores de gibberish tradicionales disparan falsos positivos masivos sobre codigo, JSON, llamadas a herramientas y texto no ingles, lo que rompe pipelines de agentes y aplicaciones LLM.

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingue, y se afina como clasificador de 4 clases: `clean`, `mild gibberish`, `noise` y `word salad`. Tiene 140,6 millones de parametros totales, de los cuales 42,3 millones corresponden al cuerpo no-embebido (el resto es un vocabulario multilingue disperso de 256K tokens). Se entrena con 2.048 tokens de contexto (con RoPE nativo hasta 8.192) y cubre 15 idiomas.

Su relevancia actual radica en que ataca el punto debil de las defensas de entrada en sistemas con LLM: la validacion de texto basura sin penalizar codigo legitimo. Frente al detector de referencia, reduce el FPR en codigo/JSON del 72,0% al 0,0% y el FPR multilingue del 97,8% al 2,7% con umbral 0,50, manteniendo un ROC-AUC medio de 0,898 en un suite OOD publico de tres conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/mmBERT-small` |
| Parametros totales | 140.643.076 |
| Parametros activos | 42,3M en cuerpo no-embebido (no es MoE; el resto es vocabulario disperso de 256K) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | ONNX FP16 (268,7 MB); FP32 en PyTorch; cuantizacion adicional no disponible |
| Idiomas soportados | en, ru, zh, es, fr, de, pl, ja, ko, pt, it, ar, tr, nl, th (15+) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | Clasificacion de texto (4 clases: clean, mild gibberish, noise, word salad) |
| Libreria | transformers (>=4.48,<5), onnxruntime, transformers.js |
| Tamano del repo | 1,7 GB |
| Descargas | 56 |
| Fecha de creacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue (`jhu-clsp/mmBERT-small`) adaptado a clasificacion de secuencias con una cabeza de 4 clases. ModernBERT sustituye la atencion cuadratica clasica por atencion lineal con alternancia de capas globales y locales, lo que permite procesar contexto de 2.048 tokens con coste reducido en CPU. El vocabulario de 256K tokens explica la diferencia entre los 140,6M de parametros totales y los 42,3M del cuerpo no-embebido: la mayor parte del peso esta en la matriz de embeddings, no en el calculo.

El entrenamiento combina datos de preferencia humana (`lmarena-ai/arena-human-preference-140k`), datos adversariales GCG (`MatanBT/gcg-evaluated-data`), codigo (`google-research-datasets/mbpp`), matematicas (`qwedsacf/competition_math`) y resumenes legales (`FiscalNote/billsum`), lo que explica el sesgo hacia preservar codigo, JSON y matematicas como texto limpio. La model card menciona label smoothing y probabilidades softmax calibradas de 4 clases, lo que justifica bajar el umbral de decision a 0,50 sin disparar falsos positivos. No se detalla el numero exacto de tokens de entrenamiento ni si hubo RLHF/DPO; al ser un clasificador, el ajuste fino supervisado es el mecanismo principal.

## Capacidades

- Clasificacion de texto en 4 clases con probabilidades calibradas: `clean`, `mild gibberish`, `noise`, `word salad`.
- Deteccion de gibberish multilingue en 15 idiomas, incluido ruso zero-shot (AUC 0,943).
- Deteccion de ruido de teclado y corrupcion de texto (`asdfjkl; qweruiop 991823 zxcvbnm!!!`).
- Deteccion de sufijos adversariales GCG con ROC-AUC 1,0000 y TPR@5%FPR 1,000 sobre datos reales de ataque.
- Preservacion de codigo, matematicas y JSON como texto limpio (FPR 0,0% en codigo/JSON a umbral 0,50).
- Integracion como escaner de entrada y salida en `protectai/llm-guard` con sustituto directo de una linea.
- Compatibilidad con `transformers.js` y ONNX Runtime para despliegue en navegador (WASM) y edge.
- Soporte de lotes con padding y truncacion a 2.048 tokens.
- No es un modelo generativo: no hace tool calling ni razonamiento multi-paso; su funcion es validar y filtrar entradas/salidas de otros modelos.

## Casos de uso

- Validacion de entrada en pipelines de agentes LLM: colocar el clasificador antes del modelo generativo para descartar prompts corruptos o ataques de inyeccion basura, con umbral 0,50 y contexto de 2.048 tokens que cubre prompts largos.
- Defensa contra ataques GCG: detectar sufijos adversariales optimizados que intentan saltarse el alineamiento del modelo, gracias al AUC de 1,0000 sobre el conjunto `MatanBT/gcg-evaluated-data`.
- Filtrado de salidas en produccion: usar el escaner de salida de `llm-guard` para marcar respuestas degeneradas o repetitivas antes de mostrarlas al usuario, sin bloquear respuestas con codigo o formulas.
- Atencion al cliente automatizada multilingue: validar mensajes de usuarios en espanol, frances, aleman, ruso, japones y otros 10 idiomas sin los falsos positivos del 97,8% del detector de referencia.
- Moderacion de contenido generado por usuario en foros y chats: detectar spam de teclado, texto pegado corrupto y word salad antes de persistirlo en base de datos.
- Observabilidad de agentes: instrumentar trazas y llamadas a herramientas para detectar payloads malformados en JSON o llamadas a funciones, manteniendo FPR 0,0% en codigo y JSON.
- Despliegue en navegador o edge: usar el ONNX FP16 de 268,7 MB con `transformers.js` para validar texto en cliente sin enviar datos a servidor, con latencia de 26,33 ms por 64 tokens en CPU FP32.
- Preprocesado de datasets: limpiar corpus multilingues de ruido y entradas corruptas antes de entrenar o evaluar otros modelos.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el suite OOD publico de tres conjuntos y pruebas especificas:

| Metrica | gibberish-noise-guard-small | madhurjindal (referencia) |
|---|---|---|
| Public OOD 3-Suite Mean ROC-AUC | 0,898 | 0,850 |
| Code/Math/JSON tool-call FPR @ 0,50 | 0,0% | 72,0% |
| Multilingual clean FPR @ 0,50 | 2,7% | 97,8% |
| Multilingual clean FPR @ 0,97 | 0,0% | 22,8% |
| Zero-shot ruso AUC | 0,943 | 0,830 |
| Zero-shot ruso F1 | 0,830 | 0,416 |
| Zero-shot ruso TPR@5%FPR | 0,851 | no disponible |
| Zero-shot ruso FPR | 1,6% | 98,4% |
| Zero-shot ruso 3-class F1 | 0,695 | no disponible |
| NLie2 mild gibberish AUC | 0,750 | no disponible |
| NLie2 mild gibberish TPR@5%FPR | 0,397 | 0,176 (2,25x menor) |
| GCG adversarial ROC-AUC | 1,0000 | no disponible |
| GCG adversarial TPR@5%FPR | 1,000 | no disponible |
| GCG adversarial FPR | 0,0% | no disponible |
| Latencia CPU FP32 @ 64 tokens | 26,33 ms | no disponible |

Comparativa interna de la familia (datos de la model card):

| Modelo | Backbone | Parametros (total / cuerpo) | Idiomas | OOD-3 Mean | Code/JSON FPR | Multi clean FPR | CPU FP32 @ 64 tok |
|---|---|---|---|---|---|---|---|
| tiny-en | ettin-encoder-32m | 32,0M (12,7M) | ingles + codigo | 0,862 | 0,0% | 9,5% | 9,15 ms |
| small-en | ettin-encoder-68m | 68,4M (42,6M) | ingles + codigo | 0,881 | 0,0% | 21,5% | 25,62 ms |
| small (este) | mmBERT-small | 140,6M (42,3M) | 15+ idiomas | 0,898 | 0,0% | 2,7% | 26,33 ms |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 0,6 GB (140,6M parametros x 4 bytes); en FP16 ONNX, unos 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU sin GPU.
- GPU recomendadas para alto throughput: A100, H100, L4 o T4 si se procesan lotes grandes; en la practica el cuello de botella es la CPU porque el modelo es pequeno.
- Latencia medida en CPU FP32: 26,33 ms por 64 tokens; el coste escala de forma aproximadamente lineal con la longitud hasta 2.048 tokens.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU/edge), `transformers.js` (WASM en navegador), `protectai/llm-guard` como escaner, y servidores compatibles con `text-embeddings-inference`/endpoints.
- Nota de compatibilidad: con PyTorch 2.4.x + CUDA y lotes con padding de mas de 512 tokens, pasar `attn_implementation="eager"`; requiere `transformers>=4.48,<5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | OOD-3 Mean AUC | Code/JSON FPR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-small | 140,6M (42,3M cuerpo) | 2.048 (8.192 RoPE) | 15+ | 0,898 | 0,0% | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | no disponible en la informacion | no disponible | principalmente ingles | 0,850 | 72,0% | no disponible | Hugging Face, integrado en llm-guard |
| wajidlinux99/gibberish-text-detector | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Tamarillo/gibberish-noise-guard-small-en | 68,4M (42,6M cuerpo) | 2.048 | ingles + codigo | 0,881 | 0,0% | Apache-2.0 | Hugging Face, ONNX |

El modelo de referencia `madhurjindal` tiene un ROC-AUC ligeramente inferior y, sobre todo, un FPR inaceptable en codigo y texto multilingue, lo que obliga a umbrales de 0,97 que degradan el recall. La variante `small-en` de la misma familia es mas ligera y rapida pero no cubre idiomas distintos del ingles.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no responde preguntas ni ejecuta tareas; solo emite una etiqueta y una probabilidad.
- El umbral recomendado es 0,50, no el 0,97 heredado de `llm-guard`; usar 0,97 reduce el recall sobre gibberish leve y sufijos GCG.
- La deteccion de gibberish leve (NLie2) tiene AUC 0,750 y TPR@5%FPR 0,397: el rendimiento en casos sutiles es moderado y puede requerir calibracion por dominio.
- Riesgo de falsos negativos en idiomas no cubiertos por los 15 soportados o en jerga muy especializada.
- Riesgo de falsos positivos en texto creativo, poesia, transliteraciones o dialectos que el modelo no ha visto.
- Los benchmarks son los publicados por el autor en su model card; no hay evaluacion independiente disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `jhu-clsp/mmBERT-small` antes de desplegar.
- Requiere `transformers>=4.48,<5`; entornos con versiones antiguas de `optimum` pueden no cargar los grafos ONNX de ModernBERT y necesitar modo PyTorch (`use_onnx=False`).
- El modelo tiene solo 56 descargas y 0 likes en el momento de la ficha: es reciente y con poca validacion comunitaria.
- No se han publicado resultados de benchmarks independientes fuera de los del autor; los numeros de la tabla deben tratarse como declaraciones del desarrollador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Detector de referencia sustituido: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
- Detector alternativo mencionado: https://huggingface.co/wajidlinux99/gibberish-text-detector
- Repositorio llm-guard: https://github.com/protectai/llm-guard
- Demo WASM en Hugging Face Space: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Dataset GCG: https://huggingface.co/datasets/MatanBT/gcg-evaluated-data
- Dataset de preferencia humana: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset Competition Math: https://huggingface.co/datasets/qwedsacf/competition_math
- Dataset Billsum: https://huggingface.co/datasets/FiscalNote/billsum
