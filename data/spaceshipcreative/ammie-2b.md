# SpaceshipCreative/AMMiE-2B

## Resumen

AMMiE-2B (Agentic Memory Management & Inference Engine) es un modelo de decisión especializado de 1.881 millones de parámetros, desarrollado por SpaceshipCreative como un fine-tune de `fastino/GLiDE-2B`, cuyo backbone es un híbrido Qwen3.5-2B con Gated DeltaNet y atención bidireccional. No es un modelo generativo de propósito general: su función es puntuar opciones, emitir rankings, aplicar compuertas binarias de relevancia (`noul`) y escalas ordinales de suficiencia (`score`) en una única pasada forward con probabilidades calibradas, pensado para sistemas de memoria de agentes como Hindsight y Honcho.

El modelo resuelve un problema muy concreto: decidir qué información recordar, descartar o actualizar en memorias de agentes multi-turno y multi-par, sin recurrir a un LLM generativo grande. Se distribuye con un motor de inferencia propio (`FastGlide`) con kernels Triton y CUDA fusionados, ejecución varlen empaquetada, CUDA Graphs y epílogos de cuantización FP8/NVFP4, orientado a latencia ultrabaja (3,62 ms por decisión en FP8) y throughput alto (hasta 147,1K tok/s en batched sobre una sola GPU).

Su relevancia actual radica en que ofrece una alternativa local y autocontenida (cabe en una GPU de consumo) a los LLM comerciales usados como jueces de memoria en pipelines de agentes, con licencia Fastino Community y soporte para ocho idiomas. El autor declara resultados estado del arte en la clase 2B sobre tres suites específicas de memoria de agentes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-2B con Gated DeltaNet y atención bidireccional (backbone GLiDE) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia), FP8 W8A8, NVFP4-QAD (variantes publicadas) |
| Idiomas soportados | en, zh, es, fr, de, pt, ja, ko |
| Licencia | Fastino Community (license_name: fastino-community) |
| Formato de pesos | safetensors (`model-00001-of-00001.safetensors` + `readout.safetensors` congelado) |

## Arquitectura y entrenamiento

El modelo parte de `fastino/GLiDE-2B`, un backbone híbrido que combina capas Gated DeltaNet (atención lineal con estado recurrente) y atención bidireccional, lo que permite procesar pares de entrada (contexto de memoria y candidato) como una tarea de scoring en lugar de una generación autoregresiva. Sobre esa base, SpaceshipCreative aplica un fine-tune con LoRA (etiqueta `lora` en el repo) orientado a decisiones de memoria de agentes, y publica el checkpoint ya fusionado en BF16 junto con un `readout.safetensors` congelado y un `decision_config.json` que define las cabezas de salida (`noul` para compuertas binarias, `score` para escalas ordinales, ranking y elección).

El entrenamiento se centra en tres suites propietarias del autor (Hindsight, OOD 2WikiMultihopQA Page Refresh y Held-Out Multi-Peer Honcho), lo que sugiere un ajuste muy específico al dominio de gestión de memoria más que una mejora general. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. La innovación técnica destacable no está tanto en el entrenamiento como en el runtime: el motor `FastGlide` incluye kernels Triton/CUDA fusionados, ejecución packed varlen, CUDA Graphs y epílogos de cuantización FP8/NVFP4, con una variante FP8 declarada estadísticamente sin pérdida frente a BF16 (p=0,511).

## Capacidades

- Puntuación y ranking de candidatos de memoria en una sola pasada forward, con probabilidades calibradas.
- Compuertas binarias de relevancia (`noul`): decidir si un dato debe retenerse o descartarse.
- Escalas ordinales de suficiencia (`score`): evaluar si la memoria disponible basta para responder.
- Detección de cambios genuinos en el estado de un par (page refresh / actualización de página viva).
- Razonamiento de identidad y pertenencia: asignar hechos a peers o historias correctas en sistemas multi-peer.
- Clasificación conversacional y de decisión (tags `classification`, `decision-model`).
- Soporte multilingüe en ocho idiomas (en, zh, es, fr, de, pt, ja, ko).
- Integración como endpoint `/v1/systemone` con adaptador JSON estructurado y `reasoning.effort=none`.
- No es un modelo generativo de texto libre ni un chatbot: no se documenta tool calling, function calling ni agentes multi-step en sentido generativo.
- Capacidad de visión declarada por el pipeline `image-text-to-text`, aunque la model card no detalla tareas multimodales concretas.

## Casos de uso

- Memoria de agentes en producción con Hindsight: desplegar AMMiE-2B en el puerto `:8001` como motor de decisión para decidir qué recuerdos persisten, se actualizan o se descartan en cada turno, con latencias de milisegundos compatibles con conversaciones en tiempo real.
- Sistemas multi-peer con Honcho: usar el modelo para resolver a qué peer o identidad pertenece un hecho nuevo, aprovechando su rendimiento declarado del 96,9% en la suite Held-Out Multi-Peer Honcho.
- Actualización de páginas vivas de conocimiento: aplicar la compuerta `noul` y la escala `score` para detectar cuándo un dato ha cambiado de forma genuina y disparar un refresh, evitando reescrituras innecesarias.
- Filtrado de ruido en pipelines RAG: puntuar pares (consulta, fragmento) para descartar recuperaciones irrelevantes antes de pasarlas a un LLM generativo, reduciendo coste y alucinaciones.
- Asistentes de continuidad para cuidadores: el propio autor plantea el caso de sistemas privados y locales que mantengan continuidad de memoria para personas con deterioro cognitivo y sus familias, ejecutables en una sola GPU de consumo.
- Moderación y clasificación conversacional: usar las cabezas de scoring para etiquetar turnos de conversación según relevancia o suficiencia sin invocar un modelo generativo grande.
- Evaluación automática de memorias de agentes: servir el modelo como juez local en pipelines de CI para regresiones de sistemas de memoria, con throughput de hasta 147,1K tok/s en batched.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Suite | Metrica | Resultado AMMiE-2B |
|---|---|---|
| Hindsight | 7-Column Mean | 95,8 |
| OOD 2WikiMultihopQA | Page Refresh | 94,5% |
| Held-Out Multi-Peer Honcho | Precision | 96,9% (Brier 0,0475) |
| 5-Area General Decision Index | Índice | 74,78 (base GLiDE-2B: 75,31; diferencia 0,53 pts) |

Rendimiento de inferencia declarado con el motor `FastGlide`:

| Variante | Precision | Tamano pesos | GPUs | Throughput pico (sm_120) | Latencia |
|---|---|---|---|---|---|
| AMMiE-2B | BF16 | 3,51 GiB | Ampere sm_86+, Ada, Hopper, Blackwell | 73,3K tok/s (B1_T256) | 5,51 ms |
| AMMiE-2B-FP8 | FP8 W8A8 | 2,28 GiB (-35,0%) | Ada sm_89+, Hopper sm_90, Blackwell sm_100/120/121 | 111,5K tok/s (1,54x) | 4,22 ms; 3,62 ms por decisión |

El autor afirma superar a modelos de decisión open-weight y comerciales de tamaño igual o mayor, así como a LLM comerciales de OpenAI, Anthropic y Perplexity evaluados con el mismo adaptador JSON y `reasoning.effort=none`. No se aportan en la información disponible los números desglosados de esos competidores.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 3,5 GiB de pesos más overhead de activaciones y runtime; viable en GPUs de consumo con 8 GiB o más.
- VRAM para FP8: aproximadamente 2,3 GiB de pesos; requiere Ada (sm_89) o superior para aprovechar los kernels FP8.
- VRAM para NVFP4-QAD: variante publicada aparte, orientada a Blackwell (sm_100/120/121).
- GPUs recomendadas: Ampere sm_86+ para BF16, Ada/Hopper/Blackwell para FP8, Blackwell para NVFP4.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GiB (RTX 3060/4060/4070 y superiores); FP8 requiere RTX 40xx o superior.
- Despliegue: motor propietario `FastGlide` (contenedor de serving en el repo `AMMiE-2B-Inference-Engine`), con soporte de `Glide.from_pretrained(...)` en transformers; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI.
- Latencia declarada: 3,62 ms por decisión en FP8; 4,22 ms y 5,51 ms en BF16 según configuración.
- Throughput declarado: hasta 147,1K tok/s en batched y 111,5K tok/s en FP8 sobre sm_120.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMMiE-2B | 1,88B | no disponible | Decisión de memoria de agentes (fine-tune GLiDE-2B) | Fastino Community | Hugging Face + motor propio |
| fastino/GLiDE-2B (base) | ~2B | no disponible | Modelo base híbrido Gated DeltaNet | Fastino (ver repo base) | Hugging Face |
| SpaceshipCreative/Vetti-Rerank-1.5B | 1,54B | no disponible | Reranking (misma suite) | Apache 2.0 | Hugging Face + vLLM |
| SpaceshipCreative/Spaceship-Embed | 596M | no disponible | Embeddings (misma suite) | MIT | Hugging Face + TEI/vLLM |

El autor declara que AMMiE-2B supera a modelos de decisión open-weight y comerciales de tamaño similar o mayor, pero no se detallan en la información disponible los nombres ni las cifras concretas de esos competidores.

## Limitaciones y advertencias

- Modelo especializado: no está pensado para generación de texto libre, chat general ni tareas creativas; su salida son puntuaciones y decisiones estructuradas.
- Riesgo de sobreajuste al dominio: el ajuste se realizó sobre suites propietarias del autor (Hindsight, 2WikiMultihopQA Page Refresh, Honcho), por lo que el rendimiento fuera de esos patrones de memoria no está validado de forma independiente.
- Los benchmarks son autodeclarados y no se han reproducido de forma externa; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Licencia Fastino Community: es una licencia `other`, no OSI; es imprescindible revisar el archivo `LICENSE` antes de cualquier uso comercial o redistribución.
- Dependencia de un runtime propietario: el máximo rendimiento (3,62 ms, 147,1K tok/s) requiere el motor `FastGlide`; con transformers estándar el rendimiento será muy inferior.
- El pipeline declarado es `image-text-to-text`, pero no se documentan tareas de visión concretas ni su calidad; conviene tratar esa capacidad como no validada.
- No se detallan sesgos conocidos, comportamiento ante entradas fuera de distribución ni límites de contexto; se recomienda evaluar con datos propios antes de producción.
- El modelo base GLiDE-2B incorpora capas Qwen3.5-2B, sujetas a su propia licencia incluida en el repo (`licenses/Qwen3.5-2B-LICENSE`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceshipCreative/AMMiE-2B
- Variante FP8: https://huggingface.co/SpaceshipCreative/AMMiE-2B-FP8
- Variante NVFP4-QAD: https://huggingface.co/SpaceshipCreative/AMMiE-2B-NVFP4-QAD
- Modelo base GLiDE-2B: https://huggingface.co/fastino/GLiDE-2B
- Motor de inferencia: https://github.com/SpaceshipCreative/AMMiE-2B-Inference-Engine
- Scripts de entrenamiento, cuantización y benchmarks: https://github.com/SpaceshipCreative/hindsight-models
- Hindsight: https://hindsight.ai y https://github.com/hindsightai/hindsight
- Honcho: https://honcho.dev y https://github.com/plastic-labs/honcho
- Embedding de la suite: https://huggingface.co/SpaceshipCreative/Spaceship-Embed
- Reranker de la suite: https://huggingface.co/SpaceshipCreative/Vetti-Rerank-1.5B
- Licencia: https://huggingface.co/SpaceshipCreative/AMMiE-2B/blob/main/LICENSE
- Paper referenciado (arXiv): 2611.26509
