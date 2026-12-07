# Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XXS

## Resumen

Inkling-2-Mini-LLVQ-Tetra-XXS es una cuantización de 2 bits del modelo Inkling-2-Mini de Thinking Machines, desarrollada por Pier-Jean mediante la técnica LLVQ (vector quantization sobre la retícula de Leech). El modelo base es un mixture of experts de 26.400 millones de parámetros con 3.072 expertos; esta versión comprime el modelo de texto a 7,14 GB (2,19 bits por parámetro) manteniendo los pesos codificados en la tarjeta gráfica sin descomprimirlos nunca a precisión completa.

La relevancia de esta ficha radica en que demuestra que es posible servir un MoE de 26B en hardware de gama media (una NVIDIA L4) con un consumo de VRAM de aproximadamente 7,8 GB tras la carga, decodificando a 36,2 tokens por segundo. El formato Tetra y su kernel CUDA fusionado permiten decodificar y multiplicar los pesos comprimidos en el propio kernel, lo que elimina la necesidad de materializar los pesos en memoria.

Se trata de una versión preview: es solo texto (la torre de visión no está incluida), no se ha entrenado nada (los códigos provienen de una búsqueda ponderada por Hessiano sobre texto de calibración) y no se ha evaluado a través del motor de inferencia. Existen tres tamaños (XXS, XS y S), siendo S el predeterminado y el único con métricas de velocidad y GSM8K publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) transformer, cuantizado con LLVQ sobre la retícula de Leech |
| Parametros totales | 26.400 millones (modelo de texto); 26.070 millones contabilizados para el cálculo de bits por parámetro |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han probado prompts de 8.791 tokens; el límite no se especifica) |
| Tipos de cuantizacion | 2,19 bits por parámetro (LLVQ_XXS); expertos en códigos de retícula de Leech a 48 bits por bloque de 24 pesos; matrices de atención en 4 bits y códigos de retícula; tablas de entrada y salida en 4 bits con grupos de 64 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0, sujeta además a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors (modelo de texto fuera de los expertos), archivos tar con códigos de retícula por capa, tablas en 4 bits; índice `llvq-files.json` con SHA-256 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un mixture of experts de 26.400 millones de parámetros con 3.072 expertos distribuidos en 24 capas (128 expertos por capa). Esta versión cuantizada no entrena ningún parámetro: los códigos de cuantización se obtienen mediante una búsqueda ponderada por Hessiano sobre texto de calibración, y los pesos permanecen comprimidos en la tarjeta gráfica. Un único kernel CUDA decodifica y multiplica los pesos codificados sin escribirlos nunca en precisión completa.

La innovación técnica principal es LLVQ (vector quantization sobre la retícula de Leech), descrita en el artículo arXiv:2603.11021, junto con el formato Tetra y su kernel fusionado, descrito en "Tetra: Serving Leech-Lattice Quantized LLMs at 2.7 Bits per Parameter" (arXiv:2609.35465). Los expertos se almacenan como códigos de retícula (48 bits por bloque de 24 pesos), mientras que las matrices de atención se codifican como registros: dos de ellas con códigos de retícula y cuatro con enteros de 4 bits. El motor de inferencia decodifica las matrices de atención codificadas una vez en la carga y las redondea a 16 bits. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés.
- Razonamiento multi-paso: la model card menciona que el modelo "razonó hasta la respuesta correcta" en una prueba con prompt largo, lo que indica capacidad de razonamiento encadenado.
- Tool calling / function calling: etiquetado explícitamente en los tags del repositorio y en la model card.
- Compatibilidad con API OpenAI y con Ollama (tags `openai-compatible` y `ollama-compatible`).
- Capacidad de seguir instrucciones en conversaciones multi-turno (se probó una pregunta de seguimiento tras un prompt de 8.791 tokens).
- No incluye torre de visión: esta versión es solo texto.
- No incluye la cabeza de predicción multi-token.
- No se ha probado en CPU.

## Casos de uso

- Asistente de código en estaciones de trabajo con GPU de consumo: con 7,14 GB de descarga y unos 7,8 GB de VRAM tras la carga en una L4, el modelo cabe en tarjetas RTX 40 de gama media-alta y puede usarse para autocompletado y generación de código con tool calling integrado en el editor.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (se probó con un prompt de 8.791 tokens) y soporta tool calling para consultar sistemas internos, lo que permite integrarlo en flujos de soporte con acceso a APIs.
- Agentes autónomos de razonamiento multi-paso: la capacidad de razonamiento encadenado y el soporte de function calling lo hacen adecuado para pipelines de agentes que necesitan planificar y ejecutar llamadas a herramientas, aunque con la advertencia de que en la prueba de 13 checks falló uno por agotar el límite de 256 tokens antes de escribir la respuesta.
- Despliegue en servidores con GPU de gama de entrada (NVIDIA L4): con 36,2 tokens por segundo tras un prompt corto y 11.338 MiB de VRAM tras procesar un prompt de 8.791 tokens, es viable para servicios de inferencia de baja concurrencia en infraestructura modesta.
- Prototipado e investigación sobre cuantización extrema: el repositorio sirve como referencia reproducible (índice con SHA-256, runtime de código abierto en Rust/CUDA) para estudiar el impacto de la cuantización a 2 bits en la calidad de un MoE de 26B.
- Evaluación de la degradación por cuantización: con una tasa de acuerdo top-1 del 86,93 % frente al modelo nativo, útil para estudiar cómo afecta la compresión a distintas tareas antes de decidir el tamaño (XXS, XS o S) para producción.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Acuerdo top-1 con el modelo nativo | 86,93 % | WikiText-2 test, 8 ventanas de 2.048 tokens, 16.376 posiciones, forward pass de referencia en float32, sin pasar por el motor |
| Checks superados | 12 de 13 | Runtime v0.1.5 en NVIDIA L4, una ejecución, 2026-12-06 |
| Lectura de prompt de 8.791 tokens | 80,2 s | NVIDIA L4, una ejecución |
| VRAM tras prompt largo | 11.338 MiB | NVIDIA L4, una ejecución |
| VRAM tras la carga | 7.756 MiB | NVIDIA L4, build de desarrollo, una ejecución |
| Velocidad de decodificación | 36,2 tok/s | NVIDIA L4, tras prompt corto, una ejecución |

No se han publicado resultados de GSM8K ni de perplejidad para este tamaño a través del motor de inferencia. La model card indica explícitamente que el modelo no fue puntuado a través del engine.

## Requisitos de hardware

- VRAM estimada: 7.756 MiB tras la carga y 11.338 MiB tras procesar un prompt de 8.791 tokens, medido en NVIDIA L4.
- GPU recomendadas: NVIDIA de generación RTX 40 o superior, con driver 550 o superior. Se ha validado en NVIDIA L4.
- Cabe en GPU de consumo: sí, en tarjetas RTX 40 con al menos 8 GB de VRAM para prompts cortos; para prompts largos se necesitan alrededor de 12 GB.
- Opciones de despliegue: runtime propio `llvq` (instalación mediante script desde GitHub, sin compilación ni CUDA toolkit), con compatibilidad declarada con API OpenAI y Ollama.
- Latencia y throughput: 36,2 tok/s de decodificación en L4 tras prompt corto; 80,2 s para leer un prompt de 8.791 tokens.
- No se ha probado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Bits por parametro | Tamano de descarga | Acuerdo top-1 | Licencia |
|---|---|---|---|---|---|
| LLVQ_XXS (este) | 26,4B (MoE) | 2,19 | 7,14 GB | 86,93 % | Apache 2.0 |
| LLVQ_XS | 26,4B (MoE) | 2,38 | 7,75 GB | 88,17 % | Apache 2.0 |
| LLVQ_S (predeterminado) | 26,4B (MoE) | 2,50 | 8,15 GB | 88,66 % | Apache 2.0 |
| Inkling-2-Mini nativo (solo texto) | 26,4B (MoE) | 5,80 | 18,89 GB | 100 % | Apache 2.0 |

No se dispone de información sobre otros modelos comparables de la misma categoría (cuantizaciones de 2 bits de MoE de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Es una versión preview: no se ha evaluado a través del motor de inferencia (sin GSM8K ni perplejidad).
- El acuerdo top-1 del 86,93 % se midió en un forward pass de referencia en float32, sin el paso de redondeo a 16 bits que aplica el motor en la carga.
- El fallo en uno de los 13 checks (agotar el límite de 256 tokens antes de escribir la respuesta correcta) se observó en una sola ejecución; se desconoce la frecuencia.
- No se ha probado en CPU.
- Consume la misma VRAM que LLVQ_S: solo la descarga es menor.
- No incluye torre de visión ni cabeza de predicción multi-token.
- Solo soporta inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado potencialmente por la cuantización agresiva a 2 bits.
- La licencia Apache 2.0 está sujeta además a la Model Acceptable Use Policy de Thinking Machines, que cubre cualquier versión modificada del modelo; debe leerse antes de usar o servir estos pesos.
- No se dispone de información sobre sesgos conocidos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XXS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante LLVQ_S (predeterminada, con métricas de velocidad y GSM8K): https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-S
- Variante LLVQ_XS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XS
- Repositorio del runtime y código: https://github.com/pjmalandrino/llvq-tetra
- Artículo LLVQ (vector quantization sobre la retícula de Leech): https://arxiv.org/abs/2603.11021
- Artículo Tetra: Serving Leech-Lattice Quantized LLMs at 2.7 Bits per Parameter: https://arxiv.org/abs/2609.35465
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
