# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un Mixture-of-Experts (MoE) de 30.000 millones de parámetros con 3.000 millones activos. La publica el usuario Xylolabs (no NVIDIA) a partir de la revisión `69f8b672dd15` del modelo base, y está orientada a ejecución en Apple Silicon mediante `mlx-lm`.

El modelo original de NVIDIA está especializado en *agentic coding*: entornos de software engineering, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D. Se entrenó a partir de `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` con Cascade RL y destilación on-policy multi-dominio (MOPD), lo que lo hace relevante para tareas de agente dentro de hardware de consumo.

Para este repositorio concreto, la relevancia práctica es el almacenamiento: ocupa 17,76 GB en disco frente a decenas de GB del BF16 original, con una pérdida media de 0,0531 KL y un 89,83 % de acuerdo top-1 frente a la referencia, lo que permite cargarlo en Macs con memoria unificada razonable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tipo `nemotron_h`) |
| Parametros totales | 30B (nombre del modelo; recuento oficial no disponible en el repo) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (este repo); existen versiones 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`license_name: openmdw-1.1`) |
| Formato de pesos | MLX safetensors (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 30B totales con 3B activos por token, identificado en los tags como `nemotron_h` (implementación MoE de NVIDIA). NVIDIA lo obtuvo por *post-training* sobre `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`, el mismo checkpoint base que Nemotron-Cascade 2. El *post-training* combina Cascade RL y destilación on-policy multi-dominio (MOPD). Según la model card, se construyeron cerca de un millón de entornos y tareas repartidos entre ingeniería de software, uso de terminal, front-end, ciberseguridad y creación 3D.

La cuantización de Xylolabs se hizo con `group_size=64` sobre la revisión `69f8b672dd15`. Se evaluó contra la referencia PyTorch BF16 en los conjuntos Wiki, Chat y Held-out, y se comparó con ocho builds MLX de la comunidad (documentado en `BENCHMARKS.md` y `accuracy-by-size.csv`). El repositorio pesa 17,76 GB.

## Capacidades

- Generación de texto conversacional y de código, con soporte marcado en el pipeline como `text-generation`.
- *Agentic coding*: la model card reporta entornos de ingeniería de software, terminal, front-end, ciberseguridad y creación 3D.
- Razonamiento en tareas de agente multi-paso (entorno de entrenamiento con casi un millón de entornos y tareas).
- Capacidades multi-dominio entrenadas con RL y destilación on-policy; no se detallan tool calling, function calling ni modos de pensamiento explícito en la información disponible.
- Ejecución local en Apple Silicon mediante `mlx-lm` (el README incluye un ejemplo de quickstart).

## Casos de uso

- Asistente de programación local en Mac: se ejecuta con `mlx_lm.generate` y una cuantización de 4 bits (17,76 GB), lo que permite trabajar con un MoE de 30B sin GPU dedicada.
- Automatización de tareas de terminal: el modelo se entrenó en entornos de uso de terminal, por lo que encaja en flujos de agentes que ejecutan comandos y editan archivos.
- Revisión y generación de código en pipelines locales: el nombre del modelo indica especialización en *agentic coding*; servir el 4-bit en MLX es viable en desarrollo y pruebas antes de escalar a GPU.
- Prototipado de flujos agenticos multi-paso en investigación: el entrenamiento con Cascade RL está pensado para tareas de agente con múltiples pasos.
- Tareas de ciberseguridad asistidas: la model card indica entornos de ciberseguridad como dominio de entrenamiento.
- Generación de código front-end en escritorio: el dominio front-end aparece entre los entornos de entrenamiento.
- Despliegue en dispositivos con memoria unificada: la familia de cuantizaciones (3, 4, 6 y 8 bits) permite elegir el equilibrio tamaño/calidad; el 4-bit es el intermedio con 0,0531 KL medio.

## Benchmarks y rendimiento

Datos de calidad de la cuantización (frente a la referencia BF16):

| Repo | Tamano (GB) | Mean KL | Top-1 | ans7 |
|---|---:|---:|---:|:---:|
| MLX-3bit | 15,20 | 0,1063 | 85,76 % | 7/7 |
| MLX-4bit (este) | 17,76 | 0,0531 | 89,83 % | 7/7 |
| MLX-6bit | 26,18 | 0,0196 | 93,90 % | 7/7 |
| MLX-8bit | 33,38 | 0,0119 | 95,23 % | 7/7 |

Datos de benchmarks del modelo base (la model card incluye una tabla parcial; solo está disponible una fila completa):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |

El resto de resultados de la tabla de la model card (por ejemplo GPQA-Diamond u otros benchmarks agenticos) no aparece en la información proporcionada.

## Requisitos de hardware

- Inferencia con la cuantización de 4 bits: aproximadamente 17,8 GB de pesos; se necesita memoria suficiente para pesos + KV cache, por lo que un Mac con 24 GB de memoria unificada es el mínimo práctico y 32 GB da margen.
- GPU Apple Silicon: formatos MLX, no disponibles para CUDA (A100, H100, RTX 4090 no aplican a este repo; para NVIDIA habría que usar el modelo base o un formato GGUF/vLLM).
- En GPU de consumo: no aplica a este formato; para el modelo base de 30B en BF16 no cabe en consumer GPU, pero cuantizaciones GGUF en llama.cpp sí podrían caber (no están en este repo).
- Opciones de despliegue: `mlx-lm` (documentado); vLLM, Ollama o TGI no están soportados por este formato MLX concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | no disponible | OpenMDW-1.1 | Hugging Face (nvidia) |
| Este repo (MLX-4bit) | 30B/3B, cuantizado | no disponible | OpenMDW-1.1 | Hugging Face (Xylolabs) |
| Qwen3.6 35B-A3B (comparado en card) | 35B/3B | no disponible | no disponible | SWE Verified 73,4 |
| Muse Glimmer-30B (comparado en card) | 30B | no disponible | no disponible | SWE Verified 76,0 |
| Inkling2 Mini 26B-A5B (loop) | 26B/5B | no disponible | no disponible | SWE Verified 79,2 |

## Limitaciones y advertencias

- Es una cuantización a 4 bits: la pérdida frente a BF16 es de 0,0531 KL y 89,83 % de acuerdo top-1; puede afectar a tareas sensibles a la precisión.
- La model card aclara que el recuento de parámetros del repo es "unverified" y no debe usarse para inferir tamaño de pesos ni VRAM; el tamaño real es el del repositorio (17,76 GB).
- El README está incompleto: la tabla de benchmarks del modelo base está truncada.
- Licencia OpenMDW-1.1: es necesario consultar sus términos antes de uso comercial; no es una licencia permisiva tipo MIT/Apache.
- Solo soporta ejecución en Apple Silicon (MLX); no hay versión GGUF ni compatibilidad con vLLM/llama.cpp en este repositorio.
- Idiomas soportados no disponibles; hay que validar en casos de producción.
- Contexto máximo no disponible.
- Riesgo de alucinación estándar en modelos de lenguaje no cuantificado en la información disponible; hay que evaluar en tareas concretas.

## Enlaces

- Repo Hugging Face (este): https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante 3 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colección Nemotron Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Nemotron Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
