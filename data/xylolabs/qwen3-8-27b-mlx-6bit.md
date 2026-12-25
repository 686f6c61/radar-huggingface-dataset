# Xylolabs/Qwen3.8-27B-MLX-6bit

## Resumen
Xylolabs/Qwen3.8-27B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo Qwen/Qwen3.8-27B de Qwen. Se publica como pesos solo de texto (`image-text-to-text` segun la etiqueta de pipeline) para su uso con `mlx-lm` y `oMLX` en Apple Silicon. El repo ocupa 22,4 GB e incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 500 MB) para decodificacion especulativa.

El modelo base es un modelo denso de 27B con codificador de vision nativo, 64 capas, dimension oculta de 5120 y un layout hibrido de atencion lineal (Gated DeltaNet) y atencion con compuerta. Qwen3.8 se presenta como la generacion mas capaz de la familia abierta de Qwen, con mejoras en codigo, tareas profesionales, investigacion y tareas agente de horizonte largo, ademas de control flexible del modo de razonamiento.

La relevancia de esta ficha esta en que permite ejecutar un modelo de 27B con vision en equipos Apple Silicon con alrededor de 22,4 GB de pesos, manteniendo segun el autor un 97,3% de acuerdo top-1 con BF16 en WikiText-2 y un 7/7 en respuestas evaluadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Gated DeltaNet (atencion lineal) y Gated Attention, mas codificador de vision. Layout: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27B (modelo base); tamano del repo cuantizado: 22,357 GB |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la version alojada en Qwen Cloud anuncia 1M por defecto) |
| Tipos de cuantizacion | 6 bits por peso (MLX), con OBS y reconstruccion por bloques; drafter MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` |

Datos adicionales del modelo base: dimension oculta de 5120, embedding de tokens de 248.320 (con padding), 64 capas, 48 cabezas de atencion lineal para V y 16 para QK en Gated DeltaNet (dimension de cabeza no disponible en el extracto).

## Arquitectura y entrenamiento
El modelo base es un lenguaje causal con codificador de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento) segun la model card de Qwen. La columna vertebral combina capas de Gated DeltaNet, una atencion lineal recurrente, con capas de Gated Attention clasica en una proporcion de 3 a 1, agrupadas en 16 bloques. Esta mezcla reduce el coste de atencion en contextos largos frente a un transformer completamente cuadratico. El modelo tiene 27B de parametros densos, 64 capas y hidden dimension de 5120.

La cuantizacion a 6 bits la realiza Xylolabs sobre los pesos convertidos a MLX, usando OBS (quantization con correccion por segundo orden) y reconstruccion por bloques, segun la seccion de licencia y avisos. El sistema de razonamiento se controla mediante plantilla de chat: el modo think esta activo por defecto, se puede desactivar por peticion con `enable_thinking`, y se puede ajustar la profundidad con `reasoning_effort` y conservar el razonamiento historico con `preserve_thinking`. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades
- Generacion de texto y razonamiento con modo think activado por defecto y controlable por peticion (`enable_thinking`, `reasoning_effort`, `preserve_thinking`).
- Comprension nativa de imagenes y videos en el modelo base, incluidos diagramas STEM, documentos y videos de hasta una hora, aunque estos pesos MLX se distribuyen como pesos solo de texto.
- Programacion y tareas profesionales, con mejoras declaradas en codigo e investigacion respecto a Qwen3.5 y Qwen3.6.
- Ejecucion agente: planificacion autonoma y manejo de retroalimentacion del entorno para tareas multi-paso de horizonte largo.
- Cuantizacion 6-bit y decodificacion especulativa MTP en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.
- Compatibilidad declarada con `mlx-lm==0.32.2`, `oMLX` y la libreria MLX; el modelo base admite tambien Transformers, vLLM, SGLang y TokenSpeed en su formato original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente de programacion local en Mac Apple Silicon: usar `mlx_lm.chat --model Xylolabs/Qwen3.8-27B-MLX-6bit` para revision de codigo, generacion y explicacion de parches sin depender de la nube, gracias a que el modelo base incluye mejoras especificas en tareas de codigo.
- Agentes de desarrollo con varios pasos: el modelo esta disenado para planificacion autonoma y para incorporar retroalimentacion del entorno, lo que permite bucles de edicion-ejecucion-prueba en pipelines locales.
- Razonamiento con presupuesto ajustable: en tareas que requieren analisis profundo se activa `reasoning_effort` alto; en consultas rutinarias se desactiva con `enable_thinking: false` para ahorrar tokens y latencia.
- Investigacion y trabajo profesional asistido: redaccion tecnica, sintesis de informes y analisis de documentos en local, con la ventaja de privacidad al no salir de la maquina.
- Despliegue con decodificacion especulativa: en `oMLX >= 0.8.6rc1` se activa el drafter MTP de 8 bits (500 MB) para reducir la latencia en generaciones largas.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas KL y top-1 frente a BF16 por tamano (8, 6, 4 y 3 bits), util para elegir el compromiso calidad-memoria en un Apple Silicon concreto.
- Prototipado de aplicaciones multimodal: aunque estos pesos son solo de texto, el modelo base Qwen3.8-27B entiende imagenes y videos, por lo que los prompts y configuraciones pueden migrarse a la version completa cuando se necesite vision.

## Benchmarks y rendimiento
Las unicas metricas publicadas son de fidelidad de la cuantizacion frente a BF16, medidas por Xylolabs en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,080 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% | 7/7 |
| **MLX 6-bit** | 22,357 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% | 7/7 |
| MLX 4-bit | 15,633 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% | 7/7 |
| MLX 3-bit | 13,901 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% | 6/7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible.

## Requisitos de hardware
- Pesos del repo: 22,4 GB en 6 bits, mas unos 500 MB del drafter MTP opcional. La memoria unificada necesaria debe sumar el margen para la KV cache y la activacion; no se publica una cifra exacta de VRAM.
- Entorno previsto: Apple Silicon con MLX (`mlx-lm` y `oMLX`); el autor midio la precision en NVIDIA H200, pero este repo no esta pensado para CUDA.
- Cabe en equipos consumer de Apple con al menos 32 GB de memoria unificada de forma holgada en 6 bits; con menos memoria convendrian las variantes de 4 bits (15,6 GB) o 3 bits (13,9 GB) del mismo autor.
- Opciones de despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.
- Latencia y throughput: no disponibles; el drafter MTP de 8 bits tiene como objetivo acelerar la generacion mediante decodificacion especulativa.

## Comparativa con modelos similares
| Modelo | Parametros | Tamano pesos | Contexto | Benchmarks de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B densos | 22,357 GB | no disponible | solo fidelidad KL/top-1 | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B densos | 29,080 GB | no disponible | KL 0,000384 en WikiText-2 | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B densos | 15,633 GB | no disponible | KL 0,024419 en WikiText-2 | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen3.8-27B (BF16) | 27B densos | no disponible | no disponible (1M en Qwen Cloud) | referencia de la cuantizacion | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |

## Limitaciones y advertencias
- Estos pesos son solo de texto segun la model card; las capacidades de vision y video del modelo base no estan incluidas.
- La cuantizacion de 6 bits introduce una perdida medible frente a BF16: KL de 0,001938 en WikiText-2 y acuerdo top-1 del 97,3%, por debajo del 8 bits (99,2%) y muy por encima del 4 bits (92,2%).
- El modo think esta activo por defecto, lo que aumenta la latencia y el consumo si no se desactiva con `enable_thinking: false`.
- El drafter MTP requiere `oMLX >= 0.8.6rc1`; en `mlx-lm` no se usa.
- La longitud de contexto, los idiomas soportados y el rendimiento en tareas estandar no estan documentados en la informacion disponible; conviene validarlos antes de produccion.
- El recuento de parametros se marca como no verificado y no debe usarse para inferir tamano de pesos ni memoria.
- Riesgo de alucinacion, sesgos y restricciones adicionales: no documentados; la licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variantes del mismo autor: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit , https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit , https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Pagina de Qwen Cloud para Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
