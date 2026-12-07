# nokkela-ai/clef

## Resumen

Clef es un modelo multimodal de 27 000 millones de parámetros desarrollado por Cloudflare y redistribuido aquí como fork independiente por Nokkela.AI. A diferencia de los modelos generativos convencionales, Clef no produce texto libre: recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, una distribución de probabilidad sobre las opciones permitidas de cada pregunta. El objetivo es convertir la inferencia en un problema de decisión estructurada y auditable, eliminando el parseo de salidas y reduciendo la variabilidad típica de los LLM generativos.

El modelo parte de Qwen/Qwen3.8-27B, conservando su codificador visual, y añade una cabeza de esquema conjunta (joint schema head) que enruta la evidencia del estado hacia cada pregunta y puntúa simultáneamente todas las opciones de todas las preguntas. La API resultante es compatible con Jev y SystemOne, lo que facilita su integración en pipelines de clasificación, enrutamiento y evaluación de riesgo.

Su relevancia actual radica en que ofrece una alternativa determinista y probabilística a los flujos de "LLM + parser", con licencia Apache-2.0, pesos en safetensors estándar y soporte de despliegue vía SGLang. Está pensado para equipos que necesitan decisiones reproducibles con confianza calibrada, no generación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.8-27B con vision encoder) + joint schema head |
| Parametros totales | 27 356 728 560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; SGLang documenta variante bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sharded) + joint_head.safetensors |

## Arquitectura y entrenamiento

Clef reutiliza el backbone Qwen/Qwen3.8-27B, incluyendo su codificador de visión, almacenado como safetensors fragmentados estándar. Sobre las representaciones ocultas finales del backbone se sitúa una cabeza de esquema conjunta: un pequeño transformer que enruta la evidencia desde el estado hacia cada pregunta del esquema y puntúa de forma conjunta todas las opciones de todas las preguntas. La salida es un logit por opción permitida; aplicando softmax por pregunta se obtienen probabilidades. No hay generación de texto libre ni necesidad de parsear la salida.

El modelo se ha post-entrenado a partir de Qwen3.8-27B, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el paradigma de "decision model": el esquema de preguntas (tipos `choice`, `score` y `noul`) se codifica junto al estado, y el modelo produce una distribución conjunta sobre las opciones, lo que permite confianza calibrada por pregunta y elimina la ambigüedad del parseo. Existe una variante menor, Clef-Flash, para escenarios de menor latencia.

## Capacidades

- Decisión estructurada sobre esquemas tipados: preguntas de tipo `choice` (opciones discretas con criterios), `score` (escala ordinal con leyenda) y `noul` (probabilidad de verdadero/falso).
- Entrada multimodal: acepta estado en texto plano, JSON, imágenes (PIL) y vídeo (arrays de frames) a través del processor.
- Salida probabilística por pregunta: logits por opción, softmax por pregunta y confianza asociada.
- Compatibilidad con la API Jev/SystemOne (`POST /v1/systemone`), incluyendo respuestas con `answers`, `confidence`, `probabilities`, `legend` y `usage`.
- Enrutamiento de evidencia: la joint schema head dirige la información relevante del estado a cada pregunta del esquema.
- Procesamiento en un único forward pass para todas las preguntas del esquema, sin generación autoregresiva.
- Soporte de instrucciones opcionales por pregunta (`instructions`) y criterios por opción.
- Despliegue mediante SGLang con endpoint `/v1/systemone` y soporte de peticiones con `images` y `videos`.
- No dispone de tool calling, razonamiento multi-paso ni modo thinking: su diseño excluye la generación libre.

## Casos de uso

- Clasificación de tickets de soporte: dado un mensaje de usuario como estado, un esquema con preguntas `choice` (departamento: billing/técnico) y `noul` (¿hay una caída de servicio?) devuelve probabilidades por opción, lo que permite enrutar automáticamente con umbrales de confianza auditables.
- Evaluación de urgencia en atención al cliente: con una pregunta `score` de escala ordinal ("puede esperar", "esta semana", "hoy"), el modelo asigna una puntuación esperada y una distribución, útil para priorizar colas sin parseo de texto.
- Moderación y triaje de contenido: el esquema tipado permite definir criterios explícitos por opción y obtener probabilidades calibradas, facilitando la revisión humana de casos limítrofes.
- Procesamiento de facturas y documentos: usando el estado JSON (por ejemplo, campos de una factura) más la imagen escaneada, el modelo responde a preguntas como el estado del pago o si el importe supera un umbral, con evidencia visual y textual combinada.
- Análisis de vídeo para decisiones operativas: con frames como entrada, se pueden plantear preguntas `noul` o `choice` sobre presencia de eventos, condiciones de seguridad o estado de equipos, sin necesidad de un pipeline generativo aparte.
- Automatización de decisiones en backoffice financiero: clasificación de transacciones o reclamaciones con salida probabilística por pregunta, integrable en sistemas de reglas que consumen `confidence` y `probabilities`.
- Control de calidad en pipelines de datos: evaluación estructurada de registros (por ejemplo, si un campo cumple criterios) con confianza por pregunta, permitiendo derivar a revisión manual los casos de baja certeza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "Decision Index leaderboard" en clef-evals.workers-ai-mle.workers.dev, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27 356 728 560 parámetros en bf16, se requieren aproximadamente 55 GB solo para los pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 80 GB de VRAM para inferencia cómoda.
- GPU recomendadas: H200 (probada oficialmente con torch 2.11 y transformers 5.10.2 en una sola H200), B200 y B300 según el cookbook de SGLang.
- GPU de consumo: no cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, RTX 5090 con 32 GB) en bf16; no se documentan cuantizaciones alternativas en la información disponible.
- Opciones de despliegue: transformers con `load_release_model` y `joint_schema_model.py`; SGLang mediante la imagen `lmsysorg/sglang:dev-clef` con endpoint `/v1/systemone`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseño de un único forward pass para todas las preguntas sugiere menor latencia que pipelines generativos equivalentes, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef (Cloudflare / fork Nokkela.AI) | 27,36 B | no disponible | Probabilidades por opción (esquema tipado) | Apache-2.0 | Hugging Face, SGLang |
| Qwen/Qwen3.8-27B (base) | 27 B (aprox.) | no disponible | Texto libre generativo | no disponible en la información | Hugging Face |
| Clef-Flash | no disponible (variante menor) | no disponible | Probabilidades por opción | no disponible en la información | Hugging Face |

La comparación con modelos generativos de tamaño similar no es directa: Clef no compite en generación de texto, sino en decisiones estructuradas con confianza calibrada. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No genera texto libre: no es adecuado para tareas de redacción, resumen o conversación abierta; su salida está restringida al esquema de preguntas proporcionado.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Idiomas soportados no especificados; el comportamiento multilingüe no está garantizado ni documentado.
- Longitud de contexto no disponible, lo que impide planificar estados de gran tamaño con precisión.
- Riesgo de alucinación estructural: aunque la salida es probabilística, el modelo puede asignar alta confianza a opciones incorrectas si el esquema o los criterios están mal definidos.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3.8-27B, puede heredar sesgos del backbone y de sus datos de post-entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el fork es una copia independiente de Cloudflare/clef; conviene verificar la procedencia y las actualizaciones del modelo original.
- Requisitos de hardware elevados: ~55 GB de pesos en bf16 y necesidad de GPU de datacenter (H200, B200, B300); no hay cuantizaciones publicadas para hardware de consumo.
- Dependencia de código personalizado (`joint_schema_model.py`) y de versiones concretas de torch y transformers, lo que añade fricción de integración y riesgo de incompatibilidades.
- El fork tiene un volumen de descargas muy bajo (58) y ningún "like", lo que reduce la validación comunitaria disponible.

## Enlaces

- Modelo en Hugging Face (fork): https://huggingface.co/nokkela-ai/clef
- Modelo original: https://huggingface.co/Cloudflare/clef
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante menor: https://huggingface.co/Cloudflare/clef-flash
- Anuncio en el blog de Cloudflare: https://blog.cloudflare.com/clef-decision-models
- Leaderboard Decision Index: https://clef-evals.workers-ai-mle.workers.dev
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Cloudflare/clef#hw=h200&variant=clef&quant=bf16&strategy=balanced&nodes=single
