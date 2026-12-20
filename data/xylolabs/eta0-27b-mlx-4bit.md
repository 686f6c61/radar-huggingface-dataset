# Xylolabs/ETA0-27B-MLX-4bit

## Resumen

ETA0-27B-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo OpenMOSS-Team/ETA0-27B, un modelo multimodal de 27.000 millones de parametros desarrollado por el equipo OpenETA del Shanghai Innovation Institute. El modelo base es un derivado afinado de Qwen3.8-27B, orientado a agentes encarnados (embodied agents): lee multiples vistas de camara y el estado de un robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que el entorno OpenETA ejecuta para devolver observaciones.

La version cuantizada de Xylolabs reduce el checkpoint BF16 original a 17,4 GB mediante cuantizacion OBS con group_size=64, manteniendo los pesos de vision, embeddings, normas y lm_head en BF16. Esta pensada para ejecutarse en Apple Silicon con mlx-lm y mlx-vlm, lo que permite desplegar un modelo de 27B de clase agente en hardware de consumo con memoria unificada.

Su relevancia radica en que combina un contexto maximo de 262.144 tokens, capacidades multimodales imagen-texto y soporte de tool calling estructurado, todo bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de robotica e investigacion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, derivado de Qwen3.8-27B) |
| Parametros totales | 27B (no verificado; tamano nominal del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo de configuracion) |
| Tipos de cuantizacion | 4-bit (OBS, group_size=64); pesos de vision, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un transformer multimodal de la familia Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), afinado a partir de Qwen3.8-27B. El checkpoint publicado corresponde al paso 2279 de un entrenamiento denominado JSON Step, e incluye un fichero adicional `model-mtp.safetensors` con pesos entrenados de prediccion multi-token (MTP). El repositorio original consta de 18 shards numerados de Safetensors mas el fichero MTP, 19 ficheros en total que deben mantenerse juntos.

La cuantizacion de Xylolabs aplica cuantizacion OBS (Optimal Brain Surgeon) con group_size=64 sobre los pesos lineales, dejando en BF16 los pesos visuales (`model.visual.*`), los embeddings, las normas y la cabeza de salida. El proceso se valido en NVIDIA H200 con MLX CUDA comparando frente al checkpoint BF16 en WikiText-2, chat y texto reservado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes (multiples vistas de camara) junto con texto y estado del entorno.
- Emision de llamadas a herramientas estructuradas (tool calling) para control de agentes.
- Razonamiento multi-paso: el bucle OpenETA ejecuta las llamadas, devuelve observaciones y el modelo comprueba el resultado antes de decidir la siguiente accion.
- Soporte de prediccion multi-token (MTP) mediante pesos dedicados.
- Contexto largo de hasta 262.144 tokens, adecuado para historiales de interaccion extensos.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la informacion proporcionada).
- Capacidad de vision: si, integrada en el pipeline image-text-to-text.

## Casos de uso

- Control de robots manipuladores en simulacion: el modelo recibe vistas de camara y estado del robot, emite llamadas a herramientas que OpenETA ejecuta y ajusta la accion siguiente segun la observacion devuelta. Su contexto de 262.144 tokens permite mantener el historial completo de una tarea de manipulacion larga.
- Evaluacion de politicas en entornos LIBERO y RoboCasa: sirve como agente de referencia para comparar tasas de exito en tareas de manipulacion antes de trasladar comportamientos a hardware fisico.
- Prototipado en Apple Silicon: al estar cuantizado en MLX 4-bit (17,4 GB), permite ejecutar un modelo de 27B en Mac con memoria unificada suficiente, sin GPU dedicada, usando mlx-lm y mlx-vlm.
- Investigacion en agentes encarnados: el modelo puede integrarse en el bucle de control de OpenETA para experimentar con razonamiento de siguiente paso y verificacion de resultados en tareas de horizonte largo.
- Generacion de codigo de control de robots: las llamadas a herramientas estructuradas pueden mapearse a APIs de robotica, facilitando la generacion de secuencias de acciones verificables.
- Asistencia multimodal en entornos simulados: analisis de escenas a partir de multiples camaras y generacion de descripciones o decisiones de alto nivel para tareas de planificacion.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base ETA0-27B (checkpoint BF16, evaluacion del equipo OpenETA con simulacion en CPU e inferencia TP2 usando DFlash2 con K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79% | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Se ejecutaron 1.640 episodios; los timeouts cuentan como fallos y dos fallos de compresion de contexto se excluyeron como errores de infraestructura.

Fidelidad de la cuantizacion MLX 4-bit frente a BF16, medida en NVIDIA H200 con MLX CUDA:

| Metrica | MLX 4-bit | MLX 3-bit | MLX 6-bit | MLX 8-bit |
|---|---:|---:|---:|---:|
| Tamano | 17,38 GB | 14,573 GB | 23,419 GB | 29,704 GB |
| WikiText-2 KL | 0,016921 | 0,063745 | 0,001730 | 0,000693 |
| WikiText-2 top-1 | 94,48% | 89,20% | 97,81% | 98,39% |
| Chat KL | 0,165136 | 0,332308 | 0,050398 | 0,031664 |
| Chat top-1 | 93,16% | 88,61% | 97,08% | 98,08% |
| Held-out KL | 0,034248 | 0,108564 | 0,002776 | 0,000685 |
| Held-out top-1 | 93,95% | 88,83% | 98,05% | 98,81% |
| Mean KL | 0,072102 | 0,168206 | 0,018302 | 0,011014 |
| Answer check | 38/40 | 38/40 | 38/40 | 39/40 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 17,4 GB en 4-bit; se necesita memoria unificada o VRAM suficiente para cargar los pesos mas el overhead de contexto (el contexto maximo de 262.144 tokens exige memoria adicional considerable).
- GPU recomendadas: Apple Silicon con memoria unificada (MLX es el runtime nativo); para la evaluacion de fidelidad se uso NVIDIA H200 con MLX CUDA.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de al menos 24-32 GB; en GPU dedicada de consumo no se garantiza el soporte MLX.
- Opciones de despliegue: mlx-lm y mlx-vlm (runtime principal), con el repositorio Neywa-Labs/mlx-vlm para el pipeline de vision. El modelo base BF16 puede servirse con otros runtimes, pero esta cuantizacion esta pensada para MLX.
- Latencia y throughput: no disponible para la version cuantizada; en la evaluacion del modelo base se empleo inferencia TP2 con DFlash2 (K=7), sin cifras de throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-MLX-4bit (este) | 27B | 262.144 | Agente encarnado multimodal, 4-bit MLX | Apache 2.0 | Hugging Face (97 descargas) |
| OpenMOSS-Team/ETA0-27B | 27B | 262.144 | Agente encarnado multimodal, BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/ETA0-27B-MLX-3bit | 27B | 262.144 | Misma base, 3-bit MLX (14,6 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/ETA0-27B-MLX-8bit | 27B | 262.144 | Misma base, 8-bit MLX (29,7 GB) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10 (65/100 episodios exitosos).
- Los resultados de simulacion no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Debe validarse el comportamiento de las llamadas a herramientas en simulacion antes de usar el modelo en hardware; mantener limites de movimiento independientes y supervision humana en pruebas fisicas.
- La cuantizacion 4-bit introduce divergencia frente a BF16 (Mean KL de 0,072102 y 38/40 en answer check), por lo que en tareas sensibles conviene usar 6-bit u 8-bit.
- El contexto usable depende del runtime de servicio y de la memoria disponible, aunque el maximo configurado sea 262.144 tokens.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; los pesos han sido modificados mediante entrenamiento.
- La etiqueta de parametros no esta verificada por el recuento del Hub; no debe inferirse VRAM a partir de ella.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit/blob/main/BENCHMARKS.md
