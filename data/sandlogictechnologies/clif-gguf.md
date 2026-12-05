# SandLogicTechnologies/clif-GGUF

## Resumen

Clef es un modelo multimodal de decisión de 27.000 millones de parámetros desarrollado por Cloudflare, post-entrenado a partir de Qwen/Qwen3.8-27B. A diferencia de un modelo conversacional, Clef no genera texto libre: recibe un estado (texto, JSON, imagen o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, una probabilidad para cada opción permitida de cada pregunta. Esto elimina la necesidad de parsear la salida y hace que el resultado sea directamente consumible por flujos de negocio automatizados.

El modelo soporta tres tipos de pregunta: verdadero/falso, elección entre opciones nombradas y puntuación sobre opciones ordenadas. Su backbone es un transformer multimodal que incluye el codificador visual de Qwen3.8-27B, sobre el que se añade una cabeza de esquema conjunta que lee los estados ocultos finales y puntúa todas las opciones de todas las preguntas simultáneamente.

Este repositorio concreto, publicado por SandLogicTechnologies, ofrece versiones cuantizadas en GGUF construidas a partir de una conversión intermedia F16, pensadas para inferencia local con llama.cpp. La licencia es Apache 2.0 y el idioma principal es el inglés. Es relevante para equipos que necesitan clasificación, enrutado y triaje fiables con contexto largo y entradas multimodales, sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza de esquema conjunta (joint schema head) |
| Parámetros totales | 27.024.054.788 (27 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por registro codificado por defecto, ajustable |
| Tipos de cuantización | IQ3_M, IQ4_NL, IQ4_XS, Q6_K (GGUF); conversión intermedia F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Clef se construye sobre el backbone de Qwen/Qwen3.8-27B, incluyendo su codificador de visión, y se post-entrena específicamente para toma de decisiones tipadas en lugar de conversación general. La pieza diferenciadora es una cabeza de esquema conjunta que lee los estados ocultos finales del backbone y puntúa, en una sola pasada, todas las opciones de todas las preguntas del esquema. El modelo admite tres tipos de pregunta: `noul` (verdadero/falso), `choice` (elección entre opciones nombradas) y `score` (puntuación sobre opciones ordenadas).

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el diseño está orientado a decisiones sobre esquemas definidos y que puede procesar lotes mixtos con registros solo de texto y multimodales en la misma tanda. Las cuantizaciones GGUF de este repositorio se generaron desde una conversión F16 intermedia (50,35 GB) para reducir almacenamiento y memoria.

## Capacidades

- Decisiones tipadas: responde preguntas de verdadero/falso, elección y puntuación devolviendo probabilidades por opción, sin generación de texto libre ni parseo posterior.
- Comprensión de estado multimodal: acepta texto, JSON, imágenes y vídeo, de modo que un mismo esquema puede cubrir documentos, mensajes y evidencia visual.
- Salida estructurada nativa: devuelve logits por opción, lo que simplifica la integración en pipelines deterministas.
- Selección de herramientas y enrutado: elige la herramienta, equipo o categoría adecuada para una petición, con buenos resultados declarados en BFCL.
- Decisiones de flujo de negocio: acciones sobre facturas, gestión de atención al cliente y triaje de incidentes de seguridad.
- Procesamiento por lotes de entradas mixtas: registros solo de texto y multimodales en la misma tanda.
- Contexto largo: acepta estados extensos con un límite por defecto de 16.384 tokens por registro, ajustable.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Enrutado de tickets y mensajes: dado el texto de una incidencia de soporte, el modelo elige entre equipos o categorías predefinidas en una sola pasada, lo que permite clasificar grandes volúmenes con baja latencia y sin parseo de salida.
- Procesamiento de facturas y documentos: a partir de un registro estructurado (importe, proveedor, días de vencimiento), decide entre acciones como pagada, vencida o requiere revisión, integrándose en sistemas de cuentas a pagar.
- Triaje de incidentes de seguridad: clasifica incidentes a partir de logs e informes y decide la respuesta adecuada, aprovechando el contexto largo para incluir trazas extensas en el estado.
- Selección de herramientas en agentes: dentro de un flujo agéntico, el modelo escoge la función o herramienta correcta para una petición del usuario, con resultados declarados en BFCL.
- Revisión multimodal: responde preguntas de verdadero/falso o elección sobre imágenes o fotogramas de vídeo, por ejemplo si el total de un recibo es legible o si un documento presenta la firma requerida.
- Pipelines de clasificación y moderación: asigna etiquetas o puntuaciones a contenido cuando existe un conjunto fijo de opciones, sustituyendo a clasificadores dedicados con un único modelo multimodal.
- Puntuación ordenada de candidatos: usa el tipo `score` para ordenar opciones (por ejemplo, prioridad de una cola de trabajo) devolviendo una puntuación por cada una en el mismo forward pass.

## Benchmarks y rendimiento

La model card menciona "buenos resultados en BFCL" para selección de herramientas, pero no publica cifras concretas ni tablas comparativas. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ3_M ≈ 11,71 GB; IQ4_XS ≈ 14,14 GB; IQ4_NL ≈ 14,81 GB; Q6_K ≈ 20,66 GB. La conversión F16 de referencia ocupa 50,35 GB.
- GPU recomendadas: para Q6_K, GPU con 24 GB o más (RTX 3090, RTX 4090, A10G, L4 de 24 GB); para las variantes de 4 bits, GPU de 16-24 GB; para despliegues de mayor throughput, A100 o H100 con las variantes de mayor precisión.
- Cabe en GPU de consumo: sí, las variantes IQ3_M, IQ4_XS e IQ4_NL caben en tarjetas de 16 GB o más; Q6_K requiere 24 GB o más. Hay que sumar el espacio para el codificador visual y la caché de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es la vía indicada en la model card; también caben otros runners compatibles con GGUF. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef (este repo, GGUF) | 27 B | 16.384 tokens (ajustable) | Decisiones tipadas con probabilidades por opción | Apache 2.0 | Hugging Face (GGUF) |
| Cloudflare/clef (base) | 27 B | 16.384 tokens (ajustable) | Decisiones tipadas con probabilidades por opción | Apache 2.0 | Hugging Face (safetensors) |
| Qwen/Qwen3.8-27B (backbone) | 27 B | no disponible | Texto libre generativo | no disponible | Hugging Face |

La comparación con clasificadores dedicados o con modelos conversacionales de tamaño similar no está disponible con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto libre; su uso requiere definir un esquema de preguntas tipadas y consumir probabilidades por opción.
- Idioma: soporte limitado al inglés según la model card; el rendimiento en castellano no está documentado.
- Sesgos: no se detallan sesgos conocidos en la información disponible; al derivar de Qwen3.8-27B, puede heredar sesgos del backbone y de sus datos de entrenamiento.
- Alucinación: al emitir probabilidades sobre opciones fijas, el riesgo se traslada a decisiones erróneas con alta confianza; conviene calibrar umbrales por caso de uso.
- Cuantización: las variantes de 3 y 4 bits introducen mayor degradación en decisiones ajustadas y preguntas multicriterio; para casos límite se recomienda Q6_K o la conversión F16.
- Contexto: el límite por defecto es de 16.384 tokens por registro; estados más largos requieren ajuste y aumentan el consumo de memoria.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de los componentes heredados de Qwen3.8-27B.
- Producción: no hay datos publicados de latencia ni throughput, por lo que la planificación de capacidad debe hacerse con pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SandLogicTechnologies/clif-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef
- Backbone declarado: https://huggingface.co/Qwen/Qwen3.8-27B
