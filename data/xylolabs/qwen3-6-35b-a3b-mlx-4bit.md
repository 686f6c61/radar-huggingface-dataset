# Xylolabs/Qwen3.6-35B-A3B-MLX-4bit

## Resumen

Qwen3.6-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su ejecucion sobre MLX, el framework de Apple para inferencia en silicio unificado. El modelo base es un transformer de tipo MoE (mezcla de expertos) desarrollado por el equipo Qwen de Alibaba, con 35B parametros totales y 3B parametros activos por token, lo que permite un equilibrio entre capacidad y coste computacional. Esta version convierte los pesos de texto a formato MLX y los cuantiza a 4 bits, omitiendo la torre de vision y la capa MTP del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B parametros en hardware Apple con memoria unificada moderada (a partir de 36 GB), manteniendo una fidelidad alta respecto al BF16 original: la divergencia KL media en WikiText-2 es de 0.018223 y la concordancia top-1 del 94.53%. El repositorio ocupa 20.7 GB y esta pensado para `mlx-lm` 0.32.2 o superior. La licencia es Apache 2.0, lo que facilita su uso comercial.

No se dispone de informacion sobre la longitud de contexto nativa del modelo base mas alla de las referencias de la model card a 203K y 256K tokens segun la memoria disponible en el hardware. Tampoco se detallan los idiomas soportados ni la composicion del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), etiqueta `qwen3_5_moe` |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | Hasta 256K tokens segun hardware (203K en configuracion de 36 GB) |
| Tipos de cuantizacion | 4-bit (esta version); el autor publica tambien 3-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de transformer con mezcla de expertos (MoE), identificada en los tags como `qwen3_5_moe`. Con 35B parametros totales y 3B activos por token, el coste de inferencia se aproxima al de un modelo denso de 3B, mientras que la capacidad representacional se acerca a la de un modelo de 35B. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base Qwen/Qwen3.6-35B-A3B.

La innovacion principal de esta publicacion es el proceso de cuantizacion a 4 bits sobre MLX, que reduce el peso de 36.83 GB (8-bit) a 20.72 GB manteniendo una fidelidad alta. La conversion omite la torre de vision y la capa MTP (multi-token prediction) del modelo original, por lo que esta version es exclusivamente de texto. El modelo piensa por defecto (modo thinking) y permite desactivarlo mediante `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento multi-paso con modo thinking activado por defecto.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base, no verificadas de forma independiente en esta cuantizacion).
- Soporte de tool calling y function calling (heredado del modelo base; no documentado explicitamente en esta model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Procesamiento exclusivamente de texto: la torre de vision fue omitida en la conversion.
- Ejecucion local en hardware Apple mediante `mlx-lm`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens en equipos con 48 GB o mas de memoria unificada, lo que permite mantener historiales largos sin truncamiento.
- Generacion de codigo en estaciones de trabajo Apple: con 3B parametros activos, la latencia por token es contenida y permite integrarse en flujos de edicion asistida o generacion de tests dentro del IDE.
- Analisis de documentos extensos: la ventana de 203K-256K tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada, con la ventaja de privacidad de ejecucion local.
- Prototipado de agentes: el modo thinking por defecto y el soporte de tool calling del modelo base facilitan la construccion de agentes multi-paso que razonan antes de actuar, sin depender de APIs externas.
- Investigacion y experimentacion con cuantizacion: el autor publica variantes de 3, 4, 6 y 8 bits con metricas KL y top-1, lo que permite estudiar el impacto de la cuantizacion en la calidad para distintos presupuestos de memoria.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre MLX, los datos no salen del equipo, lo que es adecuado para sectores regulados.
- Educacion y demos: la instalacion via `pip install mlx-lm==0.32.2` y los comandos `mlx_lm.generate` y `mlx_lm.chat` simplifican la puesta en marcha en portatiles y equipos de sobremesa Apple.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto a BF16 (divergencia KL media, menor es mejor, y concordancia top-1) sobre WikiText-2, chat y texto reservado, ademas de una prueba de 7 preguntas.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 20.72 GB | 0.018223 | 94.53% | 0.019602 | 96.07% | 0.033360 | 94.16% | 6/7 |
| MLX 8-bit | 36.83 GB | 0.004650 | 97.48% | 0.005061 | 98.30% | 0.006632 | 97.31% | 6/7 |
| MLX 6-bit | 28.80 GB | 0.005390 | 97.17% | 0.005816 | 98.02% | 0.008581 | 96.85% | 6/7 |
| MLX 3-bit | 16.53 GB | 0.049861 | 90.91% | 0.049752 | 93.47% | 0.094646 | 90.19% | 7/7 |
| BF16 (referencia) | no disponible | 0 | 100% | 0 | 100% | 0 | 100% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20.72 GB para los pesos en 4 bits; se recomienda al menos 36 GB de memoria unificada para contexto de 203K y 48 GB para 256K.
- GPU recomendadas: Apple Silicon con memoria unificada. La model card cita Mac Studio M5 Max (32 y 40 nucleos GPU) y Mac Studio M5 Ultra (80 nucleos GPU).
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (Mac Studio M5 Max de 36 GB o superior). No esta pensado para GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B totales / 3B activos | 203K-256K | Apache 2.0 | MLX (Apple) | Cuantizacion 4-bit, 20.72 GB |
| Xylolabs/Qwen3.6-35B-A3B-MLX-8bit | 35B totales / 3B activos | 256K | Apache 2.0 | MLX (Apple) | Cuantizacion 8-bit, 36.83 GB, mayor fidelidad |
| Xylolabs/Qwen3.6-35B-A3B-MLX-3bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX (Apple) | Cuantizacion 3-bit, 16.53 GB, menor fidelidad |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Incluye vision y capa MTP |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion respecto a BF16: KL de 0.018223 en WikiText-2 y concordancia top-1 del 94.53%, con 6/7 aciertos en la prueba de 7 preguntas frente a 7/7 del modelo original.
- La torre de vision y la capa MTP fueron omitidas: el modelo no procesa imagenes ni aprovecha multi-token prediction.
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens; debe desactivarse explicitamente si se busca respuesta directa.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion; deben evaluarse sobre el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la conversion y cuantizacion son obra suya y remite a `NOTICE` para detalles.
- Requiere hardware Apple con MLX; no es compatible con CUDA ni con herramientas de inferencia habituales en servidores NVIDIA.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no ha sido verificado de forma independiente.
- No se han publicado benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) para esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
