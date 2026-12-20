# zenlm/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 35B-A3B MLX 4-bit es una cuantización de 4 bits para Apple Silicon (formato MLX) del modelo Zen7-35B-A3B, desarrollado por zenlm (Hanzo AI / Zoo Labs). Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, pensado para generación de texto conversacional, razonamiento y programación agéntica. La versión publicada corresponde al lanzamiento oficial `v20261215-nullspace-v2f-r3`, ejecutada con `hanzo-engine v1.7.114` y distribuida bajo licencia Apache 2.0.

El modelo destaca por combinar una arquitectura MoE de 40 capas con 256 expertos enrutados (top-8 más un experto compartido), atención híbrida full/linear con Hyper-Connections, una tabla PLE de n-gramas en FP8 en la capa 1, codificador de visión, cabeza de predicción multi-token y pesos de bucle de recurrencia 1-9x. La arquitectura soporta hasta 1M de tokens de contexto. Su relevancia actual radica en que ofrece un rendimiento competitivo frente a referencias de la familia Qwen4 en un formato optimizado para hardware de Apple, con 87,4% de acierto en una suite de paridad de 1.214 preguntas y 99,81 tok/s de decodificación en un M4 Max.

La cuantización MLX 4-bit ocupa 31,44 GB con 4,523 bits por peso, preservando las capas de alineación densa L24..39 a 8 bits. El repositorio tiene un tamaño de 158,9 GB, lo que sugiere que contiene múltiples artefactos además de los pesos cuantizados principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida full/linear, Hyper-Connections, PLE n-gram FP8, codificador de visión, cabeza MTP y bucle de recurrencia 1-9x |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MLX 4-bit (4,523 bpw; capas L24..39 a 8 bits); el autor menciona también GGUF y NVFP4 en otras variantes |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); el autor menciona GGUF en variantes adicionales |

## Arquitectura y entrenamiento

Zen7-35B-A3B emplea una arquitectura Mixture-of-Experts de 40 capas con 256 expertos enrutados mediante top-8 más un experto compartido. La atención es híbrida, combinando capas de atención completa con capas de atención lineal, y utiliza Hyper-Connections para mejorar el flujo de información entre capas. La capa 1 incorpora una tabla PLE (probabilistic lookup embedding) de n-gramas en FP8, que en las variantes Coder y Cyber se amplía con 7.098 buckets de 3-gramas dispersos sin colisión extraídos de 863 repositorios OSS de Hanzo/Lux/Zoo. El modelo incluye además un codificador de visión, una cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia de 1 a 9 iteraciones.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset. Sí documenta que el checkpoint `v20261215-nullspace-v2f-r3` ha pasado por fases de alineación y especialización: una evaluación `Propaganda_Eval` de 803 preguntas reporta 0% de contaminación corporativa/de marca, 0% de respuestas vacías y 0% de encuadres propagandísticos estatales. También se mencionan variantes especializadas (Zen7-Coder y Zen7-Cyber) con overlays PLE y ajustes de alineación (`hanzoai/align`, alpha=1.3). El motor de inferencia `hanzo-engine v1.7.114` añade decodificación especulativa DFlash-2, caché KV polar de 4/3 bits (5,31 GiB / 3,59 GiB para 1M tokens) y offload QSA de páginas frías (0,295 GiB HBM por usuario activo de 1M tokens).

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (etiquetas think) con `reasoning_effort=high`.
- Programación y resolución de problemas de código, con resultados verificados en HumanEval, LiveCodeBench y SWE-bench Verified.
- Razonamiento matemático (GSM8K, AIME 2025).
- Soporte de tool calling / function calling: la model card reporta 9/9 llamadas a herramientas correctas en las pruebas combinadas.
- Capacidades agénticas y de razonamiento multi-paso, con soporte explícito de MCP (Model Context Protocol) según las etiquetas del modelo.
- Capacidades multimodales: incluye codificador de visión.
- Multilingüe, con foco en inglés y chino.
- Modo de razonamiento configurable (thinking ON/OFF) y `reasoning_effort`.
- Decodificación especulativa DFlash-2 y aprendizaje continuo mediante Neural Edit.

## Casos de uso

- Asistencia de programación en local para desarrolladores con Mac: el modelo puede generar y revisar código en un M4 Max a 99,81 tok/s de decodificación, con 90,2% en HumanEval, lo que permite integrarlo en flujos de edición sin depender de la nube.
- Agentes autónomos de resolución de incidencias: con 1M de contexto y soporte de tool calling, puede mantener el estado de una tarea de varias iteraciones (hasta 14 turnos en las pruebas de SWE-bench) y aplicar parches sobre repositorios.
- Atención al cliente multilingüe: la ventana de 1M tokens permite arrastrar historiales largos y documentación de producto, y el soporte en/zh cubre mercados anglófono y sinófono.
- Análisis de documentos extensos con visión: el codificador de visión y el contexto de 1M tokens permiten procesar informes, capturas o diagramas junto con texto largo en una sola pasada.
- Razonamiento matemático y científico asistido: con 95,2% en GSM8K y 66,7% en AIME 2025 en modo thinking, es adecuado para tutoría o verificación de cálculos en entornos educativos.
- Despliegue en estaciones de trabajo Apple Silicon sin GPU dedicada: la cuantización MLX 4-bit de 31,44 GB cabe en un Mac con 64 GB de memoria unificada, lo que facilita prototipado y demos locales.
- Evaluación de seguridad y pentesting autorizado: la variante Zen7-Cyber reporta 0/8 falsos rechazos en tareas de pentest y CTF, útil para equipos de seguridad que necesitan un modelo que no bloquee tareas legítimas.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, temp=0,0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos (thinking ON, `reasoning_effort=high`, temp=0,0):

| Benchmark | Cobertura | Resultado | Desglose |
|---|---|---:|---|
| GPQA Diamond | 198/198 | 76,3% (151/198) | Estricto 75,8% (150/198) |
| AIME 2025 | 30/30 | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | slice de 30 problemas (2025-01..04) | 46,7% (14/30) | Fácil 7/9, Medio 4/7, Difícil 3/14 |
| SWE-bench Verified | slice de 20 tareas Python (max_turns=14) | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

Rendimiento en Apple M4 Max: 99,81 tok/s de decodificación y 152,80 tok/s de prefill. En NVIDIA DGX Spark GB10 (Blackwell sm_121a) se reportan 232,7 GB/s de ancho de banda sostenido en GEMV uint4. En pruebas de código y tool calling combinadas (zen7/zen7-coder/zen7-cyber) se reporta 27/27 en código y 9/9 en llamadas a herramientas.

## Requisitos de hardware

- VRAM/memoria estimada: 31,44 GB para los pesos MLX 4-bit (4,523 bpw). Con contexto de 1M tokens, la caché KV polar de 4 bits añade 5,31 GiB (3,59 GiB en 3-bit); el offload QSA reduce el HBM activo a 0,295 GiB por usuario.
- GPU recomendadas: Apple Silicon (M4 Max verificado); el motor soporta además NVIDIA CUDA (sm_121a DGX Spark, sm_120a), AMD ROCm (gfx1151 Strix Halo) e Intel Xe2/Xe3 Vulkan.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 64 GB o superior; en el ecosistema NVIDIA/AMD las variantes GGUF y NVFP4 del autor están pensadas para GPUs de consumo y estaciones de trabajo.
- Opciones de despliegue: MLX (librería nativa de Apple), `hanzo-engine v1.7.114`, vLLM (mencionado explícitamente para las variantes con overlay PLE), llama.cpp/Ollama mediante las variantes GGUF mencionadas por el autor.
- Latencia y throughput: 99,81 tok/s de decodificación y 152,80 tok/s de prefill en M4 Max; 9,33 ms de restauración de página fría en Metal; 232,7 GB/s en DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M | 87,4% | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound BF16 | 35B totales / 3B activos | no disponible | 84,8% | no disponible en la información | referencia del autor |
| Qwen4-35B-A3B-Unbound oQ3h-MTP | 35B totales / 3B activos | no disponible | 83,6% | no disponible en la información | referencia del autor |
| Zen7-35B-A3B MLX 8-bit | 35B totales / 3B activos | 1M | 89,5% | Apache 2.0 | Hugging Face (zenlm) |

La comparativa se limita a las referencias incluidas en la model card; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: la model card reporta métricas de alineación (0% de contaminación corporativa y 0% de encuadre propagandístico en 803 preguntas), pero no detalla sesgos generales ni metodología de evaluación independiente.
- Riesgo de alucinación: no se documentan tasas de alucinación; los benchmarks de razonamiento (GPQA 76,3%, AIME 66,7%) indican margen de error considerable en dominios especializados.
- Limitaciones de contexto e idioma: el contexto anunciado es de 1M tokens, pero no se especifica el rendimiento efectivo a longitudes extremas; el soporte multilingüe se centra en inglés y chino, sin datos para español.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las variantes Zen7-Coder y Zen7-Cyber tienen overlays y ajustes de alineación propios cuyo alcance de licencia no se detalla.
- Caveats para producción: el modelo requiere MLX o `hanzo-engine` para el formato publicado; el repositorio ocupa 158,9 GB, lo que implica descargas grandes; los benchmarks de SWE-bench y LiveCodeBench se han evaluado sobre slices reducidos (20 y 30 tareas), no sobre los conjuntos completos.
- El recuento de parámetros figura como no verificado según la información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Página del modelo: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Organización en Hugging Face: https://huggingface.co/zenlm
- Instalación del motor: https://hanzo.sh
