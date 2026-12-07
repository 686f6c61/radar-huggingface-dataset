# Xylolabs/granite-3.0-8b-base-MLX-4bit

## Resumen

Xylolabs/granite-3.0-8b-base-MLX-4bit es una cuantizacion de 4 bits del modelo base IBM Granite 3.0 8B, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo original, desarrollado por IBM, es un transformer decoder-only denso de 8.170.835.968 parametros, disenado como base para tareas de generacion de texto y como punto de partida para fine-tuning. Esta version concreta la publica el usuario Xylolabs, no IBM, y aplica una cuantizacion mixta afin de 4/6/8 bits con calibracion Hessian OBS y normas, escalas y sesgos en BF16.

El interes de esta ficha es practico: permite ejecutar un modelo de 8B en equipos Apple con 16 GB de memoria unificada, manteniendo una ventana de contexto de 32K, a cambio de una perdida de fidelidad medible respecto a la referencia BF16 (KL media de 0,0249 y acuerdo top-1 del 92,05% en WikiText-2). Es, por tanto, una opcion de despliegue local en macOS mas que un modelo nuevo con capacidades propias.

Conviene subrayar que se trata de un modelo base, no de un modelo instruido: no incorpora alineamiento conversacional ni formato de chat, y su uso previsto es la generacion de texto sin formato y el fine-tuning posterior. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base IBM Granite 3.0 8B) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun la model card de esta cuantizacion) |
| Tipos de cuantizacion | 4/6/8 bits mixtos, afin g=64, calibracion Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repo | 6,0 GB (pesos cuantizados: 5,99 GB) |
| Modelo base | ibm-granite/granite-3.0-8b-base (revision 4fad7f8a) |
| Libreria de inferencia | mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del IBM Granite 3.0 8B base: un transformer decoder-only denso de aproximadamente 8,17 mil millones de parametros. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original, por lo que esos extremos quedan como no disponibles.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el proceso de cuantizacion. Xylolabs aplica una cuantizacion afin mixta de 4, 6 y 8 bits con grupos de tamano 64, calibrada mediante el metodo Hessian OBS (Optimal Brain Surgeon), manteniendo normas, escalas y sesgos en BF16. El resultado se evalua con divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, y se publica junto a una variante de 8 bits (8,68 GB) para comparar el compromiso tamano/fidelidad.

## Capacidades

- Generacion de texto sin formato: al ser un modelo base, completa secuencias pero no sigue instrucciones ni mantiene un rol conversacional sin fine-tuning.
- Punto de partida para fine-tuning: adecuado para ajuste supervisado o LoRA sobre tareas concretas en equipos Apple.
- Razonamiento y codigo: capacidades heredadas del modelo base IBM Granite 3.0 8B; no se documentan evaluaciones especificas en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible en esta version base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria un modelo instruido o ajuste adicional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion nativa en Apple Silicon mediante MLX, con contexto de 32K segun la model card.

## Casos de uso

- Prototipado local en macOS: ejecutar un modelo de 8B en un MacBook Air o Mac mini de 16 GB con `mlx_lm.generate`, sin GPU dedicada ni servicios en la nube, para experimentar con generacion de texto.
- Fine-tuning de dominio: usar esta cuantizacion como referencia de comportamiento o como base para adaptadores LoRA en tareas de clasificacion, extraccion o redaccion tecnica, aprovechando la licencia Apache 2.0.
- Generacion de texto por lotes en local: procesar corpus pequenos (resumenes, normalizacion, completado de plantillas) en un Mac Studio con 64-128 GB, donde el modelo cabe holgadamente y el contexto de 32K permite documentos largos.
- Evaluacion de tecnicas de cuantizacion: servir como caso de estudio reproducible para comparar 4 bits OBS frente a 8 bits y BF16 usando las metricas KL y top-1 publicadas.
- Educacion e investigacion: analizar el efecto de la cuantizacion en la fidelidad de un transformer de 8B sin necesidad de infraestructura de datacenter.
- Desarrollo de aplicaciones offline: integrar generacion de texto en herramientas de escritorio para macOS que deban funcionar sin conexion, con pesos de 6 GB en disco.
- Baseline para pipelines de evaluacion: comparar el rendimiento de modelos ajustados contra esta referencia cuantizada en pruebas de regresion de calidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (esta) | 5,99 GB | 0,024944 | 92,05% | 0,020731 | 91,77% |
| MLX 8-bit | 8,68 GB | 0,000809 | 98,28% | 0,000948 | 98,11% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: los pesos ocupan 5,99 GB; con contexto de 32K y overhead de MLX, la model card indica que cabe desde 16 GB de memoria unificada.
- Equipos validados en la model card: MacBook Air y Mac mini con 16 GB; MacBook Pro y Mac mini con 24, 36 y 48 GB; MacBook Pro y Mac Studio con 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB. En todos los casos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, ya que el formato es MLX para Apple Silicon; para CUDA habria que recurrir a otra cuantizacion del modelo base.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon desde 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-4bit | 8,17B | 32K | MLX, 4/6/8 bits mixtos | Apache 2.0 | Objeto de esta ficha; 5,99 GB; top-1 92,05% |
| Xylolabs/granite-3.0-8b-base-MLX-8bit | 8,17B | 32K | MLX, 8 bits | Apache 2.0 | 8,68 GB; top-1 98,28%; mayor fidelidad, mas memoria |
| ibm-granite/granite-3.0-8b-base | 8,17B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; requiere mas memoria |
| Otras cuantizaciones GGUF del mismo base (llama.cpp) | 8,17B | no disponible | GGUF | Apache 2.0 | No evaluadas en la informacion disponible |

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: el acuerdo top-1 del 92,05% implica que aproximadamente 1 de cada 13 tokens predichos difiere del modelo BF16; en tareas sensibles a la precision puede degradar la calidad.
- Es un modelo base, no instruido: no responde a instrucciones ni mantiene formato de chat sin fine-tuning; no debe desplegarse directamente como asistente.
- Riesgo de alucinacion: inherente a un modelo de lenguaje sin alineamiento; la cuantizacion puede amplificarlo en dominios especializados.
- Idiomas: no se documenta la cobertura linguistica en esta ficha; no asumir soporte multilingue sin verificar el modelo base.
- Contexto: los 32K indicados corresponden a la model card de la cuantizacion; no se detalla el comportamiento en los extremos de la ventana.
- Licencia: Apache 2.0 permite uso comercial, pero el publicador de la cuantizacion es un tercero (Xylolabs), no IBM; conviene revisar los terminos del modelo base.
- Ecosistema: los pesos MLX solo se ejecutan de forma nativa en Apple Silicon; no son portables a CUDA sin reconversion.
- Soporte y mantenimiento: el repositorio tiene 67 descargas y 0 likes, lo que sugiere poca validacion comunitaria; la fecha de creacion indicada (2026-12-03) resulta atipica y conviene contrastarla.
- Sin datos de benchmarks de tareas: no hay evidencia publicada de rendimiento en MMLU, HumanEval o GSM8K para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
