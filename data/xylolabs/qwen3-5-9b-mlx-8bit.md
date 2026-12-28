# Xylolabs/Qwen3.5-9B-MLX-8bit

## Resumen

Qwen3.5-9B-MLX-8bit es una cuantización en 8 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs en formato MLX (safetensors) para su uso con `mlx-lm` y `oMLX` en hardware Apple Silicon. El modelo base es un transformer denso de 9.000 millones de parámetros orientado a generación de texto y conversación, y esta versión cuantizada ocupa 9,80 GB en disco, lo que permite ejecutarlo en Macs con memoria unificada de gama alta (32 GB o más) sin perder prácticamente precisión respecto al BF16 de referencia.

El interés de esta ficha radica en que el autor publica métricas de degradación por cuantización (divergencia KL y acuerdo top-1 frente a BF16) para las variantes de 3, 4, 6 y 8 bits, lo que permite elegir el compromiso entre tamaño y fidelidad con datos objetivos. Además, el repositorio incluye un drafter MTP de 290 MB para decodificación especulativa en `oMLX`, y el modelo activa por defecto un modo de razonamiento (etiquetas think) que puede desactivarse mediante configuración de plantilla de chat.

La licencia Apache 2.0 del modelo base y de la conversión facilita su uso comercial, aunque el ecosistema MLX limita el despliegue a entornos Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B); pesos en formato MLX |
| Parámetros totales | 9B (según el nombre del modelo base; no verificado en la información disponible) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (esta versión); el autor publica también variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` de 290 MB para decodificación especulativa |
| Tamaño del repositorio | 9,80 GB |
| Librería | mlx-lm (>= 0.32.2) y oMLX (>= 0.8.6rc1 para MTP) |
| Modalidad | Solo texto |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B es un transformer denso de la familia Qwen3.5, orientado a generación de texto y conversación. Xylolabs ha convertido los pesos a MLX y los ha cuantizado a 8 bits, tarea que documenta en el fichero `NOTICE`. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica destacable de este repositorio es la inclusión de un drafter MTP (multi-token prediction) de 290 MB, con 29 tensores `language_model.mtp.*`, que habilita decodificación especulativa en `oMLX >= 0.8.6rc1` al activar `mtp_enabled = true`. El autor publica además métricas de fidelidad de la cuantización frente a BF16: para la variante de 8 bits, la divergencia KL en WikiText-2 es 0,000573 con un acuerdo top-1 del 99,05 %, en el conjunto de chat 0,000806 con 99,16 %, y en held-out 0,000343 con 98,65 %. Para comparar, la variante de 4 bits sube a 0,024386 de KL y baja al 92,22 % de top-1, y la de 3 bits a 0,062546 y 88,67 %.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Decodificación especulativa mediante el drafter MTP incluido, con aceleración en `oMLX`.
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible, pero esperables en la familia Qwen3.5 (no confirmado).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor sugiere usar agentes de código para el arranque, pero no describe capacidades agénticas del modelo.
- Multilingüismo: no disponible.
- Visión y audio: no; el repositorio es explícitamente solo texto.

## Casos de uso

- Asistente local en Mac: ejecutar `mlx_lm.chat` con el modelo en un Mac con 32 GB o más de memoria unificada para conversaciones privadas sin salida a la nube, aprovechando que el 8 bits conserva el 99 % de acuerdo top-1 con BF16.
- Generación de código en editor local: integrar el modelo vía `mlx-lm` en un flujo de autocompletado o chat de código sobre Apple Silicon, con latencia reducida gracias al drafter MTP en `oMLX`.
- Razonamiento con modo think para análisis técnico: usar la plantilla de chat por defecto para tareas que se benefician de cadena de pensamiento (depuración, explicación de algoritmos) y desactivarlo para respuestas directas de baja latencia.
- Evaluación de cuantizaciones: emplear las métricas KL y top-1 publicadas por el autor para decidir entre las variantes de 3, 4, 6 y 8 bits según la memoria disponible y la tolerancia a degradación.
- Prototipado de pipelines de texto en investigación: servir el modelo con `omlx serve --model-dir` para exponer una API local compatible con clientes de chat y comparar resultados frente a otros modelos en el mismo portátil.
- Despliegue en portátiles Apple para demos offline: al ocupar 9,80 GB en disco y caber en memoria unificada de 24-32 GB, es adecuado para demostraciones sin conexión en conferencias o entornos con restricciones de red.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 9,80 GB | 0,000573 | 99,05 % | 0,000806 | 99,16 % | 0,000343 | 98,65 % |
| MLX 6-bit | 7,566 GB | 0,003068 | 97,27 % | no disponible | no disponible | 0,002201 | 97,57 % |
| MLX 4-bit | 5,990 GB | 0,024386 | 92,22 % | 0,017237 | 92,84 % | 0,027930 | 92,30 % |
| MLX 3-bit | 4,980 GB | 0,062546 | 88,67 % | 0,047200 | 90,75 % | 0,082314 | 87,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos de 8 bits ocupan 9,80 GB; para inferencia con caché KV y overhead del runtime se recomienda al menos 16 GB de memoria unificada, y 24-32 GB para contexto largo o ejecución cómoda.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No es compatible con CUDA ni con GPUs NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en Macs con memoria unificada de 16 GB o superior; en GPUs NVIDIA no aplica porque MLX solo corre en Apple Silicon.
- Opciones de despliegue: `mlx-lm` (>= 0.32.2) para generación y chat, y `oMLX` (>= 0.8.6rc1) para servidor local con MTP especulativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-MLX-8bit (esta ficha) | 9B | no disponible | MLX safetensors, 8 bits | Apache 2.0 | 9,80 GB, top-1 99,05 % vs BF16 |
| Qwen3.5-9B-MLX-6bit (Xylolabs) | 9B | no disponible | MLX safetensors, 6 bits | Apache 2.0 | 7,566 GB, top-1 97,27 % |
| Qwen3.5-9B-MLX-4bit (Xylolabs) | 9B | no disponible | MLX safetensors, 4 bits | Apache 2.0 | 5,990 GB, top-1 92,22 % |
| Qwen/Qwen3.5-9B (BF16 original) | 9B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de precisión; requiere más memoria |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen3.5-9B.
- Riesgo de alucinación: no cuantificado; el modo think por defecto puede aumentar la longitud de las respuestas y el coste de cómputo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la ficha del autor; conviene verificarlos en el repositorio del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y remite al fichero `NOTICE` para la conversión.
- Caveat de plataforma: MLX solo funciona en Apple Silicon; no es desplegable en GPUs NVIDIA ni en servidores Linux con CUDA.
- Caveat de cuantización: la variante de 8 bits es casi indistinguible de BF16 según las métricas del autor, pero las de 4 y 3 bits muestran degradación notable (top-1 de 92,22 % y 88,67 %), por lo que no se recomiendan para tareas sensibles a la precisión.
- El recuento de parámetros no está verificado en la información disponible; el tamaño de 9B proviene del nombre del modelo base.
- El drafter MTP requiere `oMLX >= 0.8.6rc1`; en `mlx-lm` estándar no se aprovecha la decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
