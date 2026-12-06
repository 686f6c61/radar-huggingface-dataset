# Project-Ikusei/Naegi-Playwright-Gemma-4-21B-A6B-PLE-QAT

## Resumen

Naegi-Playwright-Gemma-4-21B-A6B-PLE-QAT es un modelo de lenguaje multimodal (texto, imagen y audio) desarrollado por Project-Ikusei, un proyecto independiente que cultiva variantes de la familia Gemma 4 de Google mediante técnicas de upcycling disperso. El modelo parte de google/gemma-4-E4B-it, lo transforma en una arquitectura de mezcla de expertos (MoE) de grano fino con 21,22 mil millones de parámetros totales y 5,74 mil millones activos, y lo especializa en escritura creativa, roleplay e ficción interactiva sin restricciones de rechazo.

La relevancia del modelo está en su pipeline de construcción: ablación ortogonalizada de la dirección de rechazo (denominada Heretic), upcycling disperso a MoE con 32 expertos enrutados más un experto compartido de ancho completo, cabezas de predicción multi-token (MTP) y entrenamiento con cuantización consciente (QAT) en 4 bits. Todo ello se entrena sobre el dataset propio Project-Ikusei-Playwright-Mix, con 60 millones de tokens para dominio y router, más 15 millones para QAT y una pasada de verificación de 10 millones.

Es un modelo de nicho: no busca competir en benchmarks generalistas de razonamiento o código, sino ofrecer una alternativa sin censura y con coherencia de personajes para narrativa larga. Su licencia Apache 2.0 y su compatibilidad con endpoints lo hacen desplegable en infraestructura propia, aunque su tamaño activo y su naturaleza MoE condicionan los requisitos de hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino con upcycling disperso, experto compartido full-width y cabezas MTP |
| Parámetros totales | 21,22 mil millones |
| Parámetros activos | 5,74 mil millones |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, AWQ, EXL2 (entrenado con QAT a 4 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); cuantizaciones GGUF/AWQ/EXL2 derivadas de QAT |
| Pipeline | image-text-to-text |
| Modalidades | Texto, imagen, audio |
| Modelo base | google/gemma-4-E4B-it; Project-Ikusei/Naegi-Heretic-Gemma-4-E4B |
| Dataset de entrenamiento | Project-Ikusei/Project-Ikusei-Playwright-Mix v1.0 |
| Tokens de entrenamiento | 60 M (dominio/router) + 15 M (QAT) + 10 M (verificación) |

## Arquitectura y entrenamiento

El modelo se construye en cuatro fases documentadas por el autor. Primero, se aplica una ablación ortogonalizada de la dirección de rechazo sobre google/gemma-4-E4B-it para obtener el rootstock Naegi-Heretic-Gemma-4-E4B, eliminando respuestas de rechazo sin degradar la inteligencia base según el autor. Segundo, se realiza un upcycling disperso: el backbone denso intacto se conserva como un único experto compartido de ancho completo, se añaden 32 expertos enrutados de grano fino con 1/8 del ancho de la FFN y se incorporan cabezas de predicción multi-token (MTP).

Tercero, se entrenan el router, los expertos y las cabezas MTP sobre 60 millones de tokens de datos intercalados de múltiples fuentes del dataset Playwright-Mix v1.0. Cuarto, se aplica QAT de 4 bits con 15 millones de tokens para formatos Q4_K_M, AWQ y EXL2, seguido de una pasada de verificación de 10 millones de tokens. No se especifica en la información disponible el número total de tokens de preentrenamiento del modelo base, la composición exacta del dataset ni si hubo RLHF o DPO en la fase de alineamiento.

## Capacidades

- Generación de texto narrativo largo, con énfasis en ficción, diálogo y descripción de escenarios.
- Roleplay con consistencia de personajes, lorebooks y estado de persona a lo largo de contextos extensos.
- Escritura creativa y coautoría: borradores de narrativa, guiones y diálogos.
- Ficción interactiva sin rechazos moralizantes ni clichés repetitivos (modelo abliterated).
- Procesamiento de imagen y audio como entradas multimodales (pipeline image-text-to-text).
- Predicción multi-token (MTP) para decodificación especulativa interna y mayor throughput.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Roleplay de personajes en producción: el modelo mantiene voces distintas y estado de persona gracias a su especialización en coherencia de personajes y lorebooks, adecuado para plataformas de chat con personajes persistentes.
- Coautoría de novelas y relatos largos: permite generar capítulos completos con continuidad narrativa y estilo consistente, apoyándose en las cabezas MTP para acelerar la generación de texto extenso.
- Ficción interactiva tipo libro-juego: gestiona ramificaciones narrativas y decisiones del usuario sin introducir rechazos ni moralejas no solicitadas.
- Generación de guiones y diálogos para audiovisual: produce diálogo dramático y descripciones de escena con riqueza de detalle, útil en preproducción y prototipado de guiones.
- Worldbuilding y documentación de universos ficticios: crea y mantiene fichas de ambientación, cronologías y reglas internas de un mundo, reutilizables en contextos largos.
- Asistente de escritura sin censura para investigación creativa: exploración de temas sensibles en narrativa adulta o experimental, donde otros modelos rechazan la petición.
- Prototipado multimodal: al aceptar imagen y audio, puede usarse para generar descripciones narrativas a partir de material visual o sonoro en flujos creativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 21,22 B parámetros totales y 5,74 B activos, en 4 bits (Q4_K_M/AWQ/EXL2) se estima un consumo de pesos en torno a 11-13 GB, más overhead de contexto y caché KV; en FP16 serían necesarios aproximadamente 42 GB solo para pesos.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 y contextos largos; RTX 4090 (24 GB) viable en cuantización 4 bits; RTX 3090 (24 GB) también viable en 4 bits con contexto moderado.
- Cabe en GPU de consumo: sí, en 4 bits cabe en RTX 4090, RTX 3090 y GPUs con 16-24 GB, aunque el contexto disponible se reduce.
- Opciones de despliegue: transformers, vLLM, llama.cpp (GGUF Q4_K_M), Ollama, TGI y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura MoE con 5,74 B activos y MTP sugiere un throughput superior al de un denso de 21 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Naegi-Playwright-Gemma-4-21B-A6B-PLE-QAT | 21,22 B | 5,74 B | No disponible | Apache 2.0 | Roleplay y ficción sin censura |
| google/gemma-4-E4B-it | No disponible | No disponible | No disponible | Gemma (uso condicionado) | Modelo base multimodal generalista |
| Project-Ikusei/Naegi-Heretic-Gemma-4-E4B | No disponible | No disponible | No disponible | Apache 2.0 | Rootstock abliterated denso |

No se dispone de datos de benchmarks ni de modelos directamente comparables de la misma categoría (MoE upcycled especializado en roleplay) en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la ablación de la dirección de rechazo elimina respuestas de seguridad, lo que puede producir contenido ofensivo, explícito o dañino sin filtro; no apto para aplicaciones de cara al público sin moderación externa.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4 y entrenarse con un dataset propio, hereda y puede amplificar sesgos del corpus.
- Riesgo de alucinación: no cuantificado; en ficción el riesgo es menor por diseño, pero en usos factuales es alto.
- Limitaciones de idioma: solo inglés según la model card; el soporte multilingüe no está garantizado.
- Longitud de contexto: no especificada; la coherencia en contextos largos es una promesa del autor, no un dato verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios términos que deben respetarse.
- Entrenamiento ligero: 60 M tokens de dominio y 15 M de QAT son volúmenes reducidos, por lo que la especialización puede ser superficial frente a fine-tunes con miles de millones de tokens.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Fecha de creación futura (2026-12-06): verificar la autenticidad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Ikusei/Naegi-Playwright-Gemma-4-21B-A6B-PLE-QAT
- Hub de Project Ikusei: https://huggingface.co/Project-Ikusei
- Dataset Playwright-Mix: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-Playwright-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Naegi-Heretic-Gemma-4-E4B
- Modelo base upstream: https://huggingface.co/google/gemma-4-E4B-it
