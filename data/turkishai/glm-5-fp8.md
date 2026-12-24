# turkishai/GLM-5-FP8

## Resumen

GLM-5-FP8 es la versión cuantizada en FP8 del modelo GLM-5, desarrollado por Z.ai (zai-org, anteriormente Zhipu AI). El repositorio analizado, `turkishai/GLM-5-FP8`, es un espejo comunitario de `zai-org/GLM-5-FP8` que no modifica los pesos originales y solo añade documentación de atribución y licencia. GLM-5 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 744.000 millones de parámetros totales (40.000 millones activos), diseñado para ingeniería de sistemas complejos y tareas agénticas de horizonte largo.

El salto respecto a GLM-4.5 es notable: pasa de 355.000 millones de parámetros (32.000 millones activos) a 744.000 millones (40.000 millones activos), y el preentrenamiento crece de 23 billones a 28,5 billones de tokens. La innovación arquitectónica principal es la integración de DeepSeek Sparse Attention (DSA), que busca reducir el coste de despliegue manteniendo la capacidad de contexto largo. La versión FP8 reduce el tamaño de los pesos a 756,2 GB, lo que permite servir el modelo en infraestructura de GPU de centro de datos con menor requisito de memoria.

El modelo está publicado bajo licencia MIT y soporta inglés y chino. Su relevancia actual radica en que el autor afirma un rendimiento de referencia (best-in-class) entre los modelos abiertos en razonamiento, programación y tareas agénticas, acercándose a modelos propietarios de frontera como Claude Opus 4.5, Gemini 3 Pro o GPT-5.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con DeepSeek Sparse Attention (DSA), tipo `glm_moe_dsa` |
| Parametros totales | 753.864.139.008 (≈744B, según metadatos del Hub y model card) |
| Parametros activos | 40.000 millones (40B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos en punto flotante de 8 bits) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 756,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Fecha de creacion (espejo) | 2026-12-24 |

## Arquitectura y entrenamiento

GLM-5 emplea una arquitectura MoE con atención dispersa de DeepSeek (DSA), un mecanismo de atención lineal y dispersa que reduce el coste computacional y de memoria en contextos largos. El modelo activa 40.000 millones de parámetros de un total de 744.000 millones en cada paso de inferencia, lo que lo sitúa en la categoría de MoE de escala frontera abierta. La versión FP8 cuantiza los pesos a 8 bits para disminuir el uso de VRAM y acelerar la inferencia en GPU con soporte nativo de FP8.

El preentrenamiento se realizó sobre 28,5 billones de tokens, frente a los 23 billones de GLM-4.5. La model card menciona el desarrollo de `slime`, una infraestructura de RL asíncrona que mejora el throughput y la eficiencia del postentrenamiento, permitiendo iteraciones más finas. No se detallan en la información proporcionada la composición exacta del dataset, ni si se aplicó RLHF, DPO u otras técnicas de alineación concretas. Tampoco se especifica la longitud de contexto efectiva del modelo.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento avanzado, con resultados destacados en benchmarks de matemáticas (AIME 2026 I, HMMT, IMOAnswerBench) y conocimiento (GPQA-Diamond, HLE).
- Programación y resolución de incidencias software (SWE-bench Verified y Multilingual).
- Tareas agénticas y de sistemas: Terminal-Bench 2.0, CyberGym, BrowseComp, τ²-Bench, MCP-Atlas y Tool-Decathlon.
- Uso de herramientas (tool calling / function calling) según lo indican los benchmarks con herramientas (HLE w/ Tools, BrowseComp w/ Context Manage, MCP-Atlas).
- Navegación y búsqueda web agentica (BrowseComp, BrowseComp-Zh).
- Planificación y gestión de contexto en tareas de horizonte largo (Context Manage).
- Capacidades multilingües limitadas a los idiomas declarados (en, zh).

## Casos de uso

- Ingeniería de sistemas y operaciones DevOps automatizadas: con resultados de 56,2–61,1 en Terminal-Bench 2.0, el modelo es adecuado para tareas de terminal, scripts de despliegue y resolución de fallos en entornos reales, integrándose en pipelines de automatización de infraestructura.
- Resolución de incidencias en repositorios de código: su puntuación de 77,8 en SWE-bench Verified y 73,3 en SWE-bench Multilingual permite usarlo como agente de parcheo de bugs en CI/CD, analizando issues y proponiendo cambios verificables.
- Agentes de navegación y búsqueda web: los resultados de BrowseComp (62,0, y 75,9 con gestión de contexto) hacen viable construir asistentes que investiguen en la web, completen tareas de recolección de datos y gestionen ventanas de sesión largas.
- Asistentes de razonamiento matemático y científico: su rendimiento en AIME 2026 I (92,7), HMMT (96,9) e IMOAnswerBench (82,5) lo hace apto para herramientas de tutoría avanzada o resolución de problemas de competición.
- Automatización de flujos con herramientas externas: la puntuación de 89,7 en τ²-Bench y 67,8 en MCP-Atlas lo respaldan para agentes que invocan APIs, bases de datos y servidores MCP en flujos multi-paso.
- Auditoría de seguridad y análisis de código ofensivo/defensivo: con 43,2 en CyberGym, puede utilizarse en herramientas de análisis de vulnerabilidades y pruebas de seguridad automatizadas.
- Atención al cliente multilingüe en inglés y chino: la ventana de contexto (no disponible en la información) y las capacidades conversacionales permiten gestionar diálogos multi-turno en esos dos idiomas, aunque no en castellano.
- Evaluación de conocimiento y QA de alta dificultad: su rendimiento en GPQA-Diamond (86,0) y HLE (30,5, y 50,4 con herramientas) permite usarlo como sistema de respuesta para preguntas técnicas avanzadas con verificación mediante herramientas.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan GLM-5 con GLM-4.7, DeepSeek-V3.2, Kimi K2.5, Claude Opus 4.5, Gemini 3 Pro y GPT-5.2 (xhigh).

| Benchmark | GLM-5 | GLM-4.7 | DeepSeek-V3.2 | Kimi K2.5 | Claude Opus 4.5 | Gemini 3 Pro | GPT-5.2 (xhigh) |
|---|---|---|---|---|---|---|---|
| HLE | 30,5 | 24,8 | 25,1 | 31,5 | 28,4 | 37,2 | 35,4 |
| HLE (w/ Tools) | 50,4 | 42,8 | 40,8 | 51,8 | 43,4* | 45,8* | 45,5* |
| AIME 2026 I | 92,7 | 92,9 | 92,7 | 92,5 | 93,3 | 90,6 | - |
| HMMT Nov. 2025 | 96,9 | 93,5 | 90,2 | 91,1 | 91,7 | 93,0 | 97,1 |
| IMOAnswerBench | 82,5 | 82,0 | 78,3 | 81,8 | 78,5 | 83,3 | 86,3 |
| GPQA-Diamond | 86,0 | 85,7 | 82,4 | 87,6 | 87,0 | 91,9 | 92,4 |
| SWE-bench Verified | 77,8 | 73,8 | 73,1 | 76,8 | 80,9 | 76,2 | 80,0 |
| SWE-bench Multilingual | 73,3 | 66,7 | 70,2 | 73,0 | 77,5 | 65,0 | 72,0 |
| Terminal-Bench 2.0 (Terminus 2) | 56,2 / 60,7† | 41,0 | 39,3 | 50,8 | 59,3 | 54,2 | 54,0 |
| Terminal-Bench 2.0 (Claude Code) | 56,2 / 61,1† | 32,8 | 46,4 | - | 57,9 | - | - |
| CyberGym | 43,2 | 23,5 | 17,3 | 41,3 | 50,6 | 39,9 | - |
| BrowseComp | 62,0 | 52,0 | 51,4 | 60,6 | 37,0 | 37,8 | - |
| BrowseComp (w/ Context Manage) | 75,9 | 67,5 | 67,6 | 74,9 | 67,8 | 59,2 | 65,8 |
| BrowseComp-Zh | 72,7 | 66,6 | 65,0 | 62,3 | 62,4 | 66,8 | 76,1 |
| τ²-Bench | 89,7 | 87,4 | 85,3 | 80,2 | 91,6 | 90,7 | 85,5 |
| MCP-Atlas (Public Set) | 67,8 | 52,0 | 62,2 | 63,8 | 65,2 | 66,6 | 68,0 |
| Tool-Decathlon | 38,0 | 23,8 | 35,2 | 27,8 | 43,5 | 36,4 | 46,3 |
| Vending Bench 2 | $4.432,12 | $2.376,82 | $1.034,00 | $1.198,46 | $4.967,06 | $5.478,16 | $3.591,33 |

Notas de la fuente: `*` indica puntuaciones del conjunto completo; `†` indica una versión verificada de Terminal-Bench 2.0 (la descripción del pie está truncada en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. Con 753,86 miles de millones de parámetros en FP8, el peso de los pesos ocupa aproximadamente 754 GB, por lo que se requiere un nodo multi-GPU de alta memoria para cargar el modelo completo en precisión FP8.
- GPU recomendadas: no especificadas en la información proporcionada; por el tamaño y formato FP8, encaja en GPUs de centro de datos con soporte nativo FP8 (por ejemplo, familias A100, H100, H200 o B200), aunque no se indica una configuración concreta.
- GPU de consumo: no se indica que el modelo quepa en una GPU consumer; con ~754 GB de pesos, no es viable en RTX 4090 ni similares sin cuantizaciones adicionales más agresivas, que no están documentadas en la información disponible.
- Opciones de despliegue: el repositorio usa la librería `transformers`; no hay en la información proporcionada referencias a vLLM, llama.cpp, Ollama, TGI u otros servidores. Existe un endpoint de la API de Z.ai (docs.z.ai) y una demo web en chat.z.ai.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado (según model card) |
|---|---|---|---|---|---|
| GLM-5-FP8 | 744B totales / 40B activos | no disponible | MIT | Hugging Face (zai-org y espejo turkishai) | SWE-bench Verified 77,8; BrowseComp 62,0; τ²-Bench 89,7 |
| GLM-4.7 | no disponible | no disponible | no disponible | referenciado en la model card | SWE-bench Verified 73,8; CyberGym 23,5 (inferior a GLM-5) |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible | referenciado en la model card | SWE-bench Verified 73,1; BrowseComp 51,4 |
| Kimi K2.5 | no disponible | no disponible | no disponible | referenciado en la model card | HLE 31,5; SWE-bench Verified 76,8 |
| Claude Opus 4.5 | propietario | no disponible | propietario | API | SWE-bench Verified 80,9; Terminal-Bench 59,3 |
| Gemini 3 Pro | propietario | no disponible | propietario | API | GPQA-Diamond 91,9; Vending Bench 2 $5.478,16 |
| GPT-5.2 (xhigh) | propietario | no disponible | propietario | API | GPQA-Diamond 92,4; HMMT 97,1 |

La comparativa de parámetros, contexto y licencia de los modelos de referencia no está detallada en la información proporcionada, salvo las filas de benchmarks anteriores.

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés y chino; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide planificar el uso en aplicaciones que dependan de ventanas concretas.
- El repositorio `turkishai/GLM-5-FP8` es un espejo comunitario sin descargas ni likes; no debe considerarse la fuente canónica. Para producción conviene referenciar `zai-org/GLM-5-FP8` y el commit original indicado en la model card.
- Al ser un MoE de 744B con pesos FP8, el coste de despliegue y de VRAM es muy alto; no es adecuado para entornos sin múltiples GPU de centro de datos.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks de razonamiento y agentes no eliminan errores factuales en producción.
- La licencia MIT permite uso comercial según el texto de la licencia, pero la model card no detalla restricciones adicionales de uso aceptable; conviene verificar los términos del proyecto original.
- La model card no documenta sesgos conocidos ni datos de seguridad; no hay evidencia de filteración de contenido sensible.
- La puntuación de HLE es inferior a la de modelos propietarios de frontera (Gemini 3 Pro, GPT-5.2), por lo que en tareas de conocimiento muy difícil puede quedar por detrás.
- Los datos de benchmarks proceden del propio autor del modelo y no han sido verificados de forma independiente en la información disponible.

## Enlaces

- Repositorio espejo: https://huggingface.co/turkishai/GLM-5-FP8
- Repositorio original: https://huggingface.co/zai-org/GLM-5-FP8
- Commit referenciado del original: https://huggingface.co/zai-org/GLM-5-FP8/tree/4f96cc5eec29dcee5d6ded54f7ffe889438f9516
- Informe técnico (arXiv): https://arxiv.org/abs/2602.15763
- Página del paper en Hugging Face: https://huggingface.co/papers/2602.15763
- Repositorio GitHub: https://github.com/zai-org/GLM-5
- Infraestructura de RL slime: https://github.com/THUDM/slime
- API de Z.ai: https://docs.z.ai/guides/llm/glm-5
- Demo web: https://chat.z.ai
- Discord: https://discord.gg/QR7SARHRxK
- Licencia MIT: https://opensource.org/license/mit
