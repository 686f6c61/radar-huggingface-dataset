# scasella91/Qwen4-35B-A3B-GT-VQ4D

## Resumen

Qwen4-35B-A3B-GT-VQ4D es una cuantización extrema del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos), publicada por el usuario scasella91. El objetivo es reducir el peso en disco del modelo base a 15,143 GiB manteniendo una fidelidad cercana al modelo original, mediante una política de cuantización propia (GT-VQ4D) que combina un núcleo compartido de 10,076 GiB y un módulo PLE (probablemente embeddings posicionales o de capa, "PLE") cuantizado a VQ8 de 5,067 GiB.

La relevancia de esta ficha radica en que propone una alternativa de muy bajo peso para ejecutar un modelo MoE de 35B en Apple Silicon (MLX) y GPU NVIDIA (CUDA), con evaluaciones propias frente a cuantizaciones GGUF de Unsloth. El autor reporta 169/200 en una suite bloqueada y una KL de teacher de 0,200617 nats/token, inferior a la de `unsloth_ud_iq1_s` (0,235583) con 4,67 GiB menos de disco.

La información disponible proviene únicamente de la model card y los metadatos de Hugging Face; no hay datos sobre el modelo base Qwen4-35B-A3B fuera de lo que cita el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; arquitectura exacta del base no disponible |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GT-VQ4D con PLE VQ8 (núcleo 10,076 GiB + PLE 5,067 GiB); ablación iq4_g32 no incluida en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (54 shards del núcleo + `ple_ngram/ple_l1.bin`); compatible con MLX Apple Silicon y CUDA/PyTorch según tags |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un modelo MoE con 35B parámetros totales y 3B activos. La model card no detalla la arquitectura interna del base (número de capas, dimensión, número de expertos, mecanismo de atención) ni los datos de entrenamiento originales. Lo que sí se describe es el proceso de cuantización propio del autor: una política GT-VQ4D que separa el modelo en un núcleo compartido de 54 shards (10,076 GiB) y un módulo PLE cuantizado a VQ8 (5,067 GiB), con un total de 15,143 GiB en disco.

El autor menciona una recalibración sobre 128 secuencias balanceadas de 512 tokens con Fisher de 16 secuencias, que mejoró la KL multidominio de 0,226925 a 0,183836 (-19,0%) en la ablación con PLE iq4_g32, a costa de empeorar la KL en WikiText-2 de 0,314979 a 0,373039 (+18,4%). También se reporta que el modo "thinking" es experimental y que las evaluaciones presentadas se hicieron con thinking desactivado. No se especifica si hubo RLHF, DPO ni datos de entrenamiento adicionales en el fine-tune respecto al base.

## Capacidades

- Generación de texto conversacional y de dominio general (prosa, código, matemáticas, chat), según las categorías evaluadas por el autor.
- Soporte de tool calling: el autor reporta 34/40 en tool calling estricto y 40/40 en tool calls embebidas en la suite bloqueada.
- Razonamiento multi-paso y modo "thinking" experimental (etiquetas think), desactivado en las evaluaciones reportadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan capacidades de visión, audio ni multimodalidad; el release se describe como "text-only".
- Compatible con MLX (Apple Silicon) y con CUDA/PyTorch según los tags del repositorio.

## Casos de uso

- Ejecución local en Mac con Apple Silicon: el formato MLX y el tamaño de 15,143 GiB permiten cargar el modelo en equipos con 32-64 GB de memoria unificada, algo inviable con cuantizaciones de mayor peso como `unsloth_ud_q2_k_xl` (25,781 GiB) o `unsloth_ud_iq4_xs` (29,836 GiB).
- Asistentes conversacionales con tool calling: el modelo reporta 40/40 en tool calls embebidas y 34/40 en tool calling estricto, lo que lo hace adecuado para agentes que necesitan invocar funciones en producción con un presupuesto de memoria reducido.
- Generación de código en pipelines de CI/CD: la categoría de código obtiene KL de 0,0893 en la evaluación ciega, la mejor de las categorías evaluadas, lo que sugiere buen comportamiento en tareas de programación.
- Prototipado de agentes multi-paso en estaciones de trabajo sin GPU dedicada: al caber en memoria unificada de Apple Silicon, permite desarrollar y depurar agentes localmente antes de desplegar en clúster.
- Evaluación comparativa de cuantizaciones: el repositorio incluye tablas de KL y resultados bloqueados frente a GGUF de Unsloth, útil para investigadores que quieran reproducir o comparar políticas de cuantización.
- Despliegue en entornos con restricciones de almacenamiento: 15,143 GiB totales frente a 19,811-29,836 GiB de las alternativas GGUF evaluadas, relevante en contenedores o dispositivos con disco limitado.
- Fine-tuning ligero o adaptación con LoRA sobre el núcleo cuantizado: no hay datos que confirmen compatibilidad, pero el formato MLX y la licencia Apache 2.0 lo permiten técnicamente.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados: una suite bloqueada de 200 tareas y una evaluación de KL de teacher sobre 64 secuencias multidominio de 512 tokens (32.768 posiciones, vocabulario completo de 248.320).

Suite bloqueada (strict /200, non-tool /160, tool estricto /40, tool embebido /40):

| Modelo | Strict /200 | Non-tool /160 | Tool estricto /40 | Tool embebido /40 | Truncados | Embebido total /200 |
|---|---:|---:|---:|---:|---:|---:|
| GT-VQ4D_vq8 (publicado) | 169 | 135 | 34 | 40 | 0 | 175 |
| GT-VQ4D | 168 | 132 | 36 | 38 | 2 | 170 |
| unsloth_ud_iq1_s | 159 | 129 | 30 | 40 | 0 | 169 |
| unsloth_ud_iq1_m | 161 | 132 | 29 | 40 | 0 | 172 |
| unsloth_ud_iq2_xxs | 156 | 126 | 30 | 40 | 0 | 166 |
| unsloth_ud_q2_k_xl | 159 | 129 | 30 | 40 | 0 | 169 |
| unsloth_ud_iq4_xs | 129 | 127 | 2 | 35 | 5 | 162 |
| bf16_teacher_gguf | 136 | 126 | 10 | 32 | 8 | 158 |

KL de teacher ciega (64 secuencias, nats/posición, menor es mejor):

| Modelo | Disco GiB | KL ciega | Prosa | Código | Matemáticas | Chat |
|---|---:|---:|---:|---:|---:|---:|
| GT-VQ4D_v8_multidomain_vq8 | 15,143 | 0,200617 | 0,2240 | 0,0893 | 0,1764 | 0,3128 |
| unsloth_ud_iq1_s | 19,811 | 0,235583 | 0,2493 | 0,0895 | 0,1535 | 0,4500 |
| unsloth_ud_iq1_m | 20,811 | 0,195530 | 0,1984 | 0,0747 | 0,1200 | 0,3889 |
| unsloth_ud_iq2_xxs | 21,790 | 0,157272 | 0,1560 | 0,0570 | 0,0991 | 0,3170 |
| unsloth_ud_q2_k_xl | 25,781 | 0,078427 | 0,0732 | 0,0275 | 0,0492 | 0,1638 |
| unsloth_ud_iq4_xs | 29,836 | 0,050104 | 0,0420 | 0,0177 | 0,0278 | 0,1129 |

El autor advierte que las evaluaciones de GT-VQ4D se ejecutaron en Apple M4 Pro (MLX Metal) y las de Unsloth GGUF en llama.cpp sobre Colab T4 CUDA, por lo que las comparaciones entre familias no son estrictamente equivalentes. En una repetición previa de Mac frente a GPU, Apple Silicon obtuvo 163/200 frente a 161/200 en GPU (McNemar p = 0,804).

## Requisitos de hardware

- VRAM/memoria estimada: 15,143 GiB en disco (10,076 GiB de núcleo + 5,067 GiB de PLE). La memoria de trabajo real dependerá del contexto y del backend, pero el autor indica que el modelo está pensado para Apple Silicon y CUDA.
- GPU recomendadas: no se especifican modelos concretos. Las evaluaciones se hicieron en Apple M4 Pro (MLX Metal) y en Colab T4 CUDA (para los baselines GGUF).
- Compatibilidad con GPU de consumo: el tamaño de 15,143 GiB sugiere que puede caber en GPUs con 24 GB o más (RTX 3090/4090) y en Mac con 32 GB o más de memoria unificada, aunque no hay confirmación explícita del autor.
- Opciones de despliegue: MLX (Apple Silicon) y CUDA/PyTorch según los tags; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disco GiB | KL ciega | Strict /200 |
|---|---|---:|---|---:|---:|---:|
| GT-VQ4D_vq8 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | 15,143 | 0,200617 | 169 |
| unsloth_ud_iq1_s (Qwen4-35B-A3B) | 35B / 3B | no disponible | Apache 2.0 | 19,811 | 0,235583 | 159 |
| unsloth_ud_iq1_m (Qwen4-35B-A3B) | 35B / 3B | no disponible | Apache 2.0 | 20,811 | 0,195530 | 161 |
| unsloth_ud_iq2_xxs (Qwen4-35B-A3B) | 35B / 3B | no disponible | Apache 2.0 | 21,790 | 0,157272 | 156 |
| unsloth_ud_q2_k_xl (Qwen4-35B-A3B) | 35B / 3B | no disponible | Apache 2.0 | 25,781 | 0,078427 | 159 |
| unsloth_ud_iq4_xs (Qwen4-35B-A3B) | 35B / 3B | no disponible | Apache 2.0 | 29,836 | 0,050104 | 129 |

El modelo se posiciona como la opción de menor peso del conjunto evaluado, con mejor KL que `unsloth_ud_iq1_s` y mejor puntuación estricta que todas las alternativas GGUF, aunque con peor KL que `unsloth_ud_iq1_m`, `iq2_xxs`, `q2_k_xl` e `iq4_xs` a cambio de entre 5,67 y 14,69 GiB menos de disco.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no evaluado explícitamente; el autor reporta KL de teacher y tareas de la suite bloqueada, pero no métricas de factualidad.
- El modo "thinking" es experimental y las evaluaciones se hicieron con thinking desactivado; su comportamiento en producción con thinking activo no está validado.
- Las comparativas entre GT-VQ4D y los GGUF de Unsloth mezclan entornos de ejecución (Apple M4 Pro MLX frente a Colab T4 CUDA), por lo que las diferencias pueden incluir efecto de backend además de efecto de cuantización.
- La recalibración multidominio mejoró la KL multidominio pero empeoró la KL en WikiText-2 (+18,4%), lo que indica un posible sesgo hacia los dominios de calibración.
- Licencia Apache 2.0 permite uso comercial, pero no hay información sobre restricciones adicionales del modelo base Qwen4-35B-A3B.
- El repositorio no incluye la ablación iq4_g32 ni el PLE correspondiente; solo se distribuye la configuración VQ8 de 15,143 GiB.
- No hay información sobre idiomas soportados, longitud de contexto ni requisitos de hardware verificados por terceros.
- El modelo tiene 83 descargas y 0 likes en el momento de la ficha; no hay validación independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/scasella91/Qwen4-35B-A3B-GT-VQ4D
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
