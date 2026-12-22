# pragmaticcs/PentaCoder-9B

## Resumen

PentaCoder-9B es un modelo de lenguaje causal de 9B parámetros desarrollado por el usuario de Hugging Face pragmaticcs mediante la fusión de cinco checkpoints especializados derivados de Qwen/Qwen3.5-9B. El autor aplica una técnica de merge propia denominada GeoDELLA (Geometric Drop-and-Rescale with Task-Covariance De-Biasing and Spectral Norm Anchoring), que combina los vectores de tarea de cada donante con pesos estratificados por profundidad de capa. El resultado es un modelo puro de texto orientado a código, razonamiento agéntico y ejecución de tareas de ingeniería de software.

La arquitectura subyacente es híbrida recurrente-atención (`qwen3_5_text`): 32 capas decodificadoras organizadas en 8 bloques de 3 capas Gated DeltaNet (atención lineal) por cada capa de atención softmax completa, con una ventana de contexto nativa de 256k tokens. Los cinco donantes aportan especializaciones complementarias: corrección algorítmica (Qwopus3.5-Coder), planificación multi-turno y protocolo de herramientas (MiMo-V2.6-Distill), disciplina de terminal y recuperación de errores (Ornith-1.5), implementación de sistemas de bajo nivel (OxCoder) y razonamiento estructural abstracto (Qwen3.8-Distill).

Su relevancia actual radica en que aborda un problema conocido de los modelos de código por debajo de 10B: la degradación sintáctica y los bucles de repetición cuando fallan comandos de shell o comprobaciones de compilador en entornos agénticos reales. Al combinar checkpoints con RL anti-bucle y trazas de ejecución agéntica, el autor busca un modelo ligero que mantenga robustez operativa con 256k de contexto y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente-atención causal LM (`qwen3_5_text`): 8 bloques × (3 Gated DeltaNet lineal : 1 Gated Softmax) |
| Parámetros totales | 8.953.803.264 (≈8,8B, backbone puro de texto) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos arquitectónicos adicionales: dimensión oculta 4096, dimensión intermedia 12288 (SwiGLU), 32 capas decodificadoras, capas de atención completa en las posiciones 3, 7, 11, 15, 19, 23, 27 y 31. Atención lineal con 16 cabezas de clave y 32 de valor (d_k = d_v = 128); atención completa con 16 cabezas de query y 4 de key-value (GQA, d_h = 256). RoPE 1D parcial (θ = 10⁷, factor 0,25 → 64 dimensiones). Precisión nativa `bfloat16`. Vocabulario de 248.320 tokens, ampliado para Fill-In-The-Middle y tokens de herramientas.

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un merge de seis checkpoints (la base Qwen/Qwen3.5-9B más cinco donantes post-entrenados). La arquitectura base Qwen3.5-9B es un transformer causal híbrido que alterna capas de atención lineal Gated DeltaNet con capas de atención softmax completa en proporción 3:1, lo que reduce el coste computacional en contextos largos manteniendo capacidad de recuperación exacta en las capas de atención completa. El vocabulario ampliado a 248.320 tokens incluye tokens específicos para Fill-In-The-Middle y para el protocolo de llamadas a herramientas.

El método de fusión, GeoDELLA, se describe como un "Drop-and-Rescale geométrico con de-sesgo de covarianza de tarea y anclaje de norma espectral". Los pesos de Qwen3.5-9B actúan como base topológica compartida (W₀) y cada donante aporta vectores de tarea mapeados sobre la profundidad normalizada de capa u ∈ [0, 1]. Los donantes y sus focos declarados son: Qwopus3.5-Coder (corrección algorítmica y descomposición arquitectónica, con trayectorias de destilación de Claude 3.5 Opus), MiMo-V2.6-Distill (planificación multi-turno de SWE-bench e integridad del protocolo de herramientas, con trazas agénticas a gran escala), Ornith-1.5 (disciplina de ejecución en terminal y heurísticas de recuperación de errores, con RL anti-bucle), OxCoder (implementación de sistemas de bajo nivel y robustez en runtime) y Qwen3.8-Distill (razonamiento estructural abstracto y anclaje sintáctico, con cadenas de pensamiento destiladas). El autor no publica el número de tokens de entrenamiento de los donantes ni detalles del dataset, ya que el proceso es exclusivamente de fusión de pesos.

## Capacidades

- Generación de texto y código en inglés y chino.
- Razonamiento y cadenas de pensamiento (los donantes incluyen destilación de CoT; la model card menciona etiquetas think en el contexto de razonamiento).
- Programación agéntica: planificación multi-turno orientada a tareas tipo SWE-bench.
- Uso de herramientas y protocolo de function calling (vocabulario ampliado con tokens de herramientas).
- Ejecución en terminal y recuperación de errores: heurísticas anti-bucle entrenadas por RL en el donante Ornith-1.5.
- Implementación de sistemas de bajo nivel, CLI y APIs.
- Fill-In-The-Middle (FIM) para completado de código en editores.
- Contexto largo de 256k tokens para repositorios y conversaciones extensas.
- Razonamiento estructural y anclaje sintáctico para reducir degradación de formato.

## Casos de uso

- Agente de codificación en terminal: el modelo puede ejecutar ciclos de planificación, edición y verificación de comandos de shell gracias a las heurísticas anti-bucle de Ornith-1.5 y al protocolo de herramientas, reduciendo el riesgo de repeticiones infinitas cuando un comando falla.
- Resolución de issues en repositorios: con 256k tokens de contexto puede cargar varios ficheros de un proyecto y planificar parches multi-fichero al estilo SWE-bench, usando la especialización de MiMo-V2.6-Distill en trazas agénticas.
- Asistente de completado en IDE: el vocabulario incluye tokens FIM, por lo que puede integrarse en editores para sugerencias de relleno en medio de código con el contexto del fichero abierto.
- Generación de código de sistemas y CLI: la aportación de OxCoder cubre implementación de APIs, scripts de operaciones y utilidades de bajo nivel, útil en pipelines de automatización.
- Revisión y corrección algorítmica: la destilación de Qwopus3.5-Coder aporta descomposición de problemas y corrección algorítmica, adecuada para tareas de refactorización y explicación de código.
- Atención al cliente técnica multi-turno: el contexto de 256k permite mantener conversaciones largas con historial de incidencias y documentación adjunta, aunque el soporte lingüístico se limita a inglés y chino.
- Razonamiento matemático y abstracto: la destilación de Qwen3.8-Distill aporta cadenas de pensamiento para problemas estructurados, útil en tutoría o generación de explicaciones paso a paso.

## Benchmarks y rendimiento

La model card no publica una tabla de resultados propia; únicamente enlaza una evaluación independiente del usuario de Hugging Face nerun en su leaderboard 3L2Mark (estado a 6 de diciembre de 2026), cuyos valores numéricos no se incluyen en la información proporcionada.

| Benchmark | Resultado |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| SWE-bench | No disponible (mencionado como foco de entrenamiento, sin cifra) |
| 3L2Mark (nerun) | No disponible (solo enlace a imagen del leaderboard) |

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 18 GB de pesos (8,95B × 2 bytes) más overhead de KV cache; el repo ocupa 17,9 GB.
- En cuantización de 8 bits: alrededor de 9-10 GB; en 4 bits: aproximadamente 5-6 GB (estimación por tamaño, no confirmada en la model card).
- GPU recomendadas para precisión nativa: A100 40GB, H100, L40S o RTX 4090 24GB (esta última ajustada en bf16 con contexto moderado).
- Cabe en GPU de consumo: sí, en RTX 4090 24GB en bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada); el resto de servidores (vLLM, llama.cpp, Ollama, TGI) no se confirman en la información proporcionada, aunque el formato safetensors es compatible con vLLM y TGI.
- Latencia y throughput: no disponibles. La arquitectura híbrida con 3 capas DeltaNet por cada capa de atención completa reduce el coste en contextos largos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PentaCoder-9B | 8,95B | 256k | Apache 2.0 | Merge de 5 donantes Qwen3.5-9B, foco agéntico y código |
| Qwen/Qwen3.5-9B | ≈9B | 256k (según base) | Apache 2.0 (según base) | Modelo base pre-entrenado; sin especialización de código agéntico |
| Qwopus3.5-9B-Coder | ≈9B | No disponible | No disponible | Donante centrado en corrección algorítmica |
| MiMo-V2.6-Distill-Qwen-9B | ≈9B | No disponible | No disponible | Donante centrado en planificación SWE-bench y herramientas |
| OxCoder-9B | ≈9B | No disponible | No disponible | Donante centrado en sistemas de bajo nivel y CLI |

Los datos de contexto y licencia de los donantes no están confirmados en la información proporcionada; se listan como referencia de la misma familia. No se dispone de comparativas de rendimiento numéricas frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen3.5-9B y de donantes destilados de modelos frontera, hereda los sesgos de esos datos.
- Riesgo de alucinación: presente como en cualquier LM; el autor no publica tasas de alucinación ni evaluaciones de fidelidad.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los cinco donantes, no confirmadas en la información disponible.
- El modelo es un merge experimental con 372 descargas y 4 likes en el momento de la consulta; no hay evidencia de validación extensa en producción.
- La técnica GeoDELLA es propietaria del autor y no está revisada por pares; los resultados dependen de la calidad de los checkpoints donantes.
- No se publican benchmarks numéricos propios; la única evaluación enlazada es externa y no se incluyen cifras.
- El contexto de 256k puede degradar la precisión en recuperación lejana; no hay datos de evaluación de aguja en pajar.
- El tamaño del repo (17,9 GB) y la precisión bf16 exigen hardware con al menos 18 GB de VRAM para inferencia sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/pragmaticcs/PentaCoder-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Donante Qwopus3.5-Coder: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- Donante MiMo-V2.6-Distill: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Donante Ornith-1.5: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Donante OxCoder-9B: https://huggingface.co/OrionLLM/OxCoder-9B
- Donante Qwen3.8-9B-Distill: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Leaderboard 3L2Mark de nerun: https://nerun.github.io/3L2Mark/leaderboard.html
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Librería transformers: https://github.com/huggingface/transformers
- Paper referenciado (arXiv:2406.11617): https://arxiv.org/abs/2406.11617
- Paper referenciado (arXiv:2403.19522): https://arxiv.org/abs/2403.19522
