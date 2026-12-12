# philbert440/rivet-1

## Resumen

rivet-1 es un modelo multimodal de tipo image-text-to-text desarrollado por philbert440, derivado del modelo base Qwen/Qwen4-35B-A3B mediante ajuste fino. Está diseñado específicamente como "memory worker" para RivetHub: convierte transcripciones largas de sesiones de agentes de programación (8k-64k tokens) en resúmenes JSON estructurados con citas verificables, estados de entidades y páginas wiki actualizables. Además, incluye una cabeza de decisión ("Decision Head") calibrada de 264 ranuras y un token para tareas de enrutamiento, triaje y clasificación en 76 temas.

El modelo emplea una arquitectura MoE (Mixture of Experts) con 56.823 millones de parámetros totales y aproximadamente 3B parámetros activos por token, con una longitud de contexto nativa de 1M tokens. Incorpora una torre de visión congelada que procesa capturas de pantalla, diagramas y documentos dentro de las sesiones, y que según el autor es bit-exacta en sus 333 tensores. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que aborda un problema concreto de los agentes de programación: la gestión de memoria a largo plazo entre sesiones. El autor reporta que rivet-1 supera a modelos frontera en la tarea específica de destilación de memoria (97,3% frente a 84,3-87,4% en tareas de memoria de 4 modos), con latencias locales de 2,70 s en 2× V100. Es importante subrayar que se trata de una afirmación específica de tarea, no de capacidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B) con torre de visión congelada |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1M tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

rivet-1 se construye sobre Qwen/Qwen4-35B-A3B, un modelo MoE con 56,8B parámetros totales y aproximadamente 3B activos por token. La arquitectura combina una torre de visión congelada con el backbone de lenguaje, lo que permite procesar capturas de pantalla, diagramas y documentación dentro de las sesiones de agente. El modelo incorpora además una cabeza de decisión ("Decision Head") denominada JEV, calibrada con 264 ranuras y un solo token de salida, que se expone mediante el endpoint `/v1/decide` para tareas de triaje, clasificación en 76 temas, resolución de alias de entidades y comprobaciones de fundamentación.

El autor indica que el checkpoint se entrenó con "cero datos privados de entrenamiento" y "cero fugas canary", y que la torre de visión es bit-exacta en sus 333 tensores (SHA256 92a82928213aaa1f0a0da4f6a8227c0759f8bca334f13ae5954df546b4c0206b). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo está orientado a dos roles: un "System 2" de memoria (generación de resúmenes JSON citados) y un "System 1" de decisión (enrutamiento en un solo forward pass).

## Capacidades

- Generación de texto y razonamiento sobre transcripciones largas de sesiones de agentes de programación.
- Destilación de memoria: conversión de transcripciones de 8k-64k+ tokens en resúmenes JSON estructurados con citas `[S#:T#]`.
- Generación de estados de entidades y páginas wiki vivas actualizables.
- Clasificación y enrutamiento mediante la cabeza JEV: triaje, clasificación en 76 temas, resolución de alias de entidades y comprobaciones de fundamentación en un solo token.
- Procesamiento multimodal: lectura de capturas de pantalla, diagramas y documentación dentro de las sesiones.
- Capacidades conversacionales multi-turno.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: orientado a la gestión de memoria de agentes, no como agente autónomo general.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Destilación de memoria de agentes de programación: el modelo convierte transcripciones largas de sesiones (8k-64k tokens) en resúmenes JSON con citas verificables, lo que permite a agentes frontera recuperar contexto entre sesiones sin arrastrar el transcript completo. Es adecuado por su contexto de 1M tokens y su entrenamiento específico en tareas de memoria.
- Generación de wikis vivas de proyectos: a partir de sesiones acumuladas, rivet-1 produce y actualiza páginas wiki estructuradas con referencias a las fuentes, útil para documentación técnica que evoluciona con el código.
- Enrutamiento y triaje de consultas: la cabeza JEV de 264 ranuras permite clasificar entradas en 76 temas y decidir el destino de una consulta en un solo forward pass, adecuado para sistemas de atención o pipelines de procesamiento por lotes.
- Resolución de entidades y aliases: en bases de conocimiento de proyectos, el modelo puede unificar referencias a la misma entidad (ficheros, funciones, módulos) y mantener estados consistentes entre sesiones.
- Verificación de fundamentación (groundedness): comprobación de que las afirmaciones generadas por un agente están respaldadas por evidencia de la sesión, reduciendo alucinaciones en pipelines de memoria.
- Procesamiento de documentación visual: lectura de capturas de pantalla y diagramas dentro de sesiones de agente para incorporarlos a la memoria estructurada, gracias a su torre de visión.
- Reducción de costes en agentes en la nube: según el autor, emparejar rivet-1 con rh-embed-1 reduce los tokens de prompt en la nube entre un 91,4% y un 93,7%, lo que abarata el uso de modelos frontera en tareas con memoria persistente.

## Benchmarks y rendimiento

Los datos de benchmarks proceden de la model card del autor y miden tareas específicas de memoria, no capacidad general.

| Benchmark | rivet-1 (local, 2× V100, 3B activos) | Grok 4.7 | Claude Opus 5.5 | GPT-Sol-6.2 |
|---|---|---|---|---|
| Memory Worker 4 modos (48 tareas) | 97,3% | 87,4% | 86,2% | 84,3% |
| Citation F1 (summarize) | 90,1% (P 88,3% / R 95,2%) | 52,7% (P 36,7% / R 100%) | 53,9% (P 37,7% / R 100%) | 51,6% (P 36,8% / R 91,1%) |
| Supersession F1 (entity_state) | 95,6% (100% entidad) | 73,1% (100% entidad) | 68,9% (97,2% entidad) | 77,0% (66,7% entidad) |
| Wiki / Categorize | 100% / 99,0% | 100% / 100% | 98,8% / 99,4% | 95,0% / 99,4% |
| Zero-Echo Hygiene | 48/48 | 46/48 | 47/48 | 47/48 |
| Latencia media (8k-32k) | 2,70 s | 85,71 s | 10,33 s | 31,03 s |

| Benchmark (3 semillas, temperatura 0,0) | Base Qwen4-35B-A3B | rivet-1 |
|---|---|---|
| Suite B Grounded (n=640 × 3 semillas) | 0,2604 | 0,9504 |

En la evaluación de agentes frontera con y sin memoria de RivetHub (16 espacios de trabajo multi-sesión), rivet-1 + rh-embed-1 elevaron la precisión de arranque en frío del 0% al 81,2% en Claude Opus 5.5, GPT-Sol-6.2 y Grok 4.7, con ahorros de tokens de prompt del 91,4%-93,7%. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 56,8B parámetros totales, en BF16 requeriría aproximadamente 114 GB, y en cuantizaciones de 8 bits o 4 bits bajaría a rangos de 57 GB o 28 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor reporta ejecución en 2× V100 (32 GB cada una) para las evaluaciones; también se menciona una evaluación en B200. Para el checkpoint BF16 completo se necesitarían GPUs de 80 GB (A100, H100) o múltiples GPUs.
- ¿Cabe en GPU de consumo? No en BF16; con cuantización agresiva podría ser posible en GPUs de 24-48 GB, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers (librería indicada); se desconoce soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: latencia media de 2,70 s en 2× V100 para tareas de 8k-32k tokens según el autor; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rivet-1 | 56,8B totales / ~3B activos (MoE) | 1M | Memoria de agentes y decisión (multimodal) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | ~35B (MoE, según nombre) | no disponible | Modelo generalista | no disponible | Hugging Face |
| Grok 4.7 | no disponible | no disponible | Modelo frontera en la nube | propietaria | API en la nube |
| Claude Opus 5.5 | no disponible | no disponible | Modelo frontera en la nube | propietaria | API en la nube |

La comparación con modelos frontera en la nube se limita a la tarea específica de memoria de agente reportada por el autor; no hay datos de capacidad general que permitan una comparación amplia. rh-embed-1 es el embedder complementario del mismo autor, no un competidor directo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado principalmente en inglés, puede presentar sesgos lingüísticos y culturales propios de ese dominio.
- Riesgo de alucinación: aunque el modelo está orientado a la fundamentación con citas y reporta métricas altas de groundedness en la Suite B, sigue siendo un modelo generativo y puede producir citas o estados incorrectos en contextos fuera de distribución.
- Limitaciones de contexto o idioma: la model card solo declara inglés; el contexto de 1M tokens es nativo según el autor, pero no se detallan degradaciones a longitudes extremas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las licencias del modelo base Qwen4-35B-A3B.
- Caveats para producción: las cifras de rendimiento son afirmaciones del autor medidas en tareas específicas de memoria con esquemas JSON explícitos; no deben extrapolarse a capacidad general. El modelo está especializado en un rol concreto (memory worker y decision head), no es un asistente generalista. No se dispone de información sobre cuantizaciones oficiales ni sobre soporte en motores de inferencia distintos de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/philbert440/rivet-1
- Página del modelo: https://rivethub.ai/rivet-1.html
- Documentación del servicio de memoria: https://rivethub.dev/memory-service.html
- Descarga de Desktop / plugin T3: https://rivethub.io/download.html
- RivetHub Cloud: https://rivethub.cloud/
- Space de rh-embed-1: https://huggingface.co/spaces/philbert440/rh-embed-1
- Colección RivetHub Memory: https://huggingface.co/collections/philbert440/rivethub-memory
- Guía local para V100: https://philtompkins.com/models/rivet-1
- Embedder complementario rh-embed-1: https://huggingface.co/philbert440/rh-embed-1
