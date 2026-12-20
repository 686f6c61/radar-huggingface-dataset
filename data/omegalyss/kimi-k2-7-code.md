# omegalyss/Kimi-K2.7-Code

## Resumen

Kimi K2.7 Code es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) orientado a tareas de programación y flujos agénticos, desarrollado por Moonshot AI y publicado en Hugging Face bajo el identificador `omegalyss/Kimi-K2.7-Code` (repositorio espejo del modelo oficial de Moonshot AI). Se construye sobre Kimi K2.6 y está diseñado para completar tareas de ingeniería de software de largo horizonte de forma autónoma, con mejoras sustanciales en eficiencia de tokens: reduce el uso de tokens de razonamiento (etiquetas think) aproximadamente un 30 % respecto a K2.6.

La arquitectura es MoE con 1 billón (1T) de parámetros totales y 32B activados por token, 61 capas (una densa), mecanismo de atención MLA, 384 expertos (8 seleccionados por token más 1 compartido) y una ventana de contexto de 256K tokens. Incluye un codificador de visión MoonViT de 400M de parámetros, lo que habilita entrada de imagen y texto (`image-text-to-text`).

Su relevancia radica en que compite directamente en benchmarks de código y agentes con modelos propietarios de frontera (GPT-5.5, Claude Opus 4.8) manteniendo pesos abiertos bajo licencia Modified MIT, lo que permite inspección, autoalojamiento y ajuste fino para equipos que no quieren depender de APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención MLA, activación SwiGLU y codificador de visión MoonViT |
| Parametros totales | 1T |
| Parametros activos | 32B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | `compressed-tensors` (el repositorio declara la librería de compresión); no se detallan esquemas concretos (FP8, INT4, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Modified MIT (`license: other`, `license_name: modified-mit`) |
| Formato de pesos | safetensors (librería `transformers`, código personalizado `custom_code`) |

Datos adicionales de arquitectura: 61 capas (1 densa), dimensión oculta de atención 7168, dimensión oculta MoE por experto 2048, 64 cabezas de atención, 384 expertos, 8 expertos seleccionados por token, 1 experto compartido, vocabulario de 160K, codificador de visión MoonViT con 400M de parámetros. Tamaño del repositorio: 595,2 GB.

## Arquitectura y entrenamiento

Kimi K2.7 Code es un transformer de tipo MoE con atención de latencia reducida (MLA, Multi-head Latent Attention) y activación SwiGLU. El modelo reparte su capacidad en 384 expertos de los que se activan 8 por token, más un experto compartido, lo que da un ratio de activación muy bajo (32B activos sobre 1T totales) y permite inferencia con coste computacional de un modelo denso de 32B manteniendo la capacidad efectiva de uno de 1T. La arquitectura incluye 61 capas, de las cuales una es densa, con dimensión de atención de 7168 y 64 cabezas.

El modelo se construye sobre Kimi K2.6 y está especializado en tareas de programación y agentes de largo horizonte. El autor declara mejoras en la finalización de tareas end-to-end en flujos complejos de ingeniería de software y una reducción de aproximadamente el 30 % en tokens de razonamiento (etiquetas think) frente a K2.6. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones de inferencia como decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) activable, con mayor eficiencia de tokens que la versión anterior.
- Programación y tareas de ingeniería de software: el modelo está explícitamente orientado a coding, con evaluación en benchmarks propios de agentes de código sobre más de 10 lenguajes y stacks de producción.
- Razonamiento agéntico de múltiples pasos y ejecución de tareas de largo horizonte.
- Soporte de uso con herramientas y protocolos de agentes, evidenciado por benchmarks MCP (MCP Atlas, MCP Mark Verified) y Kimi Claw 24/7 Bench.
- Capacidades multimodales de entrada: pipeline `image-text-to-text` con codificador de visión MoonViT, por lo que acepta imágenes junto con texto.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).
- Integración con la CLI propia del autor (Kimi Code CLI) para flujos de agente de código.

## Casos de uso

- Agente de programación autónomo en repositorios reales: el modelo puede recibir un issue o una descripción de tarea y ejecutar un ciclo de planificación, edición de ficheros y verificación con una ventana de 256K tokens, suficiente para cargar varios ficheros de contexto y el historial de la conversación sin truncar. Su evaluación en Kimi Code Bench v2 (62,0) y Program Bench (53,6) respalda este escenario.
- Asistente de revisión de código en pipelines de CI/CD: integrado como paso de revisión con tool calling, puede analizar diffs, consultar el repositorio mediante herramientas y emitir comentarios o parches. El modo de pensamiento con menor consumo de tokens reduce el coste por revisión frente a K2.6.
- Orquestación de agentes con MCP: al obtener 76,0 en MCP Atlas y 81,1 en MCP Mark Verified, es adecuado para agentes que invocan servidores MCP (acceso a bases de datos, APIs internas, sistemas de ficheros) en flujos multi-herramienta.
- Depuración de incidentes de producción: con contexto de 256K puede ingerir logs extensos, trazas y fragmentos de código simultáneamente y razonar sobre la causa raíz, un caso de uso alineado con las tareas de incidentes de producción que el autor cita en su benchmark interno.
- Migración y refactorización de código a gran escala: tareas que requieren leer y modificar múltiples ficheros de forma coherente se benefician del contexto largo y de la capacidad agéntica de ejecutar pasos intermedios con verificación.
- Análisis de capturas y diagramas técnicos: gracias al codificador MoonViT y al pipeline image-text-to-text, puede interpretar diagramas de arquitectura, capturas de errores o interfaces para generar código o documentación asociada.
- Automatización de tareas de infraestructura y backend: el benchmark interno cubre servicios de backend e infraestructura, por lo que encaja en generación de scripts de despliegue, configuración y diagnóstico de sistemas.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados con modo de pensamiento activado, temperatura 1,0, top-p 0,95 y contexto de 262.144 tokens para los modelos Kimi):

| Benchmark | Kimi K2.6 | Kimi K2.7 Code | GPT-5.5 | Claude Opus 4.8 |
|---|---|---|---|---|
| Kimi Code Bench v2 | 50,9 | 62,0 | 69,0 | 67,4 |
| Program Bench | 48,3 | 53,6 | 69,1 | 63,8 |
| MLS Bench Lite | 26,7 | 35,1 | 35,5 | 42,8 |
| Kimi Claw 24/7 Bench | 42,9 | 46,9 | 52,8 | 50,4 |
| MCP Atlas | 69,4 | 76,0 | 79,4 | 81,3 |
| MCP Mark Verified | 72,8 | 81,1 | 92,9 | 76,4 |

Notas de evaluación: Kimi Code Bench v2 es un benchmark interno del autor con tareas de ingeniería de software en más de 10 lenguajes y stacks de producción. GPT-5.5 se evaluó en Codex con modo xhigh y Claude Opus 4.8 en Claude Code con modo xhigh. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1T de parámetros totales y pesos en safetensors de un repositorio de 595,2 GB, la inferencia en precisión completa exige un clúster multi-GPU; el repositorio usa `compressed-tensors`, lo que reduce el tamaño en disco pero no se detalla el esquema de cuantización ni la VRAM resultante.
- GPU recomendadas: no disponible. Por el tamaño del modelo, el despliegue realista requiere nodos multi-GPU de centro de datos (clase H100/H200/A100); no cabe en GPU de consumo.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090, etc.) en su configuración publicada.
- Opciones de despliegue: el repositorio declara `transformers` con `custom_code` y `compressed-tensors`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Kimi K2.7 Code | 1T totales / 32B activos (MoE) | 256K | Modified MIT | Kimi Code Bench v2: 62,0; MCP Mark Verified: 81,1 |
| Kimi K2.6 | no disponible | no disponible | no disponible | Kimi Code Bench v2: 50,9; MCP Mark Verified: 72,8 |
| GPT-5.5 | no disponible | no disponible | propietaria | Kimi Code Bench v2: 69,0; MCP Mark Verified: 92,9 |
| Claude Opus 4.8 | no disponible | no disponible | propietaria | Kimi Code Bench v2: 67,4; MCP Mark Verified: 76,4 |

Kimi K2.7 Code mejora de forma consistente a K2.6 en todos los benchmarks publicados (por ejemplo, +11,1 puntos en Kimi Code Bench v2 y +8,3 en MCP Mark Verified) y se sitúa por debajo de GPT-5.5 y Claude Opus 4.8 en la mayoría de métricas, salvo en MCP Mark Verified, donde supera a Claude Opus 4.8 (81,1 frente a 76,4). Los datos de parámetros, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica; como modelo orientado a agentes de código, conviene verificar sus salidas con tests y ejecución real antes de aplicar cambios en producción.
- Limitaciones de contexto o idioma: el contexto es de 256K tokens, amplio pero finito; el soporte de idiomas no está declarado, por lo que no se puede confirmar el rendimiento en castellano u otros idiomas.
- Restricciones de licencia: licencia Modified MIT (`license: other`), que no es MIT estándar; es necesario revisar el texto completo de la licencia antes de uso comercial. No se detallan las cláusulas modificadas en la información disponible.
- Requisitos de despliegue: el tamaño del repositorio (595,2 GB) y los 1T de parámetros implican infraestructura de centro de datos; no es viable en hardware de consumo.
- Código personalizado: el repositorio requiere `custom_code` y `compressed-tensors`, lo que puede complicar la integración con frameworks de inferencia estándar.
- Repositorio espejo: el identificador `omegalyss/Kimi-K2.7-Code` tiene 0 descargas y 0 likes y no pertenece a la organización oficial de Moonshot AI; para uso en producción conviene verificar la procedencia y los pesos frente al repositorio oficial.
- Evaluaciones parcialmente internas: Kimi Code Bench v2 y Kimi Claw 24/7 Bench son benchmarks del propio autor, por lo que sus resultados deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/omegalyss/Kimi-K2.7-Code
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K2.7-Code/blob/main/LICENSE
- Web de Kimi Code: https://www.kimi.com/code
- Homepage de Moonshot AI: https://www.moonshot.ai
- Twitter/X: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
