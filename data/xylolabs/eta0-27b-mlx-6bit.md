# Xylolabs/ETA0-27B-MLX-6bit

## Resumen

ETA0-27B-MLX-6bit es una cuantizacion en 6 bits para el framework MLX del checkpoint ETA0-27B de OpenMOSS-Team (Shanghai Innovation Institute), un modelo de 27.000 millones de parametros orientado a agentes encarnados (embodied agents). El modelo base es un derivado fine-tuned de Qwen3.8-27B, con arquitectura `Qwen3_5ForConditionalGeneration`, que procesa multiples vistas de camara y estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que un bucle de control externo (OpenETA) ejecuta devolviendo observaciones.

La version cuantizada, publicada por Xylolabs, reduce el checkpoint BF16 original a 23,42 GB mediante cuantizacion OBS con `group_size=64`. Los pesos de vision (`model.visual.*`), embeddings, normas y `lm_head` permanecen en BF16. El modelo soporta un contexto maximo de 262.144 tokens y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que permite ejecutar un modelo multimodal de 27B orientado a robotica en entornos con memoria limitada (por ejemplo, Apple Silicon o GPUs con menos de 48 GB de VRAM) con una degradacion de calidad medida y documentada: KL media de 0,018302 frente a BF16 y una tasa de acierto top-1 del 97-98% en WikiText-2, chat y texto reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, derivado de Qwen3.8-27B) |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maximo configurado; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 6 bits (MLX, OBS, `group_size=64`); vision, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); 18 shards numerados + `model-mtp.safetensors` en el checkpoint base |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un transformer multimodal derivado de Qwen3.8-27B, con un codificador visual que procesa multiples vistas de camara junto con el estado del robot. La configuracion declara `Qwen3_5ForConditionalGeneration` y requiere Transformers 5.12.1. El checkpoint publicado corresponde al paso JSON 2279 del entrenamiento y se distribuye junto con pesos de prediccion multi-token (`model-mtp.safetensors`), lo que sugiere decodificacion especulativa nativa. Los pesos de borrador DFlash2 y los pesos NVFP4 se distribuyen como artefactos separados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs emplea OBS (Optimal Brain Surgeon) con `group_size=64` sobre los pesos lineales, manteniendo en BF16 los modulos criticos para la percepcion visual y la proyeccion de salida. La evaluacion de la cuantizacion se realizo en una NVIDIA H200 con MLX CUDA (`mlx-lm`) comparando frente al checkpoint BF16.

## Capacidades

- Razonamiento multimodal sobre multiples vistas de camara y estado del robot.
- Emision de llamadas a herramientas estructuradas (tool calling) para ejecutar acciones en un bucle de control externo.
- Razonamiento multi-paso con verificacion de observaciones devueltas por el entorno.
- Planificacion de horizonte largo en tareas de manipulacion (con limitaciones documentadas en LIBERO-10).
- Generacion de texto conversacional en ingles (idiomas adicionales no disponibles).
- Prediccion multi-token (pesos MTP incluidos) para decodificacion especulativa.
- Procesamiento de imagen y texto (`pipeline: image-text-to-text`).

## Casos de uso

- **Manipulacion robotica en simulacion (LIBERO, LIBERO-Pro, RoboCasa Cosmos):** el modelo recibe vistas de camara y estado del robot, razona el siguiente paso y emite llamadas a herramientas que OpenETA ejecuta en el simulador. El checkpoint reporta un 79,79% de exito agregado sobre 1.638 episodios validos.
- **Bucle de control de agentes encarnados:** integrado en el repositorio OpenETA como planificador de acciones; el modelo comprueba la observacion devuelta y ajusta la siguiente accion, lo que permite tareas de manipulacion de varios pasos.
- **Prototipado en Apple Silicon:** la cuantizacion MLX 6-bit (23,42 GB) permite ejecutar el modelo en equipos con memoria unificada de 32-48 GB usando `mlx-lm` y `mlx-vlm`, sin necesidad de GPU dedicada.
- **Evaluacion de politicas de robotica antes de hardware:** validar llamadas a herramientas y comportamiento de la tarea en simulacion antes de transferir a un robot fisico, con supervision humana y limites de movimiento independientes.
- **Investigacion en agentes multimodales con contexto largo:** la ventana de 262.144 tokens permite mantener historiales extensos de observaciones y acciones en tareas de horizonte largo.
- **Generacion de codigo de control y scripting de tareas:** el modelo puede emitir llamadas estructuradas que se traducen a comandos de control del entorno, util en pipelines de automatizacion de simulacion.

## Benchmarks y rendimiento

Resultados de simulacion del checkpoint base ETA0-27B (1.640 episodios, simulacion CPU, inferencia TP2 con DFlash2 K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| **Global** | **1.307 / 1.638** | **79,79%** | — |

Desglose en LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal, 65/100 LIBERO-10.

Evaluacion de la cuantizacion MLX 6-bit frente a BF16 (H200, MLX CUDA):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **MLX 6-bit** | 23,42 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 | 39/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 | 38/40 |

## Requisitos de hardware

- **VRAM/memoria estimada:** 23,42 GB de pesos en 6 bits; con overhead de runtime y KV cache para contexto largo, se recomienda al menos 32 GB de memoria unificada o VRAM.
- **GPU recomendadas:** NVIDIA H200 (usada en la evaluacion de cuantizacion con MLX CUDA); cualquier GPU con >= 32 GB de VRAM para contexto moderado.
- **Consumer GPU:** cabe en Apple Silicon con 32-48 GB de memoria unificada (M2/M3/M4 Max o Ultra) via MLX. En GPUs NVIDIA consumer (RTX 4090, 24 GB) no cabe con contexto largo; solo con cuantizaciones de 3-4 bits.
- **Opciones de despliegue:** `mlx-lm` y `mlx-vlm` (nativos para MLX); el checkpoint base admite vLLM/TGI con Transformers 5.12.1, aunque la cuantizacion MLX es especifica de Apple Silicon y CUDA via MLX.
- **Latencia y throughput:** no disponibles para la cuantizacion; el checkpoint base reporta tiempos medios por episodio de 6-19 minutos en simulacion con TP2 y DFlash2 K=7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-MLX-6bit | 27B | 262.144 | Agente encarnado multimodal | Apache 2.0 | Hugging Face (MLX) |
| ETA0-27B (BF16) | 27B | 262.144 | Agente encarnado multimodal | Apache 2.0 | Hugging Face |
| ETA0-27B-MLX-8bit | 27B | 262.144 | Agente encarnado multimodal | Apache 2.0 | Hugging Face (MLX) |
| ETA0-27B-MLX-4bit | 27B | 262.144 | Agente encarnado multimodal | Apache 2.0 | Hugging Face (MLX) |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10 (65/100 de exito).
- Los resultados de simulacion no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Es necesario validar las llamadas a herramientas y el comportamiento de la tarea en simulacion antes de usar hardware fisico.
- Mantener limites de movimiento independientes y supervision humana en pruebas fisicas.
- La cuantizacion 6-bit introduce una degradacion medible (KL media 0,018302 frente a BF16); la variante 3-bit cae por debajo de 4,5 bpw y esta pensada para entornos con memoria muy limitada.
- El contexto usable de 262.144 tokens depende del runtime y la memoria disponible; no es garantizable en todos los despliegues.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Proyecto y demos: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
