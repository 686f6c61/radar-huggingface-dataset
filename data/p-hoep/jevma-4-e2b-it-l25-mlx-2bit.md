# p-hoep/jevma-4-E2B-it-L25-MLX-2bit

## Resumen

Jevma-4-E2B-it-L25-MLX-2bit es una cuantizacion experimental de 2 bits en formato MLX del modelo de decision Jevma, desarrollado por el usuario p-hoep. Se construye a partir de google/gemma-4-E2B-it (licencia Apache 2.0), podado a un decoder Gemma4TextModel solo texto y con una cabeza MLP de decision en float32 (1536 → 512 → 10) acoplada para seleccionar entre 2 y 10 opciones en una unica pasada. El resultado es un modelo de clasificacion de decisiones probabilistico (estilo "System 1"), orientado a baja latencia en Apple Silicon, no un modelo generativo de proposito general.

Este checkpoint concreto aplica cuantizacion post-entrenamiento pura a 2 bits sobre la variante L25 (25 capas, corpus completo). El propio autor lo marca como experimental y no recomendado para produccion: la cuantizacion a 2 bits degrada los Per-Layer Embeddings de Gemma 4 E2B hasta una precision de humo de 3/8, frente al 100%/80,56%/44,14% (easy/original/hard) de la variante MLX-4bit. Ocupa 1,1 GB en disco y 3.303.875.865 parametros totales segun safetensors.

Su relevancia es acotada: sirve como referencia de hasta donde se puede comprimir el modelo antes de romper la calidad, y como ejemplo de despliegue de un clasificador de decisiones de baja latencia en hardware Apple. Para uso real, el autor remite explicitamente a la variante de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Gemma4TextModel (solo texto) podado a 25 capas, con cabeza MLP de decision float32 (1536 → 512 → 10) |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (MLX); familia disponible en 3, 4, 6 y 8 bits, bf16 y ONNX Q4 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer decoder de Gemma 4, podado a la variante solo texto Gemma4TextModel y recortado a 25 capas (L25). Sobre la salida del decoder se acopla una cabeza MLP de dos capas en float32 sin cuantizar (1536 → 512 → 10) que produce logits sobre un maximo de 10 opciones, con enmascaramiento dinamico de logits para adaptarse a entre 2 y 10 alternativas. El modelo opera en una unica pasada (single-pass), sin generacion autoregresiva ni cadena de razonamiento, lo que explica su baja latencia.

El entrenamiento se realizo sobre el dataset SargeDev/jev-distill-corpus-v3, en la variante de corpus completo para la familia L25. La metodologia de cabeza de decision MLP de una pasada esta inspirada en AnkitNayak-dev/QJev-1.5B. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. La cuantizacion a 2 bits es post-entrenamiento pura, sin calibracion adicional que compense la perdida en los Per-Layer Embeddings, que es precisamente la causa de la degradacion reportada.

## Capacidades

- Clasificacion de decisiones: selecciona una opcion entre 2 y 10 alternativas dado un contexto textual, devolviendo una decision con distribucion de probabilidad.
- Razonamiento probabilistico calibrado: la familia L25 reporta ECE y Brier score en JevBench, lo que permite usar las probabilidades como senal de confianza.
- Inferencia en una sola pasada: no genera texto libre, solo puntua opciones, lo que reduce la latencia.
- Salida con esquema estricto: 0 fallos y 100% de validez de esquema estricto sobre las 231 tareas publicas de JevBench en la familia L25.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no; el diseno es de un solo paso (System 1).
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ejecucion en Apple Silicon via MLX; variantes para CUDA (bf16, 8bit, 4bit) y navegador (ONNX Q4 con WebGPU).

## Casos de uso

- Triaje de incidentes en produccion: dado un contexto de alerta (por ejemplo, CPU al 100% y pool de conexiones agotado), el modelo elige entre acciones predefinidas como failover, reinicio o silenciar alertas. La inferencia en una pasada encaja en pipelines de respuesta automatica.
- Enrutamiento de tickets de soporte: clasificar cada ticket en una de N colas o equipos segun el texto, usando la distribucion de probabilidad para derivar a revision humana cuando la confianza es baja.
- Clasificacion de riesgo en moderacion de contenido: puntuar un texto frente a un conjunto fijo de categorias de riesgo y usar el ECE calibrado para fijar umbrales.
- Decisiones de negocio acotadas: seleccion de accion entre opciones discretas (aprobar, rechazar, escalar) en flujos con contexto corto y opciones fijas.
- Prototipado y evaluacion de compresion extrema: servir como referencia para medir el impacto de la cuantizacion a 2 bits frente a 4/6/8 bits antes de decidir el despliegue.
- Inferencia local en Mac: ejecutar el clasificador en un portatil Apple Silicon sin GPU dedicada, con la advertencia de que la variante de 4 bits es la recomendada por el autor.

## Benchmarks y rendimiento

Resultados oficiales de JevBench reportados por el autor para la familia L25 (231 tareas publicas: 48 easy, 72 original, 111 hard). La variante de 2 bits no aparece en la tabla oficial; el autor solo indica una precision de humo de 3/8 para esta cuantizacion.

| Variante / hardware | Disco GB | easy Acc | easy ECE | original Acc | original ECE | original Paraphrase | hard Acc | hard Brier | original p50 ms |
|---|---|---|---|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00% | 0,0221 | 80,56% | 0,0428 | — | 44,14% | — | 18,1 |
| L25-MLX-4bit (M2) | 1,76 | 100,00% | 0,0423 | 80,56% | 0,0723 | 88,9% | 44,14% | 0,6905 | 301,7 |
| L25-ONNX-Q4 (WebGPU/ORT) | 1,96 | 100,00% | 0,0413 | 79,17% | 0,0463 | 86,1% | 42,34% | 0,7108 | 209,0 (CUDA) |
| L25-MLX-6bit (M2) | 2,53 | 100,00% | 0,0220 | 80,56% | 0,0596 | 83,3% | 41,44% | 0,7670 | 320,5 |
| L25-MLX-8bit (M2) | 3,30 | 100,00% | 0,0224 | 80,56% | 0,0444 | 83,3% | 41,44% | 0,7861 | 453,1 |
| L25-MLX-3bit (M2) | 1,38 | 97,92% | 0,1598 | 72,22% | 0,1888 | 77,8% | 36,04% | 0,6868 | 284,5 |
| L25-MLX-2bit (este modelo) | 1,10 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 1,1 GB, por lo que la inferencia cabe holgadamente en memoria unificada de cualquier Mac Apple Silicon moderno.
- GPU recomendadas: exclusivamente Apple Silicon (MLX); no esta pensado para CUDA ni ROCm en este formato.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon; no aplica a GPU NVIDIA/AMD en este checkpoint.
- Opciones de despliegue: MLX y mlx-lm; el paquete jevmma_mlx expone JevmmaMLX.from_pretrained y el metodo decide. Para CUDA o navegador existen variantes separadas (bf16, 8bit, 4bit, ONNX Q4).
- Latencia y throughput: no disponibles para la variante de 2 bits; como referencia, la variante MLX-4bit en M2 reporta p50 de 301,7 ms en tareas original y la bf16 en RTX 5090, 18,1 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento JevBench original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jevma L25-MLX-2bit (este) | 3,30 B | no disponible | no disponible (3/8 en smoke) | Apache 2.0 | HF, MLX |
| Jevma L25-MLX-4bit | no disponible | no disponible | 80,56% acc, ECE 0,0723 | Apache 2.0 | HF, MLX |
| Jevma L25 bf16 | no disponible | no disponible | 80,56% acc, ECE 0,0428 | Apache 2.0 | HF, CUDA |
| Jevma L25-ONNX-Q4 | no disponible | no disponible | 79,17% acc, ECE 0,0463 | Apache 2.0 | HF, navegador |

## Limitaciones y advertencias

- Marcado explicitamente por el autor como experimental y no recomendado para produccion: la cuantizacion pura a 2 bits degrada los Per-Layer Embeddings y baja la precision de humo a 3/8.
- Calidad claramente inferior a la variante de 4 bits, que mantiene el 100%/80,56%/44,14% de precision de la familia L25 con solo 0,66 GB adicionales.
- Solo ingles; no hay soporte multilingue.
- No es un modelo generativo: no produce texto libre, solo puntua opciones entre 2 y 10; no sirve para chat, codigo ni matematicas.
- Riesgo de calibracion deficiente: el autor no publica ECE ni Brier para esta variante, por lo que las probabilidades no deben usarse como confianza fiable.
- Restricciones de licencia: Apache 2.0, pero conviene verificar los terminos de Gemma 4 E2B de Google en la cadena de modelos base.
- Limitaciones de contexto: no se documenta la longitud maxima de contexto soportada.
- Sesgos: no documentados por el autor; al derivar de Gemma 4 E2B hereda los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-2bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Gemma 4 E2B it (Google): https://huggingface.co/google/gemma-4-E2B-it
- Variante recomendada MLX-4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Todos los modelos Jevma: https://huggingface.co/p-hoep
- Dataset: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- JevBench: https://github.com/fstandhartinger/jevbench
- Metodologia inspirada en QJev-1.5B: https://github.com/AnkitNayak-dev/QJev-1.5B
