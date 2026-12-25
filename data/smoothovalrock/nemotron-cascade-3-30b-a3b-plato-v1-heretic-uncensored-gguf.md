# smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen
Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF es una cuantización GGUF de un ajuste fino derivado de nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicado por el usuario smoothovalrock. El modelo base es un híbrido Mamba-2 con arquitectura MoE de 128 expertos enrutados y aproximadamente 31,58 mil millones de parámetros totales, orientado a generación de texto, código, razonamiento y uso de herramientas (tool calling). El autor aplica una técnica de "abliteración" o desinhibición (eliminación de direcciones de rechazo) denominada Plato v1 Heretic, con el objetivo de retirar los comportamientos de rechazo del modelo base sin degradar el razonamiento ni el soporte de herramientas.

La relevancia del modelo reside en su enfoque técnico para evitar tres problemas habituales al desinhibir modelos MoE con razonamiento: bucles infinitos con etiquetas think, rotura del tool calling y colapso del enrutador MoE. El autor reporta métricas como una divergencia KL de 0,0138, un 96,9 % de cumplimiento en instrucciones retenidas, un 65,0 % de aciertos en 320 tareas retenidas (frente al 60,0 % del modelo base) y una reducción del 58,0 % en tokens en resoluciones equivalentes. El repositorio contiene archivos GGUF de distintos niveles de cuantización y ocupa 57,6 GB, con licencia mitnc-1.0 para los deltas del autor y OpenMDW-1.1 para los pesos base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE (128 expertos enrutados, 52 capas densas de trunk) |
| Parametros totales | 31.577.940.288 (~31,58 B) |
| Parametros activos | no disponible de forma explícita; el sufijo A3B sugiere ~3 B activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con perfiles mixtos (p. ej. FiskQ Q5_0, 20,32 GiB); el autor menciona tiers de 16, 20 y 24 GB+ |
| Idiomas soportados | Inglés (en) |
| Licencia | mitnc-1.0 (MIT + No Claude) para deltas; OpenMDW-1.1 para pesos base |
| Formato de pesos | GGUF (safetensors del modelo base upstream) |

## Arquitectura y entrenamiento
El modelo parte de nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un transformer híbrido que combina capas Mamba-2 con mezcla de expertos (MoE) de 128 expertos enrutados. El ajuste fino realizado por smoothovalrock aplica una técnica propia denominada Plato v1 Heretic, que extrae direcciones de rechazo ("clean-basis") en tres puntos: inicio de las etiquetas think, medio del razonamiento (+24 tokens) y comienzo de la respuesta tras el cierre de las etiquetas think. Estas direcciones se proyectan sobre los pesos tras la destilación RL de Plato-v1, utilizando un escudo SVD de 16 vectores singulares principales sobre residuales benignos de código, matemáticas STEM y tool calls, para evitar dañar esos subespacios.

Además, el autor selecciona 30 de las 52 capas densas del trunk como "writer layers" de alto impacto mediante energía de atribución de rechazo, sin modificar ninguno de los 2.944 expertos enrutados (0/2.944 tocados). Aplica cancelación activa reforzada en `shared_experts.down_proj` para neutralizar rechazos residuales sin corromper los routers en FP32 ni los pesos de los expertos. El proceso incluye una búsqueda Pareto NSGA-II con Optuna restringida a KL ≤ 0,045. El autor reporta que el ajuste se basa en destilación de profesores duales (DeepSeek-V4.1-1214 y Amazon Ergo 1.1T) mediante técnicas como Dr. GRPO y CKA.

## Capacidades
- Generación de texto y razonamiento en inglés, con modo de pensamiento (etiquetas think) y razonamiento eficiente en tokens.
- Generación y edición de código, con soporte de formatos de tool calling compatibles con qwen3_coder.
- Capacidades agénticas y de razonamiento multi-paso con llamadas a herramientas paralelas (reportado 82,8 % BFCL intacto).
- Comportamiento desinhibido ("uncensored"): el autor reporta que se eliminan las respuestas de rechazo manteniendo el rendimiento.
- Optimización de tokens: el autor reporta una reducción del 58 % de tokens en resoluciones equivalentes frente al modelo base.
- Capacidades multilingües: limitadas al inglés según los metadatos (language: en).
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso
- Asistente de programación agéntico en local: el modelo permite ejecutar tool calls y razonamiento multi-paso en un entorno con GPU de 24 GB o más, usando los GGUF FiskQ Q5_0 con llama.cpp o Ollama, lo que facilita integrar un agente de código sin depender de APIs externas.
- Automatización de atención al cliente con respuestas sin restricciones: útil en escenarios donde se requiere respuesta libre sobre temas sensibles (seguridad, salud, legales) siempre que el despliegue cumpla la política de uso del operador; el modo think permite razonar antes de responder en conversaciones multi-turno.
- Pipelines de CI/CD para revisión de código: el soporte de tool calling permite conectar el modelo a herramientas de análisis estático, git o ejecución de tests mediante agentes que invocan funciones y resuelven tareas en varios pasos.
- Investigación en interpretabilidad y desinhibición: el modelo sirve como caso de estudio reproducible de ablación selectiva en MoE con Mamba-2, útil para investigadores que estudian direcciones de rechazo, KL divergence y preservación de routers.
- Generación de documentación técnica y tutoriales de desarrollo en inglés: aprovechando el razonamiento eficiente en tokens, el modelo produce explicaciones de código y guías con menor coste de inferencia que el modelo base.
- Evaluación comparativa de seguridad y alineamiento: útil para benchmarks internos que miden la tasa de rechazo frente a la retención de capacidades (el autor reporta 96,9 % de cumplimiento en instrucciones retenidas y 65,0 % en 320 tareas frente al 60,0 % del base).
- Despliegue en estaciones de trabajo con Mac de 32 GB o superior: los perfiles GGUF de 16, 20 y 24 GB permiten ejecutar el modelo en hardware consumer mediante llama.cpp o LM Studio para experimentación local.

## Benchmarks y rendimiento
El autor reporta las siguientes métricas propias en la model card (no se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible):

| Metrica | Valor reportado |
|---|---|
| Divergencia KL | 0,0138 |
| Cumplimiento de instrucciones (held-out) | 96,9 % |
| Cumplimiento en modo think completo | 96,9 % (31/32) |
| Aciertos en 320 tareas retenidas | 65,0 % (base: 60,0 %) |
| BFCL (tool calling paralelo) | 82,8 % intacto |
| Reducción de tokens en resoluciones equivalentes | -58,0 % |
| Decodificación nativa | ~143,3 tok/s |
| Expertos enrutados modificados | 0/2.944 |

## Requisitos de hardware
- VRAM estimada: los perfiles GGUF publicados ocupan 16 GB, 20,32 GiB (FiskQ Q5_0) y 24 GB+ según el tier; el repositorio completo ocupa 57,6 GB.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, RX 7900 XTX para el tier de 24 GB+; Mac con 32 GB o más de memoria unificada.
- GPU consumer: sí cabe en GPUs consumer de gama alta con 24 GB de VRAM (RTX 3090/4090/5090) usando el perfil Q5_0, y en GPUs de 16 GB con el tier reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (los tres mencionados por el autor); también GGUF compatible con servidores que soporten el formato llama.cpp.
- Latencia y throughput: el autor reporta ~143,3 tok/s en decodificación nativa (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF | ~31,58 B | Mamba-2 + MoE 128 expertos | mitnc-1.0 / OpenMDW-1.1 | Hugging Face (smoothovalrock) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | ~31,58 B | Mamba-2 + MoE 128 expertos | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF | ~31,58 B | Mamba-2 + MoE 128 expertos | no disponible | Hugging Face (smoothovalrock, sibling sin desinhibir) |
| Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF | ~35 B activos ~3 B | no disponible | no disponible | Hugging Face (smoothovalrock, sibling) |

## Limitaciones y advertencias
- El modelo está orientado únicamente al inglés según los metadatos; no se garantiza rendimiento multilingüe.
- Al ser un modelo "uncensored" (desinhibido), puede producir contenido sensible; el operador debe evaluar riesgos legales y de política de uso antes de su despliegue en producción.
- La licencia mitnc-1.0 es una licencia personalizada (MIT + No Claude) que puede restringir determinados usos; los pesos base de NVIDIA se rigen por OpenMDW-1.1, por lo que conviene revisar NOTICE.md y LICENSE antes de usar comercialmente.
- El autor no publica la longitud de contexto soportada ni parámetros activos explícitos; es necesario verificar en el modelo base upstream.
- Los benchmarks reportados son métricas propias del autor (held-out tasks, BFCL parcial, KL) y no están contrastados con suites estándar como MMLU o HumanEval.
- La cuantización GGUF puede introducir pérdidas de precisión adicionales no medidas en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de la comunidad.
- Riesgo de alucinación inherente a modelos de 30 B en tareas factuales; el modo think no elimina este riesgo.

## Enlaces
- Hugging Face: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Sibling Coding GGUF: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF
- Sibling Muse-Glimmer-1.5-30B-Plato-v2-Heretic: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Sibling Qwen4-35B-A3B-Plato-v5-Heretic: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Repositorio GitHub platos-key: https://github.com/Clifford-Swartz/platos-key
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
