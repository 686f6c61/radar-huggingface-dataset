# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. Está especializado en capacidades de programación agéntica (agentic coding), construido sobre el modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y entrenado mediante Cascade RL y destilación on-policy multidominio (MOPD).

La versión aquí documentada, Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit, es una cuantización de 3 bits realizada por Xylolabs para la librería MLX de Apple, orientada a ejecución en hardware Apple Silicon. El repositorio ocupa 15,2 GB y se distribuye bajo la licencia OpenMDW 1.1. Su relevancia radica en ofrecer un modelo MoE de 30B con solo 3B activos en un formato cuantizado de bajo peso, pensado para entornos locales con memoria unificada, manteniendo una tasa de acuerdo top-1 del 85,76 % frente a la referencia BF16 en PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo nemotron_h |
| Parámetros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits (MLX, group_size=64) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mixture-of-Experts de tipo nemotron_h, con 30B parámetros totales y 3B activos. Deriva del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo utilizado por Nemotron-Cascade 2. El entrenamiento posterior combina Cascade RL con destilación on-policy multidominio (MOPD), y se escalaron entornos y datos de programación agéntica hasta cerca de un millón de entornos y tareas que cubren ingeniería de software (SWE), uso de terminal, desarrollo front-end, ciberseguridad y creación 3D.

La versión documentada es una cuantización de 3 bits generada por Xylolabs con group_size=64, evaluada frente a la referencia BF16 en PyTorch sobre los splits Wiki, Chat y Held-out. El repositorio incluye comparativas frente a ocho builds MLX de la comunidad en BENCHMARKS.md y accuracy-by-size.csv.

## Capacidades
- Generación de texto conversacional y de propósito general.
- Programación agéntica: resolución de tareas de ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D.
- Razonamiento multi-paso orientado a agentes, según el enfoque de entrenamiento (Cascade RL y MOPD).
- Capacidad de ejecución local en Apple Silicon mediante la librería MLX (mlx-lm).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Asistencia en programación local en macOS: el modelo puede ejecutarse con mlx-lm en equipos Apple Silicon para generar funciones, resolver dudas de código y refactorizar, aprovechando su cuantización de 3 bits (15,2 GB) para caber en memoria unificada de gama alta.
- Agentes de ingeniería de software (SWE): integrado en flujos que resuelven incidencias de repositorio, ya que fue entrenado con cerca de un millón de entornos y tareas de SWE.
- Automatización de tareas de terminal: el modelo está entrenado para uso de terminal, por lo que puede emplearse en agentes que ejecutan comandos y verifican resultados en entornos controlados.
- Desarrollo front-end asistido: generación y modificación de componentes web dentro de pipelines de desarrollo, apoyándose en el entrenamiento específico en front-end coding.
- Análisis y asistencia en ciberseguridad: apoyo en tareas de auditoría y análisis dentro de entornos de laboratorio, dado el dominio de ciberseguridad incluido en el entrenamiento.
- Generación de contenido 3D asistida: apoyo en la creación y manipulación de escenas o activos 3D, uno de los dominios cubiertos por el entrenamiento.
- Evaluación comparativa de cuantizaciones: uso del repositorio como referencia para medir el impacto de la cuantización de 3 bits frente a las versiones de 4, 6 y 8 bits del mismo modelo.

## Benchmarks y rendimiento
La model card incluye comparativas de cuantización del propio modelo (no benchmarks de tareas estándar como MMLU o HumanEval) y una tabla de resultados de la versión original frente a modelos competidores, que aparece truncada en la información disponible.

| Repo | Tamaño (GB) | Mean KL | Top-1 | ans7 |
|---|---:|---:|---:|:---:|
| MLX-3bit (este repo) | 15,20 | 0,1063 | 85,76 % | 7/7 |
| MLX-4bit | 17,76 | 0,0531 | 89,83 % | 7/7 |
| MLX-6bit | 26,18 | 0,0196 | 93,90 % | 7/7 |
| MLX-8bit | 33,38 | 0,0119 | 95,23 % | 7/7 |

La tabla de benchmarks de la versión original (agentic coding y GPQA-Diamond frente a Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B y Qwen4 35B-A3B) está incompleta en la información proporcionada, por lo que no se reproducen sus valores.

## Requisitos de hardware
- VRAM/memoria estimada: el repositorio ocupa 15,2 GB, por lo que la inferencia requiere al menos esa cantidad de memoria más el espacio para el contexto y el estado de ejecución.
- Hardware objetivo: Apple Silicon con memoria unificada (la librería es MLX); GPU NVIDIA no es el objetivo principal de este formato.
- Cabe en equipos Apple Silicon de gama alta con 32 GB o más de memoria unificada; en configuraciones de 16 GB el margen es muy ajustado.
- Opciones de despliegue: mlx-lm (mlx_lm.generate), con guía en el Model Zoo de Xylolabs. vLLM, llama.cpp, Ollama o TGI no están indicados para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (original NVIDIA) | 30B | 3B | no disponible | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit (este) | 30B | 3B | no disponible | OpenMDW 1.1 | Hugging Face, MLX |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit | 30B | 3B | no disponible | OpenMDW 1.1 | Hugging Face, MLX |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit | 30B | 3B | no disponible | OpenMDW 1.1 | Hugging Face, MLX |

La model card menciona comparaciones con Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B y Qwen4 35B-A3B en benchmarks de agentic coding y GPQA-Diamond, pero los valores concretos no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- La cuantización de 3 bits introduce pérdida de precisión medible: Mean KL de 0,1063 y acuerdo top-1 del 85,76 % frente a la referencia BF16, inferior a las versiones de 4, 6 y 8 bits.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- La longitud de contexto no está disponible, lo que limita la planificación de casos de uso con ventanas largas.
- Los idiomas soportados no están disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplica el caveat habitual en modelos generativos.
- Licencia OpenMDW 1.1: es necesario revisar sus términos antes de uso comercial en producción.
- El formato MLX está orientado a Apple Silicon; no es directamente desplegable en stacks basados en CUDA sin conversión.
- El repositorio tiene pocas descargas (154) y cero likes, lo que indica una validación comunitaria limitada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
