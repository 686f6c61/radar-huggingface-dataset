# ray0rf1re/hyperNix.4.0.1-nano-hf

## Resumen

hyperNix.4.0.1-nano-hf es un modelo de lenguaje conversacional de muy pequeno tamano (3,48 millones de parametros) desarrollado por el usuario ray0rf1re y publicado en Hugging Face. Se trata de un ajuste fino (chat-tuned) del modelo base ray0rf1re/hyperNix.4.0.1-nano-core, entrenado desde cero con la libreria propia hypernix y la arquitectura propietaria HyperNix0xV3. Su proposito es servir como experimento de investigacion abierto sobre modelos de lenguaje de escala minima entrenados desde cero, no como un asistente de proposito general.

El modelo se encuadra en la categoria de "small language models" de investigacion: 3,48 M de parametros, contexto de 1664 tokens y un unico idioma soportado (ingles). Resulta relevante ahora no por su rendimiento —que es bajo incluso para su escala— sino por su transparencia metodologica: el autor publica curvas de perdida, registros de TensorBoard, detalles completos de entrenamiento (GPU, hiperparametros, presupuesto de tokens) y ejemplos sin editar de las salidas, lo que permite evaluar de forma realista los limites de los modelos de esta magnitud.

La ficha se centra en el checkpoint en formato Transformers (hyperNix.4.0.1-nano-hf), que requiere `trust_remote_code=True` y la libreria HyperNix para su carga. El modelo se distribuye bajo la licencia MITNC-1.0, una licencia source-available con clausulas de exclusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer propio, implementado en libreria `hypernix`; detalles internos no disponibles) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1664 tokens (tokens por paso de entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | MITNC-1.0 (`LicenseRef-MITNC-1.0`, source-available, no OSI) |
| Formato de pesos | safetensors (checkpoint Transformers con `custom_code`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia HyperNix0xV3, una arquitectura transformadora propia desarrollada por el autor dentro de la libreria `hypernix` (version 0.73.3). No se publican en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, tipo de posicional encoding ni innovaciones tecnicas concretas. Se sabe que el modelo padre fue entrenado desde cero sobre fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1, y que este checkpoint es un ajuste fino conversacional continuado a partir de hyperNix.4.0.1-nano-core.

La etapa de ajuste fino de este checkpoint consumio 385.089.536 tokens (383.668.480 de smoltalk2 y 1.421.056 de anime-waifu-personality-chat), con un presupuesto objetivo de 365,75 M y 19,25 M respectivamente. El entrenamiento duro 16,2 horas en una NVIDIA GeForce GTX 1080 de 8 GB, con 1.808 pasos, ventana de 1664 tokens por paso (212.992 tokens por paso), optimizador PressureCookerV7 balanced con momento fp32 y LR pico de 0.0004, todo en fp32. La perdida held-out paso de 4,556 a 4,306. Los datos se transmitieron en streaming y el calculo de perdida se aplico unicamente a los tokens del asistente (assistant tokens only). No se indica que se haya aplicado RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional basica con formato de chat (`<|im_start|>` / `<|im_end|>`) en ingles.
- Razonamiento elemental y aritmetica de un solo paso (los ejemplos del autor muestran errores graves en sumas como 12 + 30).
- Generacion de codigo: no demostrada y probablemente deficiente segun la propia advertencia del autor ("broken code").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales (modo thinking con etiquetas think, vision, audio): no disponibles.

## Casos de uso

- Investigacion academica sobre modelos de lenguaje de escala minima: sirve para estudiar el comportamiento de modelos de ~3 M de parametros entrenados desde cero con datos conversacionales, comparar curvas de perdida y evaluar tecnicas como el enmascarado de perdida por rol.
- Benchmarking de infraestructura y frameworks: por su tamano extremo, puede usarse como caso de prueba para validar pipelines de carga con `trust_remote_code`, integracion con la libreria `hypernix` y scripts de evaluacion en `lm-evaluation-harness`.
- Analisis de riesgos y alucinacion en modelos pequenos: los ejemplos sin editar publicados (respuestas incoherentes a preguntas simples) lo convierten en un caso de estudio util para documentar modos de fallo y disenar metricas que detecten alucinacion temprana.
- Prototipado de formatos de chat: el modelo permite validar rapidamente tokenizacion, plantillas `<|im_start|>`/`<|im_end|>` y flujos de tokenizacion/decodificacion en entornos de desarrollo antes de invertir en modelos mayores.
- Educacion y divulgacion: como ejemplo didactico de como se publica un modelo desde cero con datos, logs y resultados de evaluacion completos.
- Experimentos de destilacion o continua pretraining: puede actuar como punto de partida para probar tecnicas de ajuste con un coste computacional minimo (una GTX 1080 de 8 GB basta para el entrenamiento completo).

## Benchmarks y rendimiento

Resultados en zero-shot, fp32, `lm-evaluation-harness` (acc_norm) y scripts ArithMark de AxiomicLabs, ejecutados localmente mediante `hypernix.wrap`:

| Modelo | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-4 | AM-3 | AM-2 |
|---|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano-core | n/a | 26.83 | 31.36 | 21.42 | 53.70 | n/a | 27.80 | n/a |
| hyperNix.4.0.1-nano | n/a | 26.99 | 33.46 | 22.10 | 53.70 | n/a | 28.70 | n/a |
| hyperNix.4-nano-core | n/a | 26.75 | 32.49 | 20.73 | 55.66 | n/a | 28.40 | n/a |
| hyperNix.4-nano | n/a | 26.41 | 31.99 | 22.10 | 55.06 | n/a | 29.20 | n/a |

Los valores de Int Index, ArithMark-4 y AM-2 se marcan como "n/a" en la model card, por lo que no hay resultado disponible. HellaSwag ~27 y ARC-E ~33 son cercanos al azar para un modelo de este tamano, lo que confirma que el modelo no tiene capacidad de razonamiento general util.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint tiene 3,48 M de parametros; en fp32 ocupa aproximadamente 14 MB de pesos, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: entrenado en una NVIDIA GeForce GTX 1080 (8 GB); para inferencia basta cualquier GPU de 2 GB o superior, o incluso CPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer (incluso integradas modernas) y en CPU.
- Opciones de despliegue: libreria `hypernix` (con `hypernix.wrap` y `from_pretrained`), `transformers` con `trust_remote_code=True` (segun la model card, el checkpoint `-hf` es una copia en formato Transformers). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se publican mediciones).
- Hardware de entrenamiento documentado: CPU Intel Core i7-7700 @ 3.60 GHz, 32 GB de RAM, Linux 7.3.8, PyTorch 2.14.1+cu126, CUDA 12.6, HyperNix 0.73.3, precision fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Peso en HA | Rendimiento conocido |
|---|---|---|---|---|---|
| hyperNix.4.0.1-nano | 3,48 M | 1664 tokens | MITNC-1.0 (source-available) | Si (checkpoint `-hf`) | HellaSwag 26,99; ARC-E 33,46; AM-3 28,70 |
| hyperNix.4.0.1-nano-core (base) | 3,48 M | 1664 tokens | MITNC-1.0 | Si | HellaSwag 26,83; ARC-E 31,36; AM-3 27,80 |
| hyperNix.4-nano | no disponible | no disponible | MITNC-1.0 | no disponible | HellaSwag 26,41; ARC-E 31,99; AM-3 29,20 |
| hyperNix.4-nano-core | no disponible | no disponible | MITNC-1.0 | no disponible | HellaSwag 26,75; ARC-E 32,49; AM-3 28,40 |

No se dispone de modelos comparables externos en la informacion proporcionada; la unica familia comparable documentada es la propia serie hyperNix del mismo autor.

## Limitaciones y advertencias

- Modelo de investigacion de escala minima: el propio autor advierte de hechos erroneos, codigo roto y aritmetica deficiente.
- Sin ajuste de seguridad: no hay safety tuning, por lo que puede generar contenido inapropiado o peligroso sin filtros.
- Riesgo elevado de alucinacion: los ejemplos sin editar de la model card muestran respuestas incoherentes a preguntas como identidad del asistente o "12 + 30 = ?" (el modelo responde "6 + 30?").
- Limitacion de contexto: 1664 tokens, insuficiente para conversaciones multi-turno largas y para la mayoria de tareas de codigo o documentos.
- Solo ingles: no ofrece capacidades multilingues.
- Licencia MITNC-1.0: es source-available y no aprobada por la OSI; concede permisos tipo MIT salvo a las "Excluded Parties", que incluyen Anthropic PBC y sus afiliados, representantes y sistemas, y reserva derechos de text-and-data-mining frente a esas partes. Revisar el archivo LICENSE antes de cualquier uso comercial o de reentrenamiento.
- Los datasets de origen (smoltalk2, anime-waifu-personality-chat, fineweb-edu, AO3-2020, Stack v3, Nemotron-Pretraining-SFT-v1) mantienen sus propias condiciones; la licencia del modelo no los relicencia.
- Requiere `trust_remote_code=True` y la libreria `hypernix`, lo que implica ejecutar codigo personalizado del autor y revisar su contenido antes de desplegarlo en produccion.
- No apto para produccion: los propios resultados (HellaSwag ~27, ARC-E ~33) estan cerca del nivel de azar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-hf
- Modelo base (core): https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core
- Modelo core de version anterior: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset anime-waifu-personality-chat: https://huggingface.co/datasets/scryptiam/anime-waifu-personality-chat
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
