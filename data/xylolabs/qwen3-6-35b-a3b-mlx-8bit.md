# Xylolabs/Qwen3.6-35B-A3B-MLX-8bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX (Apple Silicon) de los pesos del modelo Qwen/Qwen3.6-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones de parametros activos por token. Lo publica Xylolabs, que se encarga de la conversion a MLX y de la cuantizacion; el modelo base es de Qwen.

La ficha incluye el drafter de decodificacion especulativa MTP (multi-token prediction) en 8 bits (`model-mtp.safetensors`, 905 MB), compatible con `mlx-lm` (desde la version 0.32.2) y con `oMLX` (a partir de 0.8.6rc1). El modelo piensa por defecto y permite desactivar ese modo con la plantilla de chat.

Es relevante porque el repo tiene 37,8 GB, la cuantizacion mas fiel de la familia publicada por Xylolabs, con una divergencia KL media frente a BF16 de 0,004650 en WikiText-2 y una concordancia top-1 del 97,48 %. Su licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6 MoE (tag `qwen3_5_moe`), transformer con mezcla de expertos |
| Parametros totales | ~35.000 millones (segun nombre del modelo; no verificado en el repo) |
| Parametros activos | ~3.000 millones (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (pesos MLX cuantizados); el repo contiene 8-bit y un drafter MTP 8-bit de 905 MB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` |
| Libreria | mlx (mlx-lm >= 0.32.2, oMLX >= 0.8.6rc1) |
| Tamano del repo | 37,8 GB |
| Tamano de la cuantizacion 8-bit | 37,73 GB |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Alcance | solo texto |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE) de ~35B parametros totales y ~3B activos, segun el nombre del repo. Xylolabs no entrena el modelo: convierte los pesos del original a formato MLX y los cuantiza a 8 bits, segun el `NOTICE` del repo. No hay informacion en la ficha sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, por lo que se indica "no disponible".

Innovaciones destacables documentadas: la publicacion incluye un drafter de 8 bits para decodificacion especulativa con MTP (`model-mtp.safetensors`, 905 MB, 44 tensores `language_model.mtp.*` extraidos del commit `345d467b11`), activable con `mtp_enabled = true` en oMLX. El modelo también soporta modo de razonamiento ("thinking") activado por defecto, desactivable con `{"enable_thinking": false}` en la plantilla de chat.

## Capacidades

- Generacion de texto en modo conversacional y de chat.
- Modo de razonamiento ("thinking") activado por defecto; permite responder directamente desactivandolo.
- Decodificacion especulativa opcional mediante drafter MTP en 8 bits (solo en oMLX >= 0.8.6rc1).
- Compatibilidad con `mlx_lm.generate` y `mlx_lm.chat` de mlx-lm.
- Capacidades multilingues: no detalladas en la ficha (idiomas "no disponibles").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas en la ficha; solo se describe su uso con agentes de codigo en el "Quickstart".
- Vision y audio: no; la ficha indica "text-only".

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX esta pensado para ejecutarse nativamente en GPU de Apple (serie M), lo que permite al desarrollador correr un MoE de 35B sin cloud.
- Asistentes de codigo en el escritorio: la ficha incluye un prompt de "Quickstart with agents" para que un agente de codigo instale y ejecute el modelo en mlx-lm, pensando en flujos de programacion asistida local.
- Generacion de respuestas con y sin razonamiento: sirve para probar el modo thinking en tareas complejas y desactivarlo cuando se necesita baja latencia en respuestas directas.
- Chat conversacional: con `mlx_lm.chat` y el modelo como chatbot local para desarrollo de prototipos de aplicaciones.
- Aceleracion mediante MTP: en oMLX >= 0.8.6rc1, se habilita el drafter MTP para reducir el coste de decodificacion en tareas de generacion larga.
- Comparativa de cuantizaciones: con las variantes 3, 4, 6 y 8 bits de la misma familia, permite elegir el punto de equilibrio entre tamano (de 17,4 GB a 37,7 GB) y fidelidad frente a BF16.
- Investigacion sobre cuantizacion MLX: la tabla de KL y concordancia top-1 publicada permite reproducir y comparar estudios de cuantizacion de MoE en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni el resto de benchmarks tipicos en la informacion disponible. La ficha solo publica metricas de fidelidad de la cuantizacion respecto a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,73 GB | 0,004650 | 97,48% | 0,005061 | 98,30% | 0,006632 | 97,31% |
| Xylolabs MLX 6-bit | 29,70 GB | 0,005390 | 97,17% | 0,005816 | 98,02% | 0,008581 | 96,85% |
| Xylolabs MLX 4-bit | 21,63 GB | 0,018223 | 94,534% | 0,019602 | 96,069% | 0,033360 | 94,157% |
| Xylolabs MLX 3-bit (<4,5 bits por peso) | 17,44 GB | 0,049861 | 90,91% | 0,049752 | 93,47% | 0,094646 | 90,19% |

Los datos completos estan en `BENCHMARKS.md` del repo.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: no disponible de forma verificada. El repo pesa 37,8 GB (la cuantizacion 8-bit ocupa 37,73 GB mas 0,9 GB de drafter MTP), por lo que el modelo en memoria unificada requiere al menos esa franja como referencia de tamaño de pesos.
- GPU recomendadas: no disponible en la ficha; el formato es MLX, orientado a Apple Silicon. No se detallan modelos concretos.
- Cabe en GPU de consumidor: el formato MLX no esta pensado para GPU NVIDIA de gama consumidora; no hay datos para afirmarlo. No se indica compatibilidad con GPUs consumer NVIDIA/AMD.
- Opciones de despliegue: `mlx-lm` (>= 0.32.2) mediante `mlx_lm.generate` y `mlx_lm.chat`; `oMLX` (>= 0.8.6rc1) con `omlx serve` y soporte opcional de MTP.
- Latencia y throughput: no disponibles. El uso de MTP speculative decoding se presenta como mejora de decodificacion, pero no se publican numeros de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Bres/rendimiento | Licencia | Formato |
|---|---:|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B-MLX-8bit | 37,73 GB | no disponible | KL 0,004650 WikiText-2, top-1 97,48% | apache-2.0 | MLX safetensors |
| Xylolabs Qwen3.6-35B-A3B-MLX-6bit | 29,70 GB | no disponible | KL 0,005390, top-1 97,17% | apache-2.0 | MLX safetensors |
| Xylolabs Qwen3.6-35B-A3B-MLX-4bit | 21,63 GB | no disponible | KL 0,018223, top-1 94,534% | apache-2.0 | MLX safetensors |
| Qwen/Qwen3.6-35B-A3B (base BF16) | ~35B parametros (~70 GB en BF16) | no disponible | no disponible | no disponible | safetensors |

No se comparan otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B activos ~3B) porque la informacion proporcionada no los incluye.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la ficha. El modelo base Qwen puede arrastrar sesgos no documentados, pero no se aporta informacion.
- Riesgo de alucinacion: no se documenta permisividad ni mitigaciones; el modo thinking activado por defecto puede incrementar el consumo de tokens antes de responder.
- Solo texto: la ficha indica explicitamente "text-only", sin vision ni audio.
- Limitacion de contexto: la longitud de contexto no esta especificada en la informacion disponible, por lo que no puede asumirse un valor concreto.
- Idiomas: no disponibles; no se garantiza cobertura mas alla de lo que indique el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y mantenimiento del aviso; revisar `NOTICE` y `LICENSE` en el repo.
- El formato MLX exige Apple Silicon y librerias compatibles (mlx-lm >= 0.32.2, oMLX >= 0.8.6rc1 para MTP); no es intercambiable con vLLM, llama.cpp, Ollama o TGI sin conversion adicional.
- La cuantizacion 8-bit introduce divergencia frente a BF16 (medida en las tablas KL), aunque pequeña; para tareas sensibles a precision conviene contrastar con BF16.
- El recuento de parametros del nombre (35B totales, 3B activos) no esta verificado en el repo, segun la propia advertencia de Hugging Face sobre el alcance del recuento.
- El drafter MTP solo se ha probado con oMLX >= 0.8.6rc1; su uso con mlx-lm u otros runtimes puede no estar soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `/BENCHMARKS.md` en el repo del modelo
