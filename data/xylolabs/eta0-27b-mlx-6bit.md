# Xylolabs/ETA0-27B-MLX-6bit

## Resumen

ETA0-27B-MLX-6bit es una cuantización en 6 bits con formato MLX de ETA0-27B, un modelo multimodal de 27B parámetros publicado por OpenMOSS-Team (Shanghai Innovation Institute) y convertido por Xylolabs. El modelo original es un derivado ajustado de Qwen3.8-27B concebido como agente encarnado (embodied agent): lee múltiples vistas de cámara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que OpenETA ejecuta para devolver observaciones y permitir la corrección de la acción.

La relevancia práctica de esta ficha concreta está en el pipeline de cuantización: el checkpoint en BF16 ocupa decenas de gigabytes y no cabe en memoria unificada de equipos Apple, mientras que esta versión de 23,42 GB (pesos de visión, embeddings, norms y `lm_head` mantenidos en BF16, resto en 6 bits con `group_size=64`) permite ejecutar un modelo de 262.144 tokens de contexto mediante `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

La cuantización se hizo con OBS (quantization-aware, no post-training naive) y se publican métricas de divergencia KL y coincidencia top-1 frente al BF16 en WikiText-2, chat y texto retenido, con una tasa de acierto de 38/40 en la comprobación de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`), con pesos de predicción multi-token (MTP) separados en `model-mtp.safetensors` |
| Parametros totales | 27B (nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (contexto máximo de la configuración; el contexto usable depende del runtime y la memoria disponible) |
| Tipos de cuantizacion | 6 bits MLX con OBS, `group_size=64`; visión, embeddings, norms y `lm_head` en BF16. Existen variantes 3-bit, 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint en 18 shards numerados más `model-mtp.safetensors`; repo de 23,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un fine-tuning de Qwen3.8-27B sobre la arquitectura `Qwen3_5ForConditionalGeneration`, configurada para Transformers 5.12.1. La modalidad de entrada es imagen y texto (`pipeline_tag: image-text-to-text`): el modelo consume múltiples vistas de cámara más el estado del robot y produce llamadas a herramientas estructuradas en un bucle cerrado con OpenETA, que ejecuta las acciones y devuelve observaciones.

El repositorio original incluye pesos entrenados de predicción multi-token (copias en un fichero `model-mtp.safetensors` aparte), lo que habilita decodificación especulativa; en la evaluación del equipo se usó DFlash2 (K=7) como modelo borrador. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

Esta variante concreta es una cuantización de inferencia: Xylolabs aplicó OBS (`group_size=64`) al checkpoint BF16 `00420b36a47d` de OpenMOSS-Team/ETA0-27B, manteniendo en BF16 los pesos de visión (`model.visual.*`), los embeddings, las normas y el `lm_head`. La definición de cuantización y el ajuste no son distintos del modelo base.

## Capacidades

- Entrada multimodal imagen-texto: lectura de múltiples vistas de cámara junto con estado de robot.
- Razonamiento secuencial para control de manipulación robótica de horizonte largo.
- Emisión de llamadas a herramientas estructuradas (tool calling) que un bucle externo (OpenETA) ejecuta y devuelve como observaciones.
- Aprendizaje en bucle cerrado: comprobar el resultado de una acción y ajustar la siguiente.
- Predicción multi-token con pesos MTP entrenados, utilizable para decodificación especulativa.
- Ventana de contexto de hasta 262.144 tokens para historiales largos de observaciones.
- Soporte de chat multimodal mediante `mlx-vlm` y `mlx-lm`.
- Idioma: no se especifica en la información disponible.

## Casos de uso

- Control de manipulación robótica en simulación: usar el modelo como política de alto nivel que recepciona observaciones de cámara y estado articular, produce una llamada estructurada y la reevalúa tras la ejecución; es el escenario para el que el modelo fue diseñado y el que se evalúa en LIBERO, LIBERO-Pro y RoboCasa Cosmos.
- Investigación en agentes encarnados sobre Apple Silicon: con 23,42 GB de pesos en 6 bits, permite ejecutar un modelo de 27B multimodal en memoria unificada de un Mac para depurar el bucle de OpenETA sin GPU dedicada.
- Prototipado de interfaces robot-vista antes de llevar código a hardware: validar las llamadas a herramientas y el formato de observaciones en simulación antes de licitar el despliegue en un brazo real.
- Evaluación de cuantizaciones en producción multimodal: usar los valores KL/top-1 publicados (Media KL media 0,018302; 97,81% top-1 en WikiText-2) para decidir entre variantes 3/4/6/8 bits según la memoria disponible.
- Análisis de trayectorias con contexto largo: la ventana de 262.144 tokens permite mantener el historial completo de pasos, observaciones y ajustes en una única sesión de consumo de largo plazo.
- Despliegue local de asistencia visual sobre documentos o imágenes para tareas de razonamiento: el pipeline `image-text-to-text` y `mlx-vlm` permiten usar el modelo como VLM local en Mac con cuantización 6 bits.
- Linaje de evaluación reproducible: la ficha adjunta `BENCHMARKS.md` con la comparativa de las cuatro cuantizaciones, útil como plantilla para auditorías de pérdida de precisión en checkpoints MLX.

## Benchmarks y rendimiento

Resultados de simulación del modelo base (evaluación del equipo OpenMOSS, 1.640 episodios, CPU simulation, TP2 con DFlash2 K=7, chequeo a 6 bits en NVIDIA H200 con MLX CUDA):

| Benchmark | Episodios correctos / válidos | Tasa de éxito | Tiempo medio por episodio correcto |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79% | — |

Desglose en LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal, 65/100 LIBERO-10.

Cuantización (Xylolabs, medido frente a BF16 con MLX CUDA):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 23,42 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 | 39/40 |

No constan resultados de benchmarks de texto estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las tasas de éxito publicadas corresponden al checkpoint BF16 evaluado por el equipo del modelo; el autor advierte que no establecen tasas de éxito para robots físicos ni para variantes cuantizadas.

## Requisitos de hardware

- Memoria: 23,42 GB de pesos en 6 bits más overhead de KV cache para un contexto de hasta 262.144 tokens. Con contexto corto, un único equipo con ~32 GB de memoria unificada es el mínimo para Apple Silicon (disponible en la información no hay una cifra oficial de VRAM para el runtime MLX).
- Hardware de destino: Apple Silicon con memoria unificada (macOS, framework MLX). También es ejecutable vía MLX CUDA en NVIDIA, escenario en el que Xylolabs midió la divergencia KL usando H200.
- GPU dedicadas: no disponibles en la información; para el checkpoint BF16 el requisito es sustancialmente mayor que para esta cuantización.
- Alternativas: el autor publica versiones 3-bit (14,573 GB), 4-bit (17,382 GB) y 8-bit (29,704 GB) para ajustar el requisito de memoria.
- Despliegue: `mlx-lm` (generación de texto y llamadas a herramientas) y `mlx-vlm` (multimodal); requiere cargar tokenizer, processor y chat template del checkpoint.
- Latencia y throughput: no disponibles para esta variante. Los tiempos del bucle completo del modelo base (con simulación CPU incluida) son 6 min 13 s en LIBERO, 8 min 01 s en LIBERO-Pro y 19 min 20 s en RoboCasa Cosmos por episodio correcto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-MLX-6bit (esta ficha) | 27B | 262.144 | KL medio 0,018302 (6 bits); 38/40 answer check | Apache-2.0 | MLX, safetensors, 23,4 GB |
| OpenMOSS-Team/ETA0-27B | 27B | 262.144 | LIBERO 89,75%; LIBERO-Pro 82,38%; RoboCasa Cosmos 52,30% | Apache-2.0 | BF16, 18 shards + `model-mtp` |
| Xylolabs/ETA0-27B-MLX-4bit | 27B | 262.144 | KL medio 0,072102; top-1 94,48% (WikiText-2) | Apache-2.0 | MLX, 17,382 GB |
| Xylolabs/ETA0-27B-MLX-8bit | 27B | 262.144 | KL medio 0,011014; top-1 98,39% (WikiText-2) | Apache-2.0 | MLX, 29,704 GB |

No se dispone en la información de comparaciones con otros modelos de agentes encarnados del mismo tamaño.

## Limitaciones y advertencias

- El autor advierte que la manipulación de horizonte largo sigue siendo difícil; LIBERO-10 cae a 65/100 frente a 100/100 en Spatial.
- Las cifras de simulación no implican tasas de éxito en robots físicos: hay que validar las llamadas a herramientas y el comportamiento en simulación antes de tocar hardware.
- Los resultados del equipo se obtuvieron en el checkpoint BF16; no hay evidencia publicada de que las tasas de éxito se mantengan con esta cuantización 6-bit.
- En producción física se mantienen límites de movimiento independientes y supervisión humana; no usar el modelo como única fuente de seguridad.
- La longitud de contexto máxima (262.144) es nominal: el contexto usable depende del runtime y de la memoria disponible, por lo que un KV cache grande puede reducirla en la práctica.
- Riesgo de alucinación en el contenido de las llamadas a herramientas y en la interpretación de observaciones; se requieren validaciones del lado del ejecutor.
- Sesgos conocidos no disponibles: la model card no documenta auditorías de sesgo ni coberturas idiomáticas.
- Licencia Apache 2.0: permite uso comercial citando las licencias de terceros; no hay restricciones adicionales registradas en la información disponible.
- La evaluación se realizó con DFlash2 (K=7) como borrador de decodificación especulativa y TP2; sin ese ajuste la latencia será distinta.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de 27B proviene del nombre del modelo y no debe usarse para inferir VRAM.

## Enlaces

- https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- https://huggingface.co/OpenMOSS-Team/ETA0-27B
- https://huggingface.co/collections/OpenMOSS-Team/openeta
- https://modelzoo.xylolabs.com/m/eta0-27b-mlx-6bit/
- https://github.com/Neywa-Labs/mlx-vlm
- https://github.com/OpenMOSS/OpenETA
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://openmoss.ai/OpenETA/
