# zosmaai/CyberZorro-35B-A3B-NVFP4

## Resumen

CyberZorro-35B-A3B-NVFP4 es un empaquetado cuantizado en formato NVFP4 del modelo Cyber-Frost-35B, un fine-tune de ciberseguridad desarrollado por Blackfrost AI sobre la base Qwen/Qwen4-35B-A3B. Lo publica Zosma AI como un pack de un solo fichero `.basalt` orientado al motor de inferencia Basalt, con el objetivo de ejecutar los mismos pesos en una única GPU de consumo (RTX 5090) en lugar de requerir dos a cuatro aceleradores de centro de datos B300 como el checkpoint NVFP4 original.

El modelo subyacente es un MoE híbrido de 35 mil millones de parámetros totales con 3 mil millones activos por token, atención híbrida, una tabla de embeddings n-gram por capa (Per-Layer Embedding), hyper-connections y una torre de visión dinámica. Soporta una ventana de contexto de 262.144 tokens por sesión y hasta 8 slots concurrentes (2 millones de tokens agrupados). Está especializado en tareas de ciberseguridad y red-team, e incorpora decodificación especulativa mediante un cabezal drafter DFlash 2 y multi-token prediction (MTP).

La relevancia actual del modelo radica en su empaquetado: consigue 397 tok/s en prosa, 1.020 tok/s en salida estructurada y 938 tok/s agregados con 8 sesiones concurrentes de 262K en una sola RTX 5090, con un consumo de 19 GiB de VRAM y sin derrame a RAM del sistema. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención híbrida, Per-Layer Embedding n-gram, hyper-connections y torre de visión dinámica |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 262.144 tokens por sesión; 8 slots concurrentes (2M tokens agrupados) |
| Tipos de cuantizacion | NVFP4 (4-bit); pack `.basalt` de un solo fichero |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack de un solo fichero, 46,2 GB, 18 secciones); modelo base en NVFP4 |
| Tamano del repo | 46,2 GB |
| VRAM estimada | 19 GiB en RTX 5090 |
| Motor de inferencia | Basalt (librería `basalt`) |
| Decodificacion especulativa | Sí, cabezal drafter DFlash 2 + MTP |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B-NVFP4 (fine-tune de Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un Mixture-of-Experts con 35B parámetros totales y 3B activos por token, que combina capas de atención híbrida con una tabla de embeddings n-gram por capa (Per-Layer Embedding), hyper-connections y una torre de visión dinámica. Sobre esta base, Blackfrost AI aplicó un fine-tune orientado a ciberseguridad y red-team, del que no se detallan en la información disponible el volumen de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El empaquetado de Zosma AI no modifica los pesos del fine-tune: los reempaqueta en un contenedor `.basalt` de un solo fichero con 18 secciones y añade un cabezal drafter DFlash 2 para decodificación especulativa, además de soporte de multi-token prediction (MTP). La innovación destacable es la compresión del checkpoint NVFP4 original, que según su model card requería vLLM o SGLang sobre dos a cuatro B300, en un pack que cabe en 19 GiB de VRAM de una RTX 5090 sin derrame a RAM del sistema.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort: "none"` en los benchmarks).
- Generación de código y salida estructurada (JSON y formatos afines), con throughput especialmente alto en salida estructurada (1.020 tok/s).
- Capacidades de visión gracias a la torre de visión dinámica heredada de Qwen4-35B-A3B.
- Especialización en ciberseguridad y red-team: análisis de seguridad, tareas ofensivas y defensivas.
- Decodificación especulativa con drafter DFlash 2 y multi-token prediction (MTP) para acelerar la inferencia.
- Soporte de contexto largo: 262.144 tokens por sesión y 8 slots concurrentes.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de seguridad y triaje de alertas: el modelo puede procesar informes extensos y logs de seguridad dentro de su ventana de 262K tokens, resumiendo y clasificando incidentes en una sola pasada sin truncar el contexto.
- Red-team asistido: generación de escenarios de ataque, payloads de prueba y análisis de superficies de exposición, aprovechando su fine-tune específico en ciberseguridad ofensiva.
- Revisión de código orientada a seguridad: con 636 tok/s en decodificación de código, es adecuado para integrarse en pipelines de CI/CD que auditen repositorios en busca de vulnerabilidades.
- Generación de salida estructurada a alta velocidad: con 1.020 tok/s en modo estructurado, encaja en pipelines que produzcan JSON u otros formatos parseables de forma masiva, como enriquecimiento de datos o informes automáticos.
- Asistente conversacional de dominio técnico: con 437 tok/s en chat y 8 slots concurrentes, puede atender varias conversaciones simultáneas de analistas de seguridad.
- Procesamiento de documentos largos con visión: la torre de visión permite extraer información de capturas, diagramas de red o documentos escaneados dentro de flujos de análisis de seguridad.
- Despliegue en estación de trabajo con GPU de consumo: al caber en 19 GiB de VRAM de una RTX 5090, permite ejecutar un modelo de 35B especializado en local sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Rendimiento de decodificación medido por el servidor (`tg=… t/s`), tres ejecuciones por clase de prompt, `reasoning_effort: "none"`, respuestas de 600 tokens y servidor recién arrancado:

| Configuración | Prosa (tok/s) | Estructurado (tok/s) | Código (tok/s) | Chat (tok/s) | 8 concurrentes agregado (tok/s) |
|---|---|---|---|---|---|
| 1× RTX 5090 32 GB | 397 | 1.020 | 636 | 437 | 938 |
| 3 GPU (5090 + 2× 5060 Ti, MTP) | 196 | 324 | 257 | 208 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19 GiB para el pack NVFP4 completo en una RTX 5090, sin derrame a RAM del sistema.
- GPU recomendada: RTX 5090 (32 GB) para el mejor rendimiento medido; también funciona en configuración multi-GPU con una 5090 y dos 5060 Ti (con MTP), a costa de menor throughput.
- Cabe en GPU de consumo: sí, en RTX 5090. El tamaño del pack (46,2 GB) excede la VRAM de la mayoría de GPU de consumo, por lo que la 5090 es la opción validada en la model card.
- Opciones de despliegue: motor Basalt (librería `basalt`), que es el único motor soportado para este pack. El checkpoint NVFP4 original requería vLLM o SGLang sobre B300.
- Latencia y throughput: 397 tok/s en prosa, 1.020 tok/s en estructurado, 636 tok/s en código y 437 tok/s en chat en una RTX 5090; 938 tok/s agregados con 8 sesiones concurrentes de 262K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberZorro-35B-A3B-NVFP4 | 35B totales / 3B activos | 262.144 | 397-1.020 tok/s en RTX 5090 | Apache-2.0 | Pack `.basalt`, motor Basalt |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | NVFP4, requiere vLLM/SGLang sobre 2-4 B300 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Pesos originales |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; no hay soporte multilingüe documentado.
- Especialización: el fine-tune en ciberseguridad y red-team puede sesgar las respuestas hacia ese dominio y reducir el rendimiento en tareas generales.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual ni tasas de alucinación.
- Sesgos: no se dispone de información sobre sesgos conocidos del fine-tune ni de la base Qwen4-35B-A3B.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el fichero LICENSE enlazado en el repositorio del pack.
- Dependencia del motor: el pack solo se ejecuta con el motor Basalt; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Rendimiento validado en una única configuración de hardware (RTX 5090); el rendimiento en otras GPU no está documentado.
- El modelo base es un fine-tune de terceros sobre Qwen4-35B-A3B; los caveats de la base original aplican igualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4
- Repositorio del pack Basalt: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt
- Modelo base (Cyber-Frost-35B-NVFP4): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base original (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Licencia: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt/blob/main/LICENSE
