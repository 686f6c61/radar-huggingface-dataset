# Xylolabs/Raon-1-mini-MLX-8bit

## Resumen

Raon-1-mini MLX 8-bit es una cuantizacion en 8 bits del modelo base KRAFTON/Raon-1-mini, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo original es un transformer de tipo mixture-of-experts (MoE) orientado a generacion de texto y conversacion, con soporte para coreano e ingles, y esta distribuido bajo licencia Apache 2.0.

La version cuantizada reduce el peso del repositorio a 30,6 GB en safetensors, lo que permite ejecutar el modelo en equipos con memoria unificada de Apple mediante la libreria mlx-lm. El modelo activa por defecto un modo de razonamiento con etiquetas think, que puede desactivarse en tiempo de generacion para obtener respuestas directas. Su relevancia actual radica en que ofrece una alternativa de despliegue local en Mac para un MoE conversacional bilingue coreano-ingles, con metricas de fidelidad frente a los pesos MXFP8 originales publicadas por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; implementacion `raon_mlx_model.py` de KRAFTON |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante MLX 4-bit de 19,9 GB |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, requiere `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura de mezcla de expertos (MoE) con implementacion propia de KRAFTON (`raon_mlx_model.py`). Esta version de Xylolabs no reentrena el modelo: convierte los pesos MXFP8 originales a MLX 8-bit, manteniendo la arquitectura y el comportamiento del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta publicacion es la cuantizacion 8-bit en MLX con metricas de fidelidad verificadas frente a los pesos MXFP8 de referencia dequantizados a BF16: KL de 0,009532 sobre WikiText-2 (top-1 del 95,42%), KL de 0,004958 en datos de chat (top-1 del 96,55%) y KL de 0,003637 en un conjunto held-out (top-1 del 96,47%). El modelo incluye un modo de razonamiento activado por defecto que puede desactivarse con `enable_thinking: false` en la configuracion de plantilla de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modo de razonamiento (thinking) activado por defecto, con etiquetas think, desactivable en tiempo de generacion.
- Razonamiento y resolucion de problemas mediante el modo thinking.
- Generacion de codigo (capacidad inferida del modelo base; no hay benchmarks especificos publicados en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en equipos Apple Silicon, gestionando conversaciones multi-turno en coreano e ingles sin depender de la nube, gracias a su formato MLX nativo y su modo de razonamiento configurable.
- Generacion de texto en aplicaciones de escritorio para macOS: integrable mediante la libreria `mlx-lm` en aplicaciones nativas que requieran inferencia local de un MoE bilingue con licencia Apache 2.0.
- Razonamiento asistido con modo thinking: para tareas que requieren cadenas de razonamiento (analisis de problemas, explicaciones tecnicas), activando el modo por defecto; para respuestas rapidas, desactivandolo con `enable_thinking: false`.
- Prototipado e investigacion en hardware Apple: util para investigadores que necesitan evaluar un MoE conversacional coreano-ingles en entornos sin GPU NVIDIA, aprovechando la memoria unificada de los chips M-series.
- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones en ambos idiomas con la fidelidad de cuantizacion 8-bit (top-1 del 96,55% en datos de chat frente a la referencia MXFP8), adecuada para respuestas conversacionales.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a la variante 4-bit, lo que permite a desarrolladores decidir el equilibrio entre tamano (30,6 GB frente a 19,9 GB) y fidelidad para su despliegue.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por el autor (KL frente a los pesos MXFP8 dequantizados a BF16):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 30,60 GB | 0,009532 | 95,42% | 0,004958 | 96,55% | 0,003637 | 96,47% |
| Xylolabs MLX 4-bit | 19,90 GB | 0,044341 | 91,51% | 0,014744 | 94,24% | 0,013776 | 93,90% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 30,6 GB en pesos 8-bit; se necesita memoria unificada suficiente para cargar los pesos mas la cache KV (no disponible el detalle exacto).
- GPU recomendadas: hardware Apple Silicon con memoria unificada (chips M-series); no es compatible con GPU NVIDIA al estar en formato MLX.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere un Mac con al menos ~32 GB de memoria unificada para la variante 8-bit, o ~20 GB para la variante 4-bit.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada), con `mlx==0.32.4` y `transformers==5.20.1`; comandos `mlx_lm.generate` y `mlx_lm.chat` con `--trust-remote-code`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-8bit | no disponible (MoE) | no disponible | MLX safetensors | Apache 2.0 | Cuantizacion 8-bit, 30,6 GB, top-1 96,55% en chat |
| Xylolabs/Raon-1-mini-MLX-4bit | no disponible (MoE) | no disponible | MLX safetensors | Apache 2.0 | Cuantizacion 4-bit, 19,9 GB, top-1 94,24% en chat |
| KRAFTON/Raon-1-mini | no disponible (MoE) | no disponible | MXFP8 (original) | no disponible | Modelo base sin cuantizar |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; no hay soporte documentado para castellano ni otros idiomas.
- El modo de razonamiento esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- La cuantizacion 8-bit introduce una divergencia medible frente a los pesos MXFP8 originales (KL de 0,009532 en WikiText-2), aunque con top-1 superior al 95%.
- Requiere hardware Apple Silicon y la libreria MLX; no es desplegable en GPU NVIDIA ni en entornos CUDA.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los avisos de KRAFTON incluidos en el fichero NOTICE.
- Requiere `--trust-remote-code` para ejecutar el codigo de modelado de KRAFTON, lo que implica ejecutar codigo remoto en el entorno local.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Variante 4-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/raon-1-mini-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
