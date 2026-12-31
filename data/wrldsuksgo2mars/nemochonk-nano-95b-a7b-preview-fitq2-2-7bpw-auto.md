# wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-auto

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-auto es una cuantización en formato FITQ 2.0 de un objetivo medio de 2,70 bits por peso (bpw) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer MoE multimodal (image-text-to-text) propiedad de Mistral AI. La publica el usuario `wrldsuksgo2mars` como checkpoint derivado, no oficial, con 11 shards safetensors y un tamaño total de 35,887 GB (33,422 GiB).

La relevancia de esta versión radica en el ahorro de memoria: el tronco textual en GPU ocupa 30,998 GiB, frente a los ~190 GB que exigiría el modelo en BF16 si atendemos a los 9.848.808.637 parámetros del Hub (etiqueta nominal de 95B en el nombre, no verificable en la información disponible). Con 2,70 bpw el checkpoint cabe en configuraciones de dos GPU de 80 GB e incluso en una sola placa H100/H200 de 141 GB, manteniendo el pipeline multimodal completo (encoder de visión incluido, 1,200 GiB) y un drafter MTP para decodificación especulativa (1,214 GiB).

El paquete emplea asignación de anchura basada en información de Fisher estándar (`auto`), limpieza de neuronas muertas (`--clean-dead zero`) y activaciones dinámicas de bloque 128 a A8, con soporte de tensor parallelism TP=1 y TP=2. El autor publica además un hermano con asignación `-jac2` para comparación de sensibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención lineal y drafter MTP; 29 capas MoE en el tronco (28 x 512 expertos enrutados), según la model card |
| Parametros totales | 9.848.808.637 (metadatos Hub; la etiqueta nominal del nombre es 95B, no verificable en la información disponible) |
| Parametros activos | A7B según el nombre del modelo; cifra exacta no disponible |
| Longitud de contexto | No disponible (la evaluación emplea documentos de 4K y hasta 16K tokens) |
| Tipos de cuantizacion | FITQ 2.0 de extremo a extremo: fq1p5, fq1p75, fq2, fq2p5, fq3, fq3p5, fq4, fq4p5, fq5, fq5p5, fq6, plain8, int8row; media 2,70 bpw (2,60 bpw en expertos enrutados del tronco); activaciones dinámicas A8 de bloque 128 o evaluación exacta en BF16 (A16) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia upstream, no comercial o con condiciones; ver LICENSE.md del repo) |
| Formato de pesos | safetensors (11 shards, layout input_major, block-128 RHT), 35.887 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización posterior al entrenamiento (PTQ) del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` (commit `734979ee...`), no un modelo entrenado desde cero. El tronco es un transformer MoE con atención y atención lineal, un FFN y expertos compartidos en las proyecciones densas, más 28 capas MoE en el tronco con 512 expertos enrutados cada una (28.672 matrices). Los detalles de datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada: el autor solo documenta el proceso de cuantización, no el entrenamiento del modelo base.

La innovación técnica del paquete es el proceso FITQ 2.0 aplicado por el autor: asignación de bits mixtos guiada por un mapa de anchura basado en la información de Fisher (`--router-jacobian-r 0` en la variante `auto`), un `lm_head` en `fq4p5` de 454,0 MB, limpieza de neuronas muertas que elimina 1.273.614 de 60.817.408 neuronas `zero_down` (2,09 %) en las 29 capas MoE, y preservación exacta en BF16/FP32 de normas, routers, conv1d, residual gates y matrices críticas mediante `recon_guard`. Se incluyen un drafter MTP integrado (núcleo `fq6`, expertos enrutados `fq3`, `mtp_linear.weight` exacto en BF16) y el encoder de visión (`fq6` en 211 matrices y BF16 exacto en 65 tensores), más un adaptador visión-lenguaje. La calibración y la evaluación de sensibilidad usan dos datasets del propio autor: `agentic-quant-panel-fitq-v1` y `...-sensitivity-FITQ-2.0.3-agentic-v1`.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprensión conjunta de imagen y texto: el encoder de visión está empaquetado y cuantizado en `fq6`.
- Atención lineal y atención clásica conviviendo en el tronco, orientadas a contexto largo.
- Decodificación especulativa mediante drafter MTP integrado para reducir la latencia de generación.
- Procesamiento de contexto de hasta 16K tokens en la evaluación multidominio publicada (longitud máxima oficial no disponible).
- Capacidades de agente, código, STEM y multilingüismo evidenciadas por las categorías de la suite de evaluación (agentic, code, stem, multilingual, structured, chat, long_context, raw_anchor); no se documentan cotas exactas por capacidades.
- Soporte explícito de tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Despliegue de un MoE multimodal en dos GPU de 80 GB: el tronco textual ocupa 30,998 GiB, por lo que con TP=2 cabe en dos A100 80 GB o dos H100 80 GB con margen para KV cache y batch; es la configuración natural para servir chat con imagen en producción.
- Ejecución en una sola GPU de 141 GB (H100/H200) con TP=1 y los 3,614 GiB combinados de drafter MTP y encoder de visión; adecuado para prototipado y evaluación interna a bajo coste de memoria.
- Asistente conversacional multimodal en atención al cliente: la etiqueta `conversational` y el pipeline image-text-to-text permiten tramitar consultas con capturas o documentos escaneados; la latencia se reduce con el drafter MTP incluido.
- Procesamiento de documentos largos con imágenes asociadas (hasta 16K tokens, según la evaluación publicada): resumen y extracción sobre informes con tablas o figuras, usando las rutas de long_context del modelo.
- Evaluación de agentes y flujos de herramientas: la suite de calibración y evaluación del autor incluye paneles `agentic`, por lo que el checkpoint está orientado a tareas de agente multi-paso; la variante `auto` obtiene menor KL que `-jac2` en el dominio `agentic` (0,042495 frente a 0,044675).
- Generación y revisión de código asistida con contexto multimodal (diagramas, capturas de error): el dominio `code` está presente en la evaluación, aunque no se publican benchmarks estandarizados tipo HumanEval.
- Servido en pipeline de CI/CD de infraestructura propia con `fitq verify` como paso de verificación de integridad de pesos (SHA-256 de pesos y manifiesto documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica una evaluación de divergencia KL multidominio sobre 288 documentos (266 de 4K y 22 de 16K, 247.613 tokens puntuados, activaciones dinámicas A8 de bloque 128, profesor BF16):

| Metrica | Standard Auto 2,70 bpw (`fq4p5`) | Option 2a `-jac2` 2,70 bpw (`fq4p5`) |
|---|---:|---:|
| Pooled KL | 0,246509 | 0,235193 |
| Macro KL | 0,215693 | 0,207605 |
| Fidelidad `exp(-KL)` | 78,15 % | 79,04 % |
| Reverse KL | 0,252620 | 0,239497 |
| Top-1 / Top-5 Match | 86,79 % / 97,01 % | 86,55 % / 97,20 % |

Por dominio, la versión `auto` obtiene menor KL en `agentic` (0,042495 frente a 0,044675) y en `raw_anchor` (0,034524 frente a 0,046148), mientras que la variante `-jac2` obtiene menor KL en `multilingual`, `chat`, `structured`, `code`, `long_context` (16K) y `stem`. En la ablación de head-swap del `lm_head`, el `fq4p5` logra 0,246509 de KL agrupada frente a 0,246590 de FP8 E4M3 por fila. No hay comparación de calidad frente a otros checkpoints cuantizados de terceros.

## Requisitos de hardware

- VRAM estimada en GPU para el tronco textual: 30,998 GiB (31,009 GiB incluyendo cabeceras de shard) con activaciones A8; se añaden 1,214 GiB del drafter MTP y 1,200 GiB del encoder de visión si se usan.
- Repositorio completo en disco: 35,887 GB en safetensors (35,911 GB incluyendo manifiesto).
- GPUs recomendadas: H100 o H200 de 80/141 GB para TP=1; par de A100 80 GB o H100 80 GB para TP=2 (compatibilidad nativa documentada TP=1 y TP=2).
- GPU de consumo (RTX 4090 24 GB): no cabe en una sola unidad de 24 GB con esta cuantización de 2,70 bpw; requeriría descarga en host o partición adicional no documentada.
- Opciones de despliegue: el repositorio declara formato FITQ 2.0 con layout `input_major` y RHT de bloque 128; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI en la información disponible. La verificación se hace con la herramienta `fitq verify`.
- Latencia y throughput: no disponibles. Existe un drafter MTP integrado pensado para decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-auto (este) | 9.848.808.637 (etiqueta 95B-A7B) | No disponible (evaluado hasta 16K) | KL agrupada 0,246509; fidelidad 78,15 % | mistral-5-ecosystem-open-weight-license | Hugging Face, autor tercero |
| NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-jac2 | Mismo base, misma cuantización 2,70 bpw | No disponible | KL agrupada 0,235193; fidelidad 79,04 % | mistral-5-ecosystem-open-weight-license | Hugging Face, hermano del mismo autor |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | Nominal 95B-A7B | No disponible | Profesor BF16 de la evaluación KL | mistral-5-ecosystem-open-weight-license | Hugging Face, oficial de Mistral AI |
| Otros checkpoints cuantizados (GPTQ/AWQ/GGUF) | No disponible | No disponible | No disponible | Según autor | No disponible |

Los dos checkpoints FITQ 2.0 del mismo autor son directamente comparables: la variante `-jac2` gana en calidad global de KL (0,235193 frente a 0,246509) a cualquier coste de tamaño, ya que ambos declarados a 2,70 bpw; la `auto` gana en dominios de agente y anclaje. No hay datos de modelos cuantizados de terceros para comparar en la información disponible.

## Limitaciones y advertencias

- Es un modelo creado por un usuario no oficial (`wrldsuksgo2mars`) sobre un checkpoint de Mistral AI; no es un release oficial de Mistral y no se documentan garantías de calidad más allá de la evaluación KL del propio autor.
- Ausencia total de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.): la calidad se mide solo por divergencia KL frente al profesor, lo que no garantiza rendimiento en tareas concretas de producción.
- La cuantización extrema a 2,70 bpw tiene un impacto medible: fidelidad del 78,15 % en la variante `auto` y pérdida de acierto Top-1 del ~13 % frente al profesor BF16 (86,79 % de coincidencia Top-1).
- Riesgo de alucinación y sesgos: no se ha publicado ninguna evaluación al respecto; al ser un derivado cuantizado, los sesgos de la versión cuantizada no deben asumirse menores que los del modelo base.
- Licencia: `mistral-5-ecosystem-open-weight-license`. No es una licencia de código abierto estándar (no figura como Apache, MIT ni similar); hay que revisar LICENSE.md antes de cualquier uso comercial. La model card indica que se conserva sin cambios la licencia upstream.
- Longitud de contexto oficial no documentada: aunque la evaluación cubre documentos de 16K, no se puede confirmar el máximo nativo sin consultar el modelo base.
- Idiomas soportados no documentados; el dominio `multilingual` aparece en la evaluación pero sin detalle de qué lenguas cubre.
- La cuantización requiere herramientas específicas (`fitq`) para verificar y, presumiblemente, para ejecutar; no se documenta integración con vLLM, llama.cpp, Ollama u otros motores habituales, lo que complica el despliegue en infraestructura estándar.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: madurez comunitaria nula; el estado de estabilidad no está validado por terceros.
- El tamaño etiquetado en el nombre (95B-A7B) no coincide con los 9.848.808.637 parámetros declarados en metadatos del Hub; conviene verificar la arquitectura real antes de planificar hardware a partir del nombre.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-auto)
- [Modelo base oficial](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Checkpoint hermano -jac2](https://huggingface.co/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-jac2)
- [Dataset de calibración](https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-fitq-v1)
- [Dataset de sensibilidad y H_out](https://huggingface.co/datasets/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-sensitivity-FITQ-2.0.3-agentic-v1)
- [Repositorio FITQ](https://github.com/Morrowmake/fitq)
