# olaverse/PurpleMIST-Flash-1.0

## Resumen

PurpleMIST-Flash-1.0 es un modelo de decisión ("System One") desarrollado por olaverse, construido sobre el backbone de texto de Qwen/Qwen3.5-9B-Base. No genera texto: recibe un estado no estructurado (un mensaje, ticket, registro o transcripción) junto con una o varias preguntas tipadas y devuelve, en un único forward pass, una distribución de probabilidad calibrada para cada respuesta. Está diseñado específicamente para inglés y ocho lenguas africanas (yoruba, hausa, igbo, nigeriano pidgin, suajili, amárico, somalí y zulú).

El modelo parte de los 7.936.684.544 parámetros del backbone de Qwen3.5-9B-Base, al que se le eliminan la torre de visión y la cabeza de modelado de lenguaje, sustituyéndola por una cabeza pointer de 8,4 millones de parámetros. El ajuste se realizó con LoRA de rango 32 sobre todas las capas lineales, fusionado posteriormente en los pesos. Soporta tres tipos de pregunta: elección entre opciones nombradas (`choice`), afirmación sí/no (`noul`) y escala ordinal (`score`).

Su relevancia radica en que ofrece precisión comparable a modelos mucho mayores (0,668 de accuracy frente a 0,669 de DeepSeek-V4-Pro, ~200 veces más grande) en el benchmark African Typed Decisions, con distribuciones de probabilidad mucho mejor calibradas (KL 0,214 frente a 1,125; Brier 0,115 frente a 0,199). Todo ello con pesos bf16 de 15,9 GB que caben en una GPU de 24 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (24 capas Gated DeltaNet de atención lineal + 8 capas de atención completa), 32 capas, hidden size 4096, con cabeza pointer |
| Parametros totales | 7.936.684.544 (~7,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens por pasada; 2.048 por defecto en `Decider` |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | en, yo, ha, ig, pcm, sw, am, so, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), 15,9 GB; adaptador LoRA sin fusionar en `adapter/` |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de texto de Qwen3.5-9B-Base con 32 capas, de las cuales 24 son Gated DeltaNet (atención lineal) y 8 son de atención completa, con un tamaño oculto de 4096. Se eliminan la torre de visión y la cabeza de generación de lenguaje. En su lugar se añade una cabeza pointer de 8,4 millones de parámetros: el logit de cada opción se calcula como un producto escalar escalado entre proyecciones (4096 → 1024) de la posición de respuesta y de la línea de texto de la propia opción. Esto permite puntuar cualquier número de opciones sin fijarlas de antemano y compartir una sola secuencia para todas las preguntas sobre un mismo estado.

El ajuste fino se realizó con LoRA de rango 32 sobre todas las capas lineales, posteriormente fusionado en los pesos finales (el adaptador sin fusionar se distribuye aparte). Los datos de entrenamiento provienen de los conjuntos `olaverse/african-typed-decisions` y `LocalLLaMA/typed-decisions`. La calibración se consigue asignando a cada tipo de pregunta su propia temperatura, ajustada sobre estados de validación de todas las fuentes de entrenamiento, lo que produce un ECE de 0,049 en lenguas africanas y 0,056 en inglés. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificación probabilística tipada: devuelve distribuciones calibradas para preguntas `choice`, `noul` y `score`.
- Puntuación de opciones dinámicas: cualquier número de opciones, sin necesidad de fijarlas de antemano, cada una puntuada desde su propio texto.
- Una sola pasada por estado: todas las preguntas sobre un mismo estado comparten secuencia.
- Capacidad multilingüe en inglés y ocho lenguas africanas (yoruba, hausa, igbo, pidgin nigeriano, suajili, amárico, somalí, zulú).
- Robustez ante cambio de idioma: caída de accuracy de solo 0,053 del inglés original a las ocho lenguas africanas.
- Manejo de entradas largas: hasta 65.536 tokens por pasada, con división automática de preguntas en varias pasadas cuando no caben junto al estado.
- No genera texto; no es un modelo conversacional ni de razonamiento multi-paso.

## Casos de uso

- Enrutado de tickets de soporte: dado un mensaje de cliente, clasificar el equipo destinatario (`billing`, `delivery`, `technical`) y estimar urgencia en una sola pasada, con probabilidades calibradas para priorizar la cola.
- Detección de fraude y estafas: puntuar SMS bancarios falsos, estafas de M-Pesa o transferencias de dinero móvil perdidas en suajili, hausa o yoruba, usando la pregunta `noul` para obtener la probabilidad de que sea fraudulento.
- Triaje de solicitudes de reembolso: combinar `noul` (¿pide dinero?) con `score` (urgencia) sobre transcripciones de atención al cliente, aprovechando la calibración para fijar umbrales de escalado.
- Moderación y clasificación de contenido en lenguas africanas: clasificar mensajes de mercado, avisos de impuestos o solicitudes de devolución en pidgin nigeriano y amárico, donde muchos modelos abiertos pierden precisión.
- Verificación de facturas y registros: comprobar si una factura coincide con el pedido mediante preguntas `noul` sobre el estado no estructurado, con probabilidad de acierto interpretable.
- Automatización de decisiones en juegos o agentes: el modelo puede actuar como motor de decisión de un solo paso (por ejemplo, elegir movimiento entre opciones nombradas) con 60 decisiones en vivo y 0 fallos según la model card.
- Procesamiento de documentos largos: con contexto de hasta 65.536 tokens, clasificar contratos, historiales o transcripciones extensas sin truncar, repartiendo preguntas en varias pasadas si es necesario.

## Benchmarks y rendimiento

| Benchmark | Métrica | PurpleMIST-Flash-1.0 | DeepSeek-V4-Pro (1,6T) | OpenDecider-small |
|---|---|---|---|---|
| African Typed Decisions (8 idiomas) | Accuracy | 0,668 | 0,669 | no disponible |
| African Typed Decisions | KL | 0,214 | 1,125 | no disponible |
| African Typed Decisions | Brier | 0,115 | 0,199 | no disponible |
| African Typed Decisions | Caída accuracy EN → 8 lenguas | 0,053 | no disponible | 0,171 |
| LocalLLaMA/typed-decisions (zero-shot, EN) | Accuracy | 0,720 | no disponible | no disponible |
| LocalLLaMA/typed-decisions | KL | 0,189 | no disponible | no disponible |
| LocalLLaMA/typed-decisions | Brier | 0,098 | no disponible | no disponible |
| Calibración (ECE) | ECE africano / inglés | 0,049 / 0,056 | no disponible | no disponible |

En LocalLLaMA/typed-decisions el modelo ocupa el 4.º puesto en accuracy y el 2.º en KL y Brier entre los modelos zero-shot listados en ese benchmark. En el Jev Decision Index respondió las 140.620 peticiones, incluidas las de más de 65.000 tokens, sin truncamiento.

## Requisitos de hardware

- VRAM estimada: ~16 GB en bf16 para los pesos; una GPU de 24 GB es suficiente según la model card.
- GPU recomendadas: A100, H100, L40S o RTX 4090 (24 GB). Para bf16 completo, GPU con al menos 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y modelos con 24 GB o más; no se documentan cuantizaciones oficiales para GPUs de 8-16 GB.
- Opciones de despliegue: `transformers>=5.19` con el módulo `purplemist.py` del repositorio; kernels opcionales `flash-linear-attention` y `causal-conv1d` para las capas de atención lineal. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño de una pasada por estado y contexto por defecto de 2.048 tokens busca mantener bajo el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (African Typed Decisions) | KL | Licencia |
|---|---|---|---|---|---|
| PurpleMIST-Flash-1.0 | ~7,9B | 65.536 | 0,668 | 0,214 | Apache 2.0 |
| DeepSeek-V4-Pro | ~1,6T | no disponible | 0,669 | 1,125 | no disponible |
| OpenDecider-small | no disponible | no disponible | no disponible (caída EN→AF 0,171) | no disponible | no disponible |
| PurpleMIST-Mini-1.0 | 1,9B | no disponible | no disponible (solo inglés) | no disponible | no disponible |

PurpleMIST-Flash-1.0 iguala en accuracy a un modelo ~200 veces mayor con distribuciones cinco veces más cercanas a la referencia, y mantiene mucha mejor estabilidad entre idiomas que OpenDecider-small. Su hermano Mini (1,9B) comparte interfaz pero está orientado solo a inglés.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo puntúa opciones y afirmaciones; no sirve para chat, resumen ni generación de código.
- Las opciones deben aportarse explícitamente; el modelo no las inventa ni las razona de forma multi-paso.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos africanos e ingleses, el rendimiento fuera de ese conjunto de idiomas no está garantizado.
- Riesgo de alucinación: al ser un clasificador calibrado, el riesgo se traduce en probabilidades mal asignadas en dominios alejados de los datos de entrenamiento; el ECE reportado (0,049-0,056) es una media y puede degradarse fuera de distribución.
- Límite de contexto: 65.536 tokens por pasada; entradas mayores requieren división automática en varias pasadas, lo que puede afectar a la coherencia entre preguntas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B-Base y de los datasets de entrenamiento.
- Para producción: requiere `transformers>=5.19` y, opcionalmente, kernels específicos; no hay soporte documentado en motores de inferencia habituales como vLLM u Ollama, lo que limita el despliegue escalado.
- El adaptador LoRA sin fusionar está en `adapter/`; usar los pesos fusionados para inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo hermano: https://huggingface.co/olaverse/PurpleMIST-Mini-1.0
- Dataset African Typed Decisions: https://huggingface.co/datasets/olaverse/african-typed-decisions
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
