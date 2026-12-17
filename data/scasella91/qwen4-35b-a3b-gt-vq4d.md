# scasella91/Qwen4-35B-A3B-GT-VQ4D

## Resumen

Qwen4-35B-A3B-GT-VQ4D es una cuantización de tipo vectorial (VQ4D) del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La publica el usuario scasella91 bajo licencia Apache 2.0 y está orientada exclusivamente a Apple Silicon mediante la librería MLX.

El modelo resuelve un problema concreto: comprimir un MoE de 35B a un tamaño de disco de 15,143 GiB (10,076 GiB de núcleo compartido más 5,067 GiB de PLE en formato mmap VQ8) manteniendo una fidelidad de destilación competitiva frente a cuantizaciones GGUF de Unsloth de mayor tamaño (19,811 GiB en IQ1_S y 20,811 GiB en IQ1_M). Según la model card, obtiene 169/200 estricto en la suite bloqueada y una KL de destilación de 0,200617 nats por token en un benchmark ciego de 64 secuencias multidominio.

Es relevante para desarrolladores que ejecutan modelos MoE grandes en portátiles y equipos de sobremesa con memoria unificada de Apple (M4 Pro y superiores), donde el presupuesto de disco y RAM es la restricción principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4D (cuantización vectorial de 4 dimensiones) con PLE VQ8; el repositorio incluye 54 shards de núcleo y un binario PLE (`ple_ngram/ple_l1.bin`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (54 shards de núcleo + binario PLE mmap VQ8) |
| Tamano en disco | 15,143 GiB (10,076 GiB núcleo + 5,067 GiB PLE) |
| Libreria | MLX (Apple Silicon) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantización posterior al entrenamiento (PTQ) del Qwen4-35B-A3B, un MoE de 35B de parámetros totales con 3B activos. La técnica propuesta es GT-VQ4D: cuantización vectorial sobre los pesos del núcleo (10,076 GiB) con un esquema separado de PLE (probablemente positional/embedding layer, aunque la model card no lo desarrolla) almacenado en un binario mmap de 5,067 GiB en formato VQ8. El total de 15,143 GiB se reparte en 54 shards de núcleo y un único fichero PLE.

La calibración se realizó sobre 128×512 secuencias balanceadas multidominio con Fisher de 16 secuencias. Según la model card, esta recalibración mejoró la KL ciega multidominio de 0,226925 a 0,183836 nats (-19,0%) en la ablación con PLE `iq4_g32`, a costa de empeorar la KL en WikiText-2 de 0,314979 a 0,373039 (+18,4%). No se documenta ningún proceso de RLHF, DPO ni fine-tuning adicional: es una cuantización directa del modelo base.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`).
- Razonamiento y matemáticas: la model card reporta KL específica por dominio con valores de 0,1764 en matemáticas y 0,0893 en código en el benchmark ciego.
- Generación de código: el dominio de código obtiene la KL más baja del benchmark (0,0893 nats/token), lo que indica que la cuantización preserva bien las distribuciones de código.
- Tool calling / function calling: la suite bloqueada incluye 40 tareas de herramientas, con 34/40 estricto y 40/40 en llamadas embebidas, sin truncamientos.
- Modo thinking experimental: la model card indica que el modo thinking es experimental y que las evaluaciones reportadas se hicieron con thinking desactivado.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado en el repositorio).
- Capacidades de visión y audio: no disponibles; el release se declara explícitamente text-only.

## Casos de uso

- Asistente de código local en Mac: el dominio de código obtiene la KL más baja (0,0893 nats/token) y el modelo cabe en 15,143 GiB de disco, lo que permite ejecutarlo en un MacBook Pro con M4 Pro y 24-32 GB de memoria unificada sin depender de la nube.
- Atención al cliente multi-turno en local: el modelo soporta conversación y tool calling (40/40 llamadas embebidas en la suite bloqueada), por lo que puede integrarse en un chatbot con acceso a funciones internas (consultas de pedidos, estado de tickets) sin salida a internet.
- Automatización de tareas con agentes: las 34/40 tareas de herramientas estrictas y 0 truncamientos indican que el modelo puede encadenar llamadas a funciones en pipelines de automatización de escritorio o scripts de productividad en Apple Silicon.
- Generación asistida de documentación técnica: con la KL de prosa en 0,2240 nats/token, el modelo es adecuado para redactar documentación, resúmenes y changelogs en un flujo local de CI en macOS.
- Prototipado de investigación en cuantización: el repositorio publica tablas detalladas de KL por dominio y ablaciones (VQ8 frente a `iq4_g32`), lo que lo convierte en un caso de estudio reproducible para investigadores que comparan esquemas de cuantización vectorial frente a GGUF.
- Evaluación de modelos MoE en hardware de consumo: al ocupar 15,143 GiB frente a los 19,811-21,790 GiB de las alternativas GGUF de Unsloth, permite ejecutar un MoE de 35B en equipos Apple con menos disco y memoria, útil para pruebas de regresión de prompts y benchmarks internos.

## Benchmarks y rendimiento

Suite bloqueada (evaluación estricta sobre 200 tareas; GT-VQ4D y GT-VQ4D_vq8 en Apple M4 Pro con MLX Metal; baselines Unsloth GGUF en llama.cpp sobre Colab T4 CUDA):

| Modelo | Estricto /200 | No-tool /160 | Tool estricto /40 | Tool embebido /40 | Truncados | Total embebido /200 |
|---|---:|---:|---:|---:|---:|---:|
| GT-VQ4D_vq8 (publicado) | 169 | 135 | 34 | 40 | 0 | 175 |
| GT-VQ4D | 168 | 132 | 36 | 38 | 2 | 170 |
| unsloth_ud_iq1_s | 159 | 129 | 30 | 40 | 0 | 169 |
| unsloth_ud_iq1_m | 161 | 132 | 29 | 40 | 0 | 172 |
| unsloth_ud_iq2_xxs | 156 | 126 | 30 | 40 | 0 | 166 |
| unsloth_ud_q2_k_xl | 159 | 129 | 30 | 40 | 0 | 169 |
| unsloth_ud_iq4_xs | 129 | 127 | 2 | 35 | 5 | 162 |
| bf16_teacher_gguf | 136 | 126 | 10 | 32 | 8 | 158 |

Benchmark ciego de KL de destilación (64 secuencias × 512 posiciones, vocabulario completo de 248.320 tokens, 32.768 posiciones; 16 de prosa, 16 de código, 16 de matemáticas, 16 de chat):

| Modelo | Núcleo GiB | PLE GiB | Disco GiB | KL ciega | Prosa | Código | Matemáticas | Chat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GT-VQ4D_v8_multidomain_vq8 (publicado) | 10,076 | 5,067 | 15,143 | 0,200617 | 0,2240 | 0,0893 | 0,1764 | 0,3128 |
| unsloth_ud_iq1_s | 9,082 | 10,729 | 19,811 | 0,235583 | 0,2493 | 0,0895 | 0,1535 | 0,4500 |
| unsloth_ud_iq1_m | 10,082 | 10,729 | 20,811 | 0,195530 | 0,1984 | 0,0747 | 0,1200 | 0,3889 |
| unsloth_ud_iq2_xxs | 11,061 | 10,729 | 21,790 | 0,157272 | 0,1560 | 0,0570 | 0,0991 | 0,3170 |
| unsloth_ud_q2_k_xl | 15,052 | 10,729 | 25,781 | 0,078427 | 0,0732 | 0,0275 | 0,0492 | 0,1638 |
| unsloth_ud_iq4_xs | 19,107 | 10,729 | 29,836 | 0,050104 | 0,0420 | 0,0177 | 0,0278 | 0,1129 |

Pruebas pareadas de Monte Carlo (200.000 sorteos, seed 0, dos colas, sin ajuste) frente a unsloth_ud_iq1_m: la versión publicada VQ8 obtiene una ventaja media de KL de -0,005088 nats con IC 95% [-0,02125, +0,01107], 23/64 victorias y p = 0,547292, es decir, sin diferencia estadísticamente significativa. La variante `iq4_g32` multidominio sí supera a iq1_m con +0,011693 nats de ventaja (IC 95% [+0,00035, +0,02304], 27/64, p = 0,0472048), aunque con un tamaño en disco de 20,805 GiB.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 15,143 GiB en disco (10,076 GiB de núcleo más 5,067 GiB de PLE mmap). Con overhead de contexto y KV cache, se recomienda un mínimo de 24 GB de memoria unificada en Apple Silicon; 32 GB ofrece margen cómodo.
- GPU recomendadas: Apple M4 Pro (entorno de evaluación reportado por el autor) y superiores (M4 Max, M3 Max, M2 Ultra). No está pensado para GPUs NVIDIA/AMD, ya que la librería es MLX.
- ¿Cabe en GPU de consumo? No en el sentido tradicional: MLX es específico de Apple Silicon. En equipos Apple con 24 GB o más de memoria unificada sí es ejecutable.
- Opciones de despliegue: MLX (librería nativa), `mlx-lm` para carga y generación, y servidores compatibles con MLX. No se proporcionan pesos GGUF ni safetensors en este repositorio, por lo que vLLM, llama.cpp, Ollama y TGI no son aplicables directamente.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica que las evaluaciones se ejecutaron en Apple M4 Pro con MLX Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Disco GiB | KL ciega | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| GT-VQ4D_vq8 (este) | 35B MoE (3B activos) | 15,143 | 0,200617 | Apache 2.0 | MLX, Apple Silicon |
| unsloth_ud_iq1_s | 35B MoE (3B activos) | 19,811 | 0,235583 | Apache 2.0 (heredada) | GGUF, llama.cpp |
| unsloth_ud_iq1_m | 35B MoE (3B activos) | 20,811 | 0,195530 | Apache 2.0 (heredada) | GGUF, llama.cpp |
| unsloth_ud_iq2_xxs | 35B MoE (3B activos) | 21,790 | 0,157272 | Apache 2.0 (heredada) | GGUF, llama.cpp |
| unsloth_ud_q2_k_xl | 35B MoE (3B activos) | 25,781 | 0,078427 | Apache 2.0 (heredada) | GGUF, llama.cpp |

La ventaja de GT-VQ4D es el tamaño en disco (4,67 GiB menor que iq1_s) manteniendo una KL ligeramente inferior a iq1_s y estadísticamente equivalente a iq1_m. La desventaja es que las alternativas de mayor tamaño (q2_k_xl, iq4_xs) obtienen KL sustancialmente mejores (0,078427 y 0,050104) si el presupuesto de disco lo permite.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al ser una cuantización del Qwen4-35B-A3B, hereda los sesgos del modelo base.
- Riesgo de alucinación: no cuantificado en la información proporcionada. La KL de 0,200617 nats/token indica una fidelidad razonable pero no perfecta respecto al profesor en formato BF16.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están informados en el repositorio. El release es text-only, sin visión ni audio.
- Modo thinking experimental: el autor advierte explícitamente de que el modo thinking es experimental y que las evaluaciones se hicieron con thinking desactivado; no hay garantías de comportamiento en ese modo.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de producción.
- Caveat de entorno: las evaluaciones se hicieron en Apple M4 Pro con MLX Metal mientras los baselines GGUF se midieron en llama.cpp sobre Colab T4 CUDA. El propio autor reconoce que los entornos difieren y que la comparación no es perfectamente controlada; una repetición previa de v5 dio 163/200 en Apple Silicon frente a 161/200 en GPU (McNemar p = 0,804).
- El repositorio no incluye los pesos en GGUF ni safetensors: si el despliegue objetivo no es Apple Silicon, este release no es directamente utilizable.
- Descargas y likes a cero en el momento de la consulta: no hay evidencia de comunidad ni de validación independiente más allá de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scasella91/Qwen4-35B-A3B-GT-VQ4D
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería MLX: https://github.com/ml-explore/mlx
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios adicionales) en la información proporcionada.
