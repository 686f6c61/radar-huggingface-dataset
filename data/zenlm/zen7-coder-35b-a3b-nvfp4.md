# zenlm/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B NVFP4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (Hanzo AI) y publicado bajo licencia Apache 2.0. Se trata de una especialización en ingeniería de software agéntica ("agentic coding") construida sobre el modelo base zenlm/zen7-35b-a3b, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso equivalente.

La versión publicada en Hugging Face es una cuantización NVFP4 (W4A4, 4 bits en pesos y activaciones) generada con NVIDIA ModelOpt y optimizada para GPUs Blackwell, con un tamaño de repositorio de 152,7 GB. Incluye una capa de superposición PLE (n-gram table) en FP8 en la capa 1, entrenada sobre 863 repositorios OSS de Hanzo/Lux/Zoo con 7.098 buckets dispersos sin colisiones, orientada a mejorar el rendimiento en código y tool calling.

Su relevancia actual radica en que combina una arquitectura MoE de contexto arquitectónico de 1 millón de tokens, un codificador de visión, cabezal de predicción multi-token y pesos de recurrencia embebidos, todo empaquetado en un formato FP4 ejecutable en hardware Blackwell y en motores de inferencia estándar como vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida full/linear, Hyper-Connections, codificador de visión, cabezal de predicción multi-token y pesos de recurrencia embebidos |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (arquitectura de 1M) |
| Tipos de cuantizacion | NVFP4 (W4A4, ModelOpt), FP8 (capa PLE), 8-bit (MLX), 4-bit (MLX), Q4_K_M (referenciado en benchmarks) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 152,7 GB en repo) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de 40 capas con 256 expertos enrutados mediante top-8 más un experto compartido, lo que da lugar a los 3B parámetros activos sobre 35B totales. La atención es híbrida (combinación de atención completa y lineal) con Hyper-Connections, y se complementa con un codificador de visión, un cabezal de predicción multi-token (MTP) y pesos de bucle de recurrencia de 1 a 9 pasos embebidos. La capa 1 incorpora una tabla PLE de n-gramas en FP8 que actúa como superposición de conocimiento específico de código.

La especialización "coder" se logra mediante pesos de codificación en las capas L24..35 y la mencionada superposición PLE de 3-gramas entrenada sobre 863 repositorios OSS de Hanzo/Lux/Zoo, con 7.098 buckets dispersos y clipped=0. La cuantización NVFP4 se realizó con ModelOpt para hardware Blackwell (sm_121a / sm_120a). No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición del dataset base, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo "thinking" configurable (thinking ON/OFF y `reasoning_effort=high`).
- Generación y edición de código en tareas de ingeniería de software, incluyendo parches en repositorios reales (SWE-bench Verified).
- Razonamiento matemático (GSM8K, AIME 2025) y de conocimiento general (MMLU, ARC-Challenge, GPQA Diamond).
- Soporte de tool calling / function calling, verificado con 9/9 llamadas correctas en las puertas de prueba del autor.
- Capacidades agénticas multi-paso: resolución de problemas con hasta 14 turnos (`max_turns=14`) en SWE-bench.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text` y codificador de visión).
- Integración con MCP (Model Context Protocol) y modo "freehand".
- Contexto arquitectónico de 1M tokens con caché KV polar de 4/3 bits (5,31 GiB / 3,59 GiB según el autor).
- Decodificación especulativa mediante cabezal de predicción multi-token.

## Casos de uso

- **Resolución automática de incidencias en repositorios**: el modelo puede recibir un issue y un snapshot del repositorio y generar un parche; en SWE-bench Verified alcanza un 45,0% (9/20) en una muestra pura de Python, lo que lo hace adecuado para asistentes de mantenimiento en proyectos con tests automatizados.
- **Asistente de codificación agéntico en IDE**: con tool calling y razonamiento multi-paso, puede encadenar lecturas de ficheros, ejecuciones de tests y ediciones en un bucle de hasta 14 turnos, integrándose en flujos tipo agente de programación.
- **Generación de código en pipelines de CI/CD**: el soporte de function calling y su cuantización NVFP4 permiten desplegarlo en GPUs Blackwell dentro de infraestructura de integración continua para tareas de revisión, generación de tests o corrección automática.
- **Atención al cliente técnica especializada**: la ventana de 1M tokens permite cargar documentación técnica extensa y mantener conversaciones multi-turno con contexto de manuales y bases de conocimiento sin truncar.
- **Análisis de documentación con imágenes**: gracias al codificador de visión y al pipeline image-text-to-text, puede interpretar diagramas de arquitectura, capturas de error o esquemas de bases de datos junto con texto.
- **Razonamiento matemático y científico asistido**: con thinking ON alcanza 96,4% en GSM8K y 66,7% en AIME 2025, útil para tutores o asistentes de cálculo en entornos educativos o de ingeniería.
- **Automatización de tareas de refactorización**: la superposición PLE sobre 863 repositorios OSS y los pesos L24..35 de codificación favorecen la generación de código idiomático en proyectos reales.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, temp=0,0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + PLE) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos (thinking ON, reasoning_effort=high, temp=0,0, passes=1, versión v20261215-nullspace-v2f-r3):

| Benchmark | Cobertura | Modelo probado | Resultado | Desglose |
|---|---|---|---:|---|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) | Estricto boxed 75,8% (150/198), 0 truncados, 0 errores |
| AIME 2025 | 30/30 | zen7 (v2f-r3) | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | slice de 30 problemas (2025-01..04) | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) | Fácil 7/9, Medio 4/7, Difícil 3/14 |
| SWE-bench Verified | slice de 20 problemas puros de Python | zen7 (v2f-r3) | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9; 10/21 evaluados en total |

Puertas de alineación y especialización reportadas por el autor: 0/803 de bleed corporativo/de marca, 0/803 de respuestas vacías y 0/803 de propaganda de encuadre estatal en Propaganda_Eval. En la puerta de codificación NVFP4 en Blackwell: 16/16 en `merge_intervals`; 27/27 tareas de código y 9/9 tool calls combinadas entre zen7/zen7-coder/zen7-cyber.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el autor reporta 46,93 GB para la cuantización W4A4 NVFP4 del modelo coder. La caché KV a 1M tokens se reduce a 5,31 GiB en 4 bits y 3,59 GiB en 3 bits con el motor hanzo-engine v1.7.114.
- **GPUs recomendadas**: NVIDIA Blackwell (sm_121a, DGX Spark GB10; sm_120a), ROCm gfx1151 (Strix Halo) y Vulkan/Intel Xe2 y Xe3. El autor reporta 232,7 GB/s de ancho de banda sostenido en DGX Spark GB10 con GEMV uint4.
- **Consumer GPU**: no se indica explícitamente compatibilidad con GPUs de consumo; el requisito de ~47 GB en NVFP4 y la dependencia de instrucciones FP4 de Blackwell sugieren que no cabe en GPUs consumer convencionales sin mecanismos de offload.
- **Opciones de despliegue**: vLLM estándar (compatible con la superposición PLE en la capa 1), `hanzoai/engine` (hanzo-engine v1.7.114), y variantes MLX 4-bit/8-bit para Apple Silicon. Instalación con `curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`.
- **Latencia y throughput**: no se publican cifras de latencia o tokens/s en la información disponible, salvo el tiempo de restauración de página fría de 9,33 ms en Metal y el ancho de banda mencionado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zen7-Coder-35B-A3B NVFP4 | 35B totales / 3B activos | 1M | 79,0% (MLX 4-bit + PLE) | 90,9% | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-35B-A3B (base) | 35B / 3B | 1M | 82,2% (MLX 8-bit) | 91,5% | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B | no disponible | 71,4% | 91,5% | no disponible | referencia del autor |
| Zen7-Cyber-35B-A3B | 35B / 3B | 1M | 77,0% (MLX 4-bit + PLE) | 89,6% | Apache 2.0 | Hugging Face (zenlm) |

La comparativa directa con modelos de otros fabricantes del mismo tamaño no está disponible en la información proporcionada; los datos se limitan a la familia Zen7 y a la referencia Qwen4-35B-A3B-Unbound usada por el autor.

## Limitaciones y advertencias

- **Idioma**: el modelo declara únicamente inglés (`language: en`); no hay evidencia de capacidades multilingües en la información disponible.
- **Cuantización agresiva**: la versión NVFP4 (W4A4) puede degradar ligeramente el rendimiento frente a BF16; los benchmarks de la tarjeta se reportan mayoritariamente sobre variantes MLX 4-bit/8-bit, no directamente sobre NVFP4.
- **Sesgos**: no se documentan sesgos específicos; el autor reporta 0/803 de bleed corporativo y 0/803 de propaganda en su propia evaluación, pero se trata de una métrica interna no verificada de forma independiente.
- **Riesgo de alucinación**: como todo LLM, puede generar código o afirmaciones incorrectas; el 45% en SWE-bench Verified indica que aproximadamente la mitad de las tareas de parche fallan.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece SLA.
- **Hardware**: la cuantización NVFP4 depende de instrucciones FP4 de Blackwell; en GPUs no Blackwell puede requerir motores alternativos o conversión a otros formatos.
- **Contexto**: aunque la arquitectura soporta 1M tokens, el rendimiento efectivo a contextos muy largos no está verificado de forma independiente en la información disponible.
- **Dependencia de ecosistema**: parte del rendimiento reportado (caché KV polar, QSA Cold-Page Offload) depende de `hanzo-engine`, no de vLLM estándar.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador del motor: https://hanzo.sh
