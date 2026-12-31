# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer de mezcla de expertos (MoE) con 30.000 millones de parámetros totales y 3.000 millones activos por token. Lo publica Xylolabs, no NVIDIA, y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-lm, con un tamaño de repositorio de 15,2 GB.

El modelo base de NVIDIA está orientado a programación agéntica y fue post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 mediante Cascade RL y destilación on-policy multidominio (MOPD), con cerca de un millón de entornos y tareas de ingeniería de software, uso de terminal, front-end, ciberseguridad y creación 3D. NVIDIA reporta un 75,7 en SWE Verified para el modelo completo, una cifra competitiva con modelos de 30B-35B actuales.

Es relevante ahora porque permite ejecutar localmente en ordenadores Apple un MoE de 30B con calidad de codificación agéntica reduciendo el peso a 15,2 GB frente a los 33,38 GB de la variante de 8 bits. La contrapartida es una pérdida de precisión medible: KL media de 0,1063 y 85,76 % de acuerdo Top-1 respecto a la referencia BF16, degradación que conviene evaluar antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), arquitectura `nemotron_h` |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) aproximadamente |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (este repositorio); el autor publica además variantes de 4, 6 y 8 bits; `group_size=64` |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | safetensors en formato MLX (repositorio de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 30B con 3B de parámetros activos por token, construido sobre la arquitectura `nemotron_h` de NVIDIA. La cuantización de Xylolabs aplica cuantización de pesos a 3 bits en formato MLX con `group_size=64`, realizada a partir de la revisión `69f8b672dd15` del modelo de NVIDIA. El autor declara haber evaluado la fidelidad frente a la referencia en PyTorch BF16 en los splits Wiki, Chat y Held-out, comparando además con ocho builds MLX de la comunidad.

El post-entrenamiento del modelo base combina Cascade RL con destilación on-policy multidominio (MOPD), partiendo de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (el mismo punto de partida que Cascade 2). El entrenamiento se centra en programación agéntica: NVIDIA declara haber escalado a casi un millón de entornos y tareas repartidos entre ingeniería de software, uso de terminal, programación de front-end, ciberseguridad y creación 3D.

## Capacidades

- Generación de texto y conversación multirrośtulo, con pipeline declarado `text-generation`.
- Programación agéntica: edición de código en repositorios, tareas de ingeniería de software y uso de terminal, según los benchmarks declarados por NVIDIA.
- Programación front-end y creación 3D, dominios incluidos explícitamente en el entrenamiento del modelo base.
- Ciberseguridad, también presente en el dataset de entrenamiento declarado.
- Razonamiento científico (GPQA-Diamond aparece en la comparativa publicada por NVIDIA).
- Capacidades multilingües: no disponibles como dato explícito, aunque el modelo base declara un benchmark SWE Multilingual (67,2 para el modelo completo en la tabla de NVIDIA).
- Tool calling / function calling y soporte de agentes: no disponible como especificación explícita en la información proporcionada.
- Modo de razonamiento (`think`): no disponible.

## Casos de uso

- Asistente de código local en Apple Silicon: ejecutable con `mlx_lm.generate` en macOS; el MoE con 3B activos mantiene un coste de inferencia propio de un modelo de 3B aunque el repositorio ocupe 15,2 GB.
- Automatización de tareas de ingeniería de software en entornos aislados: el modelo base reporta 75,7 en SWE Verified, por lo que es candidato para agentes que resuelven issue y generan parches en entornos de pruebas.
- Soporte de terminal y scripting: el modelo base se entrenó sobre entornos de terminal; se usaría para traducir instrucciones en lenguaje natural a comandos de shell y secuencias de depuración.
- Generación de código front-end en prototipado: al cubrir el entrenamiento el dominio de front-end, puede generar componentes y estructuras de interfaz en flujos de trabajo acelerados.
- Análisis de seguridad asistido: el entrenamiento declara el dominio de ciberseguridad, aplicable a revisión de código y explicación de vulnerabilidades en contextos internos.
- Despliegue en entornos con memoria limitada: para equipos Apple con 16-24 GB de memoria unificada, la variante de 3 bits (15,2 GB) es la única de las publicadas por Xylolabs que deja margen para la caché KV y el sistema.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de KL media y acuerdo Top-1, útil para decidir entre 3, 4, 6 y 8 bits según requisitos de fidelidad y memoria.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente a la referencia BF16 (datos del autor de la cuantización):

| Variante | Tamaño (GB) | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 15,20 | 0,1063 | 85,76 % |
| Xylolabs MLX 4-bit | 17,76 | 0,0531 | 89,83 % |
| Xylolabs MLX 6-bit | 26,18 | 0,0196 | 93,90 % |
| Xylolabs MLX 8-bit | 33,38 | 0,0119 | 95,23 % |

Rendimiento del modelo base según NVIDIA (modelo completo; solo se dispone de dos filas completas en la información proporcionada):

| Benchmark | Nemotron-Labs-Cascade-3-30B-A3B | Qwen3.6 35B-A3B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) |
|---|---:|---:|---:|---:|
| SWE Verified | 75,7 | 73,4 | 76,0 | 79,2 |
| SWE Multilingual | no disponible en el extracto | 67,2 | 66,9 | 73,7 |

Las columnas Qwen3.8 27B y Qwen4 35B-A3B aparecen sin valores en el extracto disponible. NVIDIA indica además que publica resultados en ocho benchmarks de codificación agéntica y GPQA-Diamond, pero las cifras restantes no están en la información proporcionada. No hay resultados de MMLU, HumanEval ni GSM8K en el material disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,2 GB solo de pesos en 3 bits; con caché KV y overhead, se recomienda al menos 20-24 GB de memoria unificada. No se especifica la longitud de contexto que cabría en ese margen.
- Plataformas: formato MLX, orientado a Apple Silicon (serie M). No es ejecutable directamente en GPU NVIDIA sin conversión.
- GPU consumer: no aplica en el sentido habitual; en equipos Apple, los modelos con 24 GB o más (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) son los candidatos razonables. Con 16 GB el margen es muy ajustado.
- Despliegue: `mlx-lm` (biblioteca declarada). No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Comparativa de memoria: frente a los 33,38 GB de la variante de 8 bits, esta versión reduce el espacio de pesos un 54 %, a costa de perder más de 9 puntos de acuerdo Top-1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base NVIDIA) | 30B totales, 3B activos | no disponible | OpenMDW 1.1 | Hugging Face | SWE Verified 75,7 |
| Xylolabs MLX 3-bit (esta ficha) | 30B totales, 3B activos | no disponible | OpenMDW 1.1 | Hugging Face, MLX | Top-1 85,76 % / KL 0,1063 frente a BF16 |
| Qwen3.6 35B-A3B | 35B totales, 3B activos | no disponible | no disponible | no disponible | SWE Verified 73,4; SWE Multilingual 67,2 |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | SWE Verified 76,0; SWE Multilingual 66,9 |
| Inkling2 Mini 26B-A5B (loop) | 26B totales, 5B activos | no disponible | no disponible | no disponible | SWE Verified 79,2; SWE Multilingual 73,7 |

En la tabla de NVIDIA, Inkling2 Mini 26B-A5B supera a Cascade-3 en SWE Verified (79,2 frente a 75,7), seguido de Muse Glimmer-30B (76,0). Cascade-3 queda por delante de Qwen3.6 35B-A3B (73,4). La licencia y la disponibilidad de los modelos comparados no están en la información proporcionada.

## Limitaciones y advertencias

- Degradación cuantitativa: la cuantización a 3 bits implica una KL media de 0,1063 y solo un 85,76 % de acuerdo Top-1 con la referencia BF16; en tareas muy sensibles a la precisión conviene usar 4 bits o más.
- Las métricas de SWE Verified y SWE Multilingual corresponden al modelo base completo, no a esta cuantización; no se ha publicado el rendimiento del build de 3 bits en dichos benchmarks.
- Plataforma: el formato MLX restringe el despliegue a Apple Silicon; no está integrado en vLLM, TGI ni llama.cpp.
- Licencia OpenMDW 1.1: conviene revisar sus condiciones (se distribuye como `license: other`), que no son las de una licencia permisiva estándar tipo Apache 2.0 o MIT.
- Idioma: no se declaran los idiomas soportados; el soporte multilingüe está orientado a código (SWE Multilingual), no necesariamente a calidad en texto general.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto no declarada, lo que impide planificar memoria y cargas de trabajo de contexto largo.
- Repositorio con 265 descargas y 0 likes: comunidad y validación externa muy reducidas en el momento de la consulta; el código requiere `custom_code` (no es un checkpoint estándar de mlx-lm sin configuración específica).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Base de entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
