# Xylolabs/Nanbeige4.3-3B-MLX-6bit

## Resumen

Nanbeige4.3-3B-MLX-6bit es una cuantización en 6 bits del modelo Nanbeige4.3-3B, publicada por Xylolabs en formato MLX para su uso con la librería `mlx-lm` en Apple Silicon. El modelo base, desarrollado por Nanbeige, es un modelo agéntico compacto de 3.000 millones de parámetros (sin contar embeddings) construido sobre Nanbeige4.2-3B con una arquitectura Looped Transformer, orientado a programación, uso de herramientas, tareas de oficina, investigación profunda y razonamiento.

La relevancia de esta publicación reside en que traslada ese modelo a un formato y cuantización que reducen el tamaño del repositorio a 3,4 GB, lo que permite ejecutarlo en equipos con GPU integrada de Apple (memoria unificada) sin necesidad de GPUs dedicadas de gran capacidad. Xylolabs aplica cuantización con OBS (procedimiento de cuantización basado en reconstrucción) y publica métricas de degradación frente a BF16 para que el usuario pueda calcular el compromiso entre calidad y tamaño.

El modelo base fue entrenado combinando destilación on-policy (OPD) desde Nanbeige4.3-33B, ajuste supervisado y posterior refinamiento por RL, con el objetivo de cerrar la brecha de capacidades entre un modelo de 3B y uno de 33B en tareas agénticas. La ficha recoge la información disponible de la model card y de la metadata de Hugging Face; los datos no publicados se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (según model card del modelo base) |
| Parametros totales | 3B no-embedding (según model card); recuento exacto no disponible |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX OBS); el autor ofrece también 8, 4 y 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 3,4 GB |
| Libreria | mlx |
| Modelo base | Nanbeige/Nanbeige4.3-3B (revision upstream 3c941ac5) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La publicación de Xylolabs es una cuantización del modelo base Nanbeige4.3-3B. Según la model card, el modelo base emplea una arquitectura Looped Transformer con 3B de parámetros no-embedding y se construye sobre Nanbeige4.2-3B. El proceso de entrenamiento del modelo base combina ajuste supervisado (SFT), destilación on-policy (OPD) desde Nanbeige4.3-33B y refinamiento por RL. La OPD empareja alineamiento denso a nivel de token con ponderación de recompensa a nivel de respuesta, y centra la curación de datos en turnos críticos, difíciles y propensos a error donde el profesor destaca y el estudiante aún falla. Además, el modelo soporta un modo Non-Thinking para flujos locales con baja latencia.

En cuanto a la cuantización, Xylolabs convierte los pesos a MLX y los cuantiza con OBS. La model card detalla la degradación frente a BF16 medida en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) sobre WikiText-2, chat y texto reservado.

## Capacidades

- Generación de texto, razonamiento y programación en un modelo de escala 3B.
- Uso de herramientas y function calling orientado a flujos agénticos.
- Ejecución de agentes y razonamiento multi-paso según la model card del modelo base.
- Modo Non-Thinking para respuestas rápidas en flujos locales.
- Capacidades de oficina profesional e investigación profunda según la model card del modelo base.
- Capacidades multilingües: no disponible (idiomas no listados en la metadata).
- Capacidad de visión y audio: no disponibles.

## Casos de uso

- Ejecución local en macOS sobre Apple Silicon: gracias a la cuantización MLX de 6 bits y un repositorio de 3,4 GB, el modelo puede cargarse con `mlx-lm` en equipos con memoria unificada moderada, sin GPU dedicada, usando `mlx_lm.generate` o `mlx_lm.server`.
- Asistentes de programación en local: el modelo soporta tool calling y puede integrarse en agentes de edición de código que llaman a herramientas del sistema, manteniendo los datos en la máquina del desarrollador.
- Automatización de tareas de oficina: la model card del modelo base destaca trabajo de oficina profesional y agentes; se usaría como motor para flujos que redactan, resumen y ejecutan plantillas de tareas administrativas.
- Investigación profunda con herramientas de búsqueda: el modelo base está orientado a deep research y uso de herramientas, por lo que puede orquestar búsquedas y resúmenes en pipelines locales.
- Prototipado de agentes con presupuesto de memoria reducido: ideal para pruebas de pipelines agénticos en portátiles antes de escalar a modelos mayores, al ocupar solo 3,4 GB de pesos.
- Clasificación y transformación de texto con baja latencia: el modo Non-Thinking permite respuestas rápidas en tareas de transformación de texto donde no se requiere razonamiento extendido.
- Integración en aplicaciones de escritorio para macOS: el formato MLX y la librería `mlx-lm` facilitan empaquetar inferencia en apps nativas de Apple.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 |
| MLX 3-bit | 2,36 GB | 0,299767 | 78,58% | 0,166858 | 83,90% | 0,289334 | 78,40% | 0,251986 |

La versión 6-bit analizada presenta una Mean KL de 0,023394 y una coincidencia top-1 media en torno al 94-96 %. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 3,39 GB en 6 bits; se debe añadir memoria para el contexto KV, no cuantificada en la información disponible.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (el formato es MLX); la model card reporta que la evaluación se realizó en NVIDIA H200 con MLX CUDA.
- GPU de consumo: por tamaño, cabe en GPUs de consumo con al menos ~6-8 GB libres, aunque el formato MLX está orientado a Apple Silicon y MLX CUDA; no se detallan GPUs específicas.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, servidor MLX); el autor publica además versiones GGUF (compatible con llama.cpp/Ollama) y NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion/Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---:|---|---|---|
| Xylolabs Nanbeige4.3-3B-MLX-6bit | 3B (no-embedding) | 6-bit MLX/safetensors | 3,39 GB | no disponible | Apache-2.0 | Objeto de esta ficha |
| Xylolabs Nanbeige4.3-3B-MLX-8bit | 3B | 8-bit MLX | 4,40 GB | no disponible | Apache-2.0 | Mayor fidelidad (Mean KL 0,005864) |
| Xylolabs Nanbeige4.3-3B-MLX-4bit | 3B | 4-bit MLX | 2,49 GB | no disponible | Apache-2.0 | Menor tamaño, mayor degradación (Mean KL 0,162959) |
| Nanbeige4.3-3B (base) | 3B | BF16 | no disponible | no disponible | Apache-2.0 | Modelo original sin cuantizar |

La model card del modelo base afirma que Nanbeige4.3-3B supera a las líneas base de ≤4B y lidera de forma general frente a modelos de 9B-15B, pero no se aportan números de benchmarks de tareas en la información disponible, por lo que no se comparan cifras concretas.

## Limitaciones y advertencias

- La cuantización 6-bit introduce degradación medible: Mean KL de 0,023394 y top-1 de ~94-96 % frente a BF16; para tareas sensibles a la precisión puede ser preferible la versión 8-bit.
- No se han publicado en la información disponible los idiomas soportados; no se puede garantizar el rendimiento multilingüe.
- La longitud de contexto no está disponible, lo que limita planificar usos con conversaciones largas.
- Riesgo de alucinación inherente a modelos de escala 3B; el modelo base fue entrenado con RL y destilación, pero no se documentan tasas de alucinación.
- Licencia Apache-2.0 del modelo base y de la cuantización: permite uso comercial, con las atribuciones correspondientes (revisar LICENSE y NOTICE del repositorio).
- El formato MLX está orientado a Apple Silicon y MLX CUDA; para despliegues en GPU NVIDIA genéricas conviene revisar las versiones GGUF o NVFP4 del autor.
- La metadata de Hugging Face indica que el recuento de parámetros del repo no está verificado; el dato de 3B proviene de la model card del modelo base.
- El modelo base está construido sobre Nanbeige4.2-3B; los sesgos heredados de ese modelo no están documentados en la información disponible.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo base anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Cuantización 3-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit
- Versión GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Versión NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub Nanbeige: https://github.com/Nanbeige/
- Twitter/X Nanbeige: https://x.com/nanbeige
- Discord Nanbeige: https://discord.gg/H6pNjbt8Ad
- Documentación de benchmarks en el repo: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit/blob/main/accuracy-by-size.csv
