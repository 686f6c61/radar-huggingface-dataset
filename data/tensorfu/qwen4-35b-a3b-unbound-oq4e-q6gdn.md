# TensorFu/Qwen4-35B-A3B-Unbound-oQ4e-Q6GDN

## Resumen

Qwen4-35B-A3B-Unbound-oQ4e-Q6GDN es una cuantización de precisión mixta de tipo oQ4e-Q6GDN-A16 realizada por TensorFu sobre el checkpoint nokeepai/Qwen4-35B-A3B-Unbound v1.3, que a su vez es un derivado sin censura del modelo Qwen/Qwen4-35B-A3B, refinado con DPO on-policy. El modelo original emplea una arquitectura híbrida MoE con Gated DeltaNet, atención completa y Hyper-Connection, con 35B parámetros totales y aproximadamente 3B activos por token (según la nomenclatura A3B del nombre). Esta versión cuantizada está diseñada específicamente para Apple Silicon con 48 GB o más de memoria unificada y para agentes de código con contextos superiores a 500K tokens.

La relevancia de este checkpoint radica en su estrategia de cuantización no uniforme: en lugar de aplicar 4 bits de forma homogénea (que según el autor degrada la perplejidad un 14,25%), se realiza una ablación de sensibilidad en siete vías sobre la arquitectura híbrida y se asignan precisiones diferenciadas (Q4_g64 para los expertos enrutados, Q6_g64 para las proyecciones principales de Gated DeltaNet, Q8_g64 para capas sensibles y BF16 para el encoder de visión). El resultado son 4,923 bits por peso efectivos en el checkpoint completo de 56,8B parámetros lógicos, con 34,97 GB en disco y 19,27 GB de pesos activos en GPU.

El modelo conserva la pila multimodal completa (encoder de visión de 893 MB en BF16), la cabeza MTP para decodificación especulativa y una tabla PLE de n-gramas de 20B parámetros con offload a SSD. Está publicado bajo licencia Apache-2.0 y requiere ejecución de código remoto para el tokenizador y el procesador multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet, atención completa y Hyper-Connection |
| Parametros totales | 56,823B lógicos en el checkpoint cuantizado (35B en la nomenclatura del modelo base) |
| Parametros activos | Aproximadamente 3B por token (designación A3B); 256 expertos enrutados más shared expert |
| Longitud de contexto | Superior a 500K tokens (probado a 506,8K en Apple M4 Pro 48 GB) |
| Tipos de cuantizacion | oQ4e-Q6GDN-A16 mixta: Q4_g64 (expertos MoE), Q6_g64 (GDN principal y lm_head), Q8_g64 (hyper_connection, self_attn, shared_expert, GDN a/b, embed/ple/mtp), Q4_g32 (tabla PLE), BF16 (visión y normas); 4,923 bits/peso efectivos |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 3.260 tensores, alineación de 16 bytes, verificados con SHA256); librería MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención completa y conexiones Hyper-Connection. La componente MoE consta de 256 expertos enrutados más un shared expert siempre activo, distribuidos en 41 capas, con una cabeza MTP (multi-token prediction) para decodificación especulativa. El checkpoint incluye además un encoder de visión de 0,447B parámetros y una tabla de embeddings PLE de n-gramas de 20,48B parámetros.

El proceso de cuantización de TensorFu se basa en una ablación de sensibilidad de siete vías sobre esta arquitectura híbrida, con un imatrix adaptativo de 1.024×512 para MoE y refinamiento Hessian MACaQ. Se cubrieron 31.476 de 31.488 expertos activos (99,962%) y se refinaron 722 tensores sin descartar ninguno, con una reducción del error Hessian del 8,7%. El modelo upstream nokeepai/Qwen4-35B-A3B-Unbound v1.3 incorpora DPO on-policy ligero orientado a uso de herramientas, código y pureza lingüística, y restaura la cabeza de salida de v1.0 sobre el cuerpo de v1.2 para eliminar filtraciones de caracteres cirílicos.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas en inglés, chino y otros idiomas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de visión preservado en BF16.
- Soporte de tool calling y function calling, reforzado mediante DPO on-policy en el modelo upstream.
- Razonamiento multi-paso y uso como agente autónomo con contextos superiores a 500K tokens.
- Decodificación especulativa mediante la cabeza MTP (Lightning MTP).
- Modo sin censura: no incorpora capa de rechazo, heredado del checkpoint Unbound.
- Capacidades multilingües con especial énfasis en inglés y chino.
- Ejecución nativa en oMLX, mlx-vlm y el motor mometal sobre Apple Silicon.

## Casos de uso

- Agentes de código con contexto masivo: el modelo mantiene 506,8K tokens de contexto con 0,16 s de TTFT en Apple M4 Pro 48 GB, lo que permite cargar repositorios completos y mantener el estado de la conversación sin truncamiento.
- Asistencia de programación en local sobre Mac: con 19,27 GB de pesos activos en GPU y 282 tok/s en una tarea real de código de 19,5K tokens, es viable como copiloto en un equipo de 48 GB de memoria unificada.
- Automatización de tareas con tool calling: el refinamiento DPO del upstream mejora la fiabilidad en la invocación de funciones, adecuado para pipelines de agentes que consultan APIs o ejecutan comandos.
- Análisis de documentos e imágenes: el encoder de visión en BF16 permite extraer información de capturas, diagramas o PDFs renderizados combinados con texto largo.
- Investigación sin restricciones de contenido: al no incluir capa de rechazo, sirve para estudios sobre seguridad, sesgos o generación de contenido que los modelos alineados rechazan.
- Procesamiento por lotes en chino e inglés: el soporte multilingüe y la ventana larga lo hacen apto para resumen y extracción de información en corpus bilingües extensos.
- Despliegue con offload a SSD: la tabla PLE de 20B parámetros puede mapearse desde disco, reduciendo el uso de RAM a 22,17 GB y permitiendo ejecución en equipos de 32 GB.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput en código | 282 tok/s | Tarea real de 19,5K tokens, Apple M4 Pro 48 GB, motor mometal |
| Throughput en caliente | 108,9 tok/s | Contexto de 506,8K tokens, Apple M4 Pro 48 GB |
| TTFT | 0,16 s | Contexto de 506,8K tokens |
| Perplejidad (ablación) | +14,25% con 4 bits uniforme | 2.048 tokens evaluados, código, prosa y matemáticas |
| Perplejidad (ablación) | +0,0916 con GDN Q4_g64 | Top-1 del 92,87%, variante rechazada |
| Cobertura de expertos | 99,962% | 31.476 de 31.488 expertos activos |
| Reducción de error Hessian | 8,7% | 722 tensores refinados, 0 descartados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 34,97 GB para el checkpoint completo en RAM; 22,17 GB con offload de la tabla PLE a SSD; 19,27 GB de pesos activos en GPU con mmap en mometal.
- GPU recomendadas: Apple Silicon con 48 GB o más de memoria unificada (probado en M4 Pro 48 GB). No se documenta soporte para GPU NVIDIA en esta ficha.
- GPU de consumo: cabe en equipos Apple con 48 GB; con offload de PLE podría ajustarse a 32 GB, aunque no se confirma en la información disponible.
- Opciones de despliegue: oMLX, mlx-vlm y el fork mometal. Requiere trust_remote_code=True por los ficheros tokenization_qwen4.py, processing_qwen4.py y encoding_qwen4.py.
- Latencia y throughput: 282 tok/s en código de 19,5K tokens; 108,9 tok/s en caliente y 0,16 s de TTFT a 506,8K tokens en M4 Pro 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| TensorFu/Qwen4-35B-A3B-Unbound-oQ4e-Q6GDN | 56,823B lógicos (A3B) | >500K | oQ4e-Q6GDN-A16 mixta | Apache-2.0 | Apple Silicon (MLX) |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 35B (A3B) | no disponible | BF16 | Apache-2.0 | Multiplataforma |
| Qwen/Qwen4-35B-A3B | 35B (A3B) | no disponible | BF16 | Apache-2.0 | Multiplataforma |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: no incorpora capa de rechazo, por lo que puede generar contenido inapropiado o dañino sin filtro.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad factual.
- Requiere trust_remote_code=True, lo que implica ejecutar código Python del repositorio; conviene auditar los ficheros antes de cargarlo.
- Diseñado y probado exclusivamente para Apple Silicon; no hay evidencia de funcionamiento en CUDA u otras plataformas.
- El contexto superior a 500K se validó en un hardware concreto (M4 Pro 48 GB); el rendimiento puede degradarse en equipos con menos memoria.
- La cuantización mixta introduce pérdidas de precisión no cuantificadas en benchmarks estándar; solo se reportan métricas de perplejidad de la ablación.
- Licencia Apache-2.0 permite uso comercial, pero el modelo upstream Unbound podría arrastrar obligaciones adicionales no detalladas.
- Soporte lingüístico declarado limitado a inglés, chino y multilingüe sin lista exhaustiva; la calidad en otras lenguas no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFu/Qwen4-35B-A3B-Unbound-oQ4e-Q6GDN
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
