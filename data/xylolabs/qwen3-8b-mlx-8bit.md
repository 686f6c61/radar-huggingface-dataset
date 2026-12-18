# Xylolabs/Qwen3-8B-MLX-8bit

## Resumen

Xylolabs/Qwen3-8B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3-8B, empaquetada en formato MLX para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base Qwen3-8B es un transformer denso de 8.000 millones de parametros desarrollado por Alibaba Qwen, con soporte de modo de razonamiento ("thinking") y generacion directa. La version de Xylolabs preserva practicamente la distribucion de salida del modelo original en BF16: sobre WikiText-2 el KL de divergencia es 0.000602 con un 98.82% de acuerdo top-1, y en el conjunto de chat el KL es 0.000565 con 99.10% de top-1.

El repositorio ocupa 8.70 GB en disco y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La relevancia de esta variante es practica: permite ejecutar un modelo de 8B con perdida de calidad casi nula en Macs con memoria unificada, sin depender de CUDA ni de GPUs dedicadas. La model card no documenta el proceso de cuantizacion mas alla de indicar que se convirtieron los pesos a MLX y se cuantizaron en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B) |
| Parametros totales | 8B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-8B original. La model card de esta variante no describe la arquitectura del modelo base ni su proceso de entrenamiento; unicamente indica que los pesos se convirtieron a MLX y se cuantizaron en 8 bits, y que el modelo base es Qwen/Qwen3-8B. No se detalla el metodo de cuantizacion (por ejemplo, si es GPTQ, AWQ o cuantizacion de punto fijo propia), ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta ficha es la evaluacion de fidelidad frente a BF16: el autor publica metricas de divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, chat y held-out). El modelo "piensa" por defecto, es decir, activa el modo de razonamiento del Qwen3 base; se puede desactivar pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento activado por defecto ("thinking"), desactivable mediante configuracion de plantilla de chat.
- Capacidades heredadas del modelo base Qwen3-8B (codigo, matematicas, razonamiento) segun la documentacion del modelo original; no se detallan en esta model card.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.chat` en Macs con memoria unificada suficiente para 8.70 GB de pesos, sin GPU CUDA.
- Prototipado de asistentes conversacionales: usar `mlx_lm.chat` para conversaciones multi-turno con el modo thinking activado o desactivado segun se necesite razonamiento o respuesta directa.
- Evaluacion de calidad de cuantizacion: comparar el KL y el acuerdo top-1 de esta variante de 8 bits frente a las de 3, 4 y 6 bits del mismo autor para elegir el compromiso tamano/calidad.
- Desarrollo de aplicaciones con `mlx-lm==0.32.2`: integrar el modelo en scripts Python que usan la API de MLX para generacion de texto.
- Generacion de codigo y tareas tecnicas: aprovechar el modelo base Qwen3-8B, aunque esta variante no documenta benchmarks propios de codigo.
- Despliegue en entornos con restricciones de licencia: al ser Apache 2.0, se puede usar en productos comerciales sin obligaciones adicionales mas alla de las de la licencia.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a BF16 (no benchmarks de tarea como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.70 GB | 0.000602 | 98.82% | 0.000565 | 99.10% | 0.000502 | 99.06% |
| Xylolabs MLX 6-bit | 6.655 GB | 0.002370 | 97.91% | - | - | 0.001966 | 98.27% |
| Xylolabs MLX 4-bit | 4.716887 GB | 0.051408 | 89.490% | 0.035699 | 93.127% | 0.041108 | 91.873% |
| Xylolabs MLX 3-bit | 4.419 GB | 0.115225 | 86.42% | - | - | 0.096281 | 87.94% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 8.70 GB; hay que sumar la memoria del contexto y de activaciones, no cuantificada en la model card.
- GPU recomendadas: no aplica CUDA; el formato MLX esta pensado para Apple Silicon (M-series).
- Cabe en consumer GPU: no es el objetivo de este formato; para GPUs NVIDIA habria que usar otras variantes del modelo base (GGUF, safetensors estandar), no disponibles en esta ficha.
- Opciones de despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate` y `mlx_lm.chat`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL / top-1) | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-8bit | 8B (base) | no disponible | 0.000602 / 98.82% (WikiText-2) | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-8B-MLX-6bit | 8B (base) | no disponible | 0.002370 / 97.91% (WikiText-2) | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-8B-MLX-4bit | 8B (base) | no disponible | 0.051408 / 89.490% (WikiText-2) | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-8B-MLX-3bit | 8B (base) | no disponible | 0.115225 / 86.42% (WikiText-2) | Apache 2.0 | MLX safetensors |

Las alternativas comparadas son las otras cuantizaciones del mismo autor sobre el mismo modelo base. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base Qwen3-8B puede alucinar como cualquier LLM.
- Limitaciones de contexto e idioma: no documentadas en esta model card; habria que consultar la del modelo base Qwen/Qwen3-8B.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el autor indica que la licencia esta copiada en `LICENSE` y que el proceso de conversion y cuantizacion se describe en `NOTICE`.
- Caveat importante: el formato MLX solo es ejecutable con `mlx-lm` en Apple Silicon; no es directamente compatible con ecosistemas CUDA (vLLM, TGI, llama.cpp).
- El recuento de parametros del repositorio no esta verificado; el tamano de 8B procede del nombre del modelo base.
- El modelo activa el modo thinking por defecto, lo que incrementa la longitud de las respuestas si no se desactiva explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
