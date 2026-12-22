# Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit

## Resumen

Ornith-1.5-35B-A3B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo Ornith-1.5-35B-A3B, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por ornith-ai. La cuantizacion la realiza Xylolabs mediante tecnicas de optimizacion OBS (one-shot layer-wise) para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base activa aproximadamente 3B parametros por token sobre un total de 35B, lo que permite inferencia eficiente en equipos con memoria limitada.

El modelo base Ornith-1.5 se presenta como una evolucion de Ornith-1.0 (construido sobre Qwen3.5 y Gemma4) que amplia el bucle de auto-mejora: genera nuevas tareas de entrenamiento, descubre estrategias de resolucion y optimiza la politica mediante aprendizaje por refuerzo. Segun la model card, supera a Qwen3.6-35B-A3B en benchmarks de codigo y agenticos, y a modelos densos como Gemma-4-31B y Muse-Glimmer-30B en codigo agentico.

Esta variante concreta de 3 bits ocupa 17,6 GB en disco y esta pensada para configuraciones con memoria restringida, con una perdida de calidad medida frente a BF16 (KL de 0,109 en WikiText-2 y 86,13% de acuerdo top-1). Se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (family Qwen3.5, tag `qwen3_5_moe`) |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B por token (segun model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX (OBS); existen variantes 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base Apache-2.0, Qwen3.5) |
| Formato de pesos | safetensors (MLX), repo de 17,6 GB; drafter MTP opcional de 905 MB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token, segun la model card. La familia Ornith-1.5 se construye sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales. La innovacion principal declarada es un bucle de auto-mejora end-to-end que optimiza conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo, en lugar de depender de un conjunto fijo de tareas curadas manualmente. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion de esta variante se realiza con OBS (one-shot layer-wise) sobre los pesos del checkpoint `10fbf86fed7e` del modelo base, para la libreria `mlx-lm`. El repositorio incluye un drafter MTP (multi-token prediction) en 8 bits de 905 MB (44 tensores `language_model.mtp.*`) que permite decodificacion especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. La evaluacion de fidelidad de la cuantizacion se realizo en NVIDIA H200 con `mlx-lm` frente a BF16.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Razonamiento y resolucion de tareas complejas, con enfasis declarado en codigo y tareas agenticas.
- Codigo y tareas de programacion: la model card del base indica superioridad frente a Qwen3.6-35B-A3B en benchmarks de codigo y agenticos.
- Soporte de agentes y razonamiento multi-paso (segun la descripcion del modelo base).
- Decodificacion especulativa mediante drafter MTP opcional (multi-token prediction).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local en Apple Silicon: con 17,6 GB de pesos en 3 bits y ~3B parametros activos, el modelo puede ejecutarse en equipos con memoria unificada limitada (por ejemplo, Mac con 24-32 GB) usando `mlx-lm`, ofreciendo generacion de codigo y razonamiento sin depender de la nube.
- Agentes autonomos de desarrollo: la model card del base declara rendimiento superior en benchmarks agenticos frente a Qwen3.6-35B-A3B y modelos densos como Gemma-4-31B; puede usarse como motor de agentes multi-paso en pipelines de CI/CD o tareas de reparacion de codigo.
- Prototipado rapido en portatiles Mac: la integracion directa con `mlx_lm.generate` y `omlx serve` permite levantar un servidor de inferencia local con un solo comando, adecuado para entornos de investigacion y demos.
- Evaluacion de cuantizacion y fidelidad: el repositorio publica metricas KL y top-1 frente a BF16, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion a 3 bits en modelos MoE.
- Generacion de texto conversacional en aplicaciones con restricciones de memoria: el modelo esta explicitamente orientado a "memory-limited setups" (por debajo de 4,5 bpw), por lo que encaja en asistentes locales con presupuesto de RAM ajustado.
- Decodificacion acelerada con MTP: en `oMLX >= 0.8.6rc1`, activando el drafter MTP incluido, se puede reducir la latencia de generacion en entornos Apple Silicon con memoria limitada.
- Experimentacion con RL y auto-mejora: el modelo base forma parte de la linea Ornith de auto-mejora end-to-end, relevante para investigadores que estudian generacion de tareas y rollouts con recompensa.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion (medidas en NVIDIA H200 con `mlx-lm` frente a BF16) para las variantes MLX de Xylolabs:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit (esta) | 17,601 | 0,108708 | 86,13% | 0,082174 | 89,66% | 0,114123 | 86,49% | 38/40 (BF16 38/40) |
| MLX 4-bit | 22,298 | 0,045724 | 90,73% | 0,035178 | 93,41% | 0,043632 | 91,73% | 7/7 (7-prompt) |
| MLX 6-bit | 29,074 | 0,026272 | 92,89% | 0,018060 | 95,30% | 0,020137 | 93,98% | 7/7 (7-prompt) |
| MLX 8-bit | 37,734 | 0,022047 | 93,62% | 0,013537 | 95,94% | 0,016231 | 94,55% | 7/7 (7-prompt) |

La model card del modelo base menciona comparativas frente a Ornith-1.0-35B-A3B, Qwen3.6-35B-A3B, Gemma-4-31B, Muse-Glimmer-30B y Qwen3.5-397B en benchmarks de codigo y agenticos, pero los valores numericos de esa tabla no estan disponibles en la informacion proporcionada. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) con cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 17,6 GB en disco en 3 bits; el modelo base activa ~3B parametros por token, por lo que la inferencia requiere cargar los pesos completos en memoria unificada (del orden de 18-20 GB con overhead). No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (M-series). La evaluacion de fidelidad se realizo en NVIDIA H200 con `mlx-lm`, pero el despliegue objetivo es hardware Apple.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada de 24 GB o superior (estimacion basada en el tamano del repo; no confirmada en la informacion disponible). En GPUs NVIDIA consumer no es el formato nativo.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` (`omlx serve`) con soporte de decodificacion especulativa MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible. La decodificacion especulativa MTP puede reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-3bit (esta) | 35B | ~3B | no disponible | MIT | Hugging Face, MLX |
| Ornith-1.5-35B-A3B (base) | 35B | ~3B | no disponible | MIT (segun esta ficha) | Hugging Face |
| Qwen3.6-35B-A3B | 35B (segun nombre) | no disponible | no disponible | no disponible | no disponible |
| Gemma-4-31B | 31B (denso) | 31B | no disponible | no disponible | no disponible |
| Muse-Glimmer-30B | 30B (denso) | 30B | no disponible | no disponible | no disponible |

La model card del base afirma que Ornith-1.5-35B-A3B supera a Qwen3.6-35B-A3B en todos los benchmarks de codigo y agenticos, y a Gemma-4-31B y Muse-Glimmer-30B "por amplios margenes" en codigo agentico. Los valores numericos de esas comparativas no estan disponibles en la informacion proporcionada. Dentro de la propia familia, las variantes 4-bit, 6-bit y 8-bit de Xylolabs ofrecen mayor fidelidad a costa de mayor tamano (22,3, 29,1 y 37,7 GB respectivamente).

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad medible: KL de 0,109 en WikiText-2 y 86,13% de acuerdo top-1 frente a BF16, inferior a las variantes 4/6/8-bit. La model card la recomienda solo para entornos con memoria limitada.
- El recuento de parametros (35B totales, ~3B activos) proviene del nombre y de la model card del base; la informacion de Hugging Face advierte que el recuento no esta verificado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, requiere verificacion en produccion.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Licencia MIT para esta cuantizacion, pero el modelo base se construye sobre Qwen3.5 (Apache-2.0) y Gemma4; deben revisarse los avisos `UPSTREAM_QWEN_LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- El formato MLX limita el despliegue a ecosistema Apple; para GPUs NVIDIA u otros entornos seria necesario usar el modelo base en otro formato.
- La decodificacion especulativa MTP requiere `oMLX >= 0.8.6rc1` y el drafter incluido; no esta disponible en `mlx-lm` estandar segun la informacion proporcionada.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Ornith: https://deep-reinforce.com/ornith.html
- Blog Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
