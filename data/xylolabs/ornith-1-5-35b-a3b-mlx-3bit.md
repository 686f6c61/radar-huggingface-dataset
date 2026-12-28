# Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit

## Resumen

Ornith-1.5-35B-A3B-MLX-3bit es una cuantizacion de 3 bits del modelo Ornith-1.5-35B-A3B (ornith-ai), empaquetada en formato MLX por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, derivado de Qwen3.5 y Gemma4 y desarrollado con un bucle de autoaprendizaje que optimiza conjuntamente la generacion de tareas, la construccion del andamiaje de evaluacion y la generacion de rollouts mediante aprendizaje por refuerzo.

Esta variante cuantizada con observacion (OBS) pesa 17,601 GB en disco, frente a los 22,298 GB de la version 4-bit y los 37,734 GB de la 8-bit, lo que la hace apta para equipos con memoria unificada limitada. La model card reporta una divergencia de Kullback-Leibler de 0,108708 y una tasa de coincidencia top-1 del 86,13% frente al modelo BF16, con un coste de precision notable pero acotado. La relevancia del modelo radica en su rendimiento en tareas de codigo y agenticas con solo ~3B de parametros activos, y en la existencia de un drafter MTP de 8 bits (905 MB) para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo Qwen3.5, etiqueta qwen3_5_moe) |
| Parametros totales | ~35B (sin verificar por el recuento de parametros) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX (pesos afines, cuantizacion OBS); existen 4-bit, 6-bit y 8-bit MLX del mismo modelo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); drafter MTP opcional en model-mtp.safetensors (905 MB, 8-bit) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos con ~35B parametros totales y activacion de ~3B por token, heredada de Qwen3.5 (licencia Apache-2.0) y Gemma4 con entrenamiento adicional continuado, mid-training y post-training. La novedad de Ornith-1.5 respecto a Ornith-1.0 es el bucle de autoaprendizaje ampliado: en lugar de tareas fijas curadas por humanos, el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias para resolverlas y mejora la politica mediante aprendizaje por refuerzo, con diseno conjunto de la recompensa de tarea, andamiaje y rollout.

La cuantizacion a 3 bits se realizo con observacion (OBS) sobre el checkpoint 10fbf86fed7e, es decir, por debajo de 4,5 bits por peso. La evaluacion de precision se hizo en NVIDIA H200 con PyTorch, desnecesitando los pesos afines MLX y comparando contra BF16. No hay datos publicados sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Codigo y tareas agenticas: la model card del modelo base afirma que supera a Qwen 3.6-35B en todos los benchmarks de codigo y agenticos.
- Razonamiento de varios pasos y ejecucion de tareas agenticas.
- Decodificacion especulativa con MTP (multi-token prediction) en oMLX >= 0.8.6rc1, activando mtp_enabled = true.
- Compatibilidad con mlx-lm para inferencia en Apple Silicon.
- Capacidades multilingues: no disponible.
- Vision, audio y tool calling: no documentados en la informacion disponible.

## Casos de uso

- Asistente de programacion local en Mac con Apple Silicon: el modelo cabe en equipos de 32 GB de memoria unificada con la cuantizacion de 3 bits (17,601 GB), lo que permite ejecutar un MoE de 35B sin GPU dedicada y usar la decodificacion especulativa MTP para reducir latencia.
- Agentes de codigo en pipelines de desarrollo: el modelo base esta optimizado para tareas agenticas y codigo, y su activacion de ~3B parametros por token reduce el coste de generacion en rollouts multi-paso.
- Evaluacion rapida de modelos en memoria limitada: al ser 2,5 veces menor que la variante 8-bit, permite probar el comportamiento del modelo en portatiles con 16-24 GB antes de decidir una cuantizacion mayor.
- Generacion de texto conversacional de baja latencia en local: con mlx-lm se puede lanzar via CLI o integrar en aplicaciones de escritorio macOS sin servicios externos.
- Prototipado de herramientas internas con requisitos de privacidad: al ejecutarse integramente en local con licencia MIT, no envia datos a terceros.
- Comparacion de precision entre cuantizaciones: los ficheros BENCHMARKS.md del repo incluyen KL y top-1 para 3, 4, 6 y 8 bits sobre WikiText-2, chat y texto reservado, util para elegir el equilibrio precision/memoria en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del repo cuantizado publica metricas de fidelidad respecto al modelo BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---|---|---|---|---|---|---|
| Xylolabs MLX 3-bit | 17,601 | 0,108708 | 86,13% | 0,082174 | 89,66% | 0,114123 | 86,49% |
| Xylolabs MLX 4-bit | 22,298 | 0,045724 | 90,73% | 0,035178 | 93,41% | 0,043632 | 91,73% |
| Xylolabs MLX 6-bit | 29,074 | 0,026272 | 92,89% | 0,018060 | 95,30% | 0,020137 | 93,98% |
| Xylolabs MLX 8-bit | 37,734 | 0,022047 | 93,62% | 0,013537 | 95,94% | 0,016231 | 94,55% |

Medido en NVIDIA H200 con PyTorch (desnecesitando pesos afines MLX) frente a BF16; la nota indica que 3 bits esta por debajo de 4,5 bpw y esta destinado a configuraciones con memoria limitada.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 17,601 GB de pesos en disco; en ejecucion se suma la cache KV (no disponible su tamano, depende del contexto).
- Equipos objetivo: Apple Silicon con memoria unificada; no apto para GPU consumer con menos de ~20 GB por el tamano de pesos.
- GPU recomendadas del autor para medicion de precision: NVIDIA H200 (solo para evaluacion, no inferencia MLX).
- Despliegue: mlx-lm (CLI mlx_lm.generate), oMLX >= 0.8.6rc1 (servidor omlx serve) con MTP opcional. No es compatible con vLLM, llama.cpp ni Ollama, al ser formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-3bit | ~35B totales / ~3B activos | no disponible | KL 0,108708 y top-1 86,13% frente a BF16 (WikiText-2) | MIT | Hugging Face, mlx-lm |
| Xylolabs Ornith-1.5-35B-A3B-MLX-8bit | ~35B / ~3B | no disponible | KL 0,022047 y top-1 93,62% frente a BF16 | MIT | Hugging Face, mlx-lm |
| Ornith-1.5-35B-A3B (BF16, base) | ~35B / ~3B | no disponible | Referencia; supera a Qwen 3.6-35B en codigo y agentico segun la model card | MIT | Hugging Face |
| Qwen3.6-35B-A3B | ~35B / ~3B | no disponible | Por debajo de Ornith-1.5-35B-A3B en codigo y agentico segun el autor | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada la fidelidad: KL de 0,108708 frente a 0,022047 en 8-bit y top-1 de 86,13% frente a 93,62%, aproximadamente 7,5 puntos porcentuales menos de coincidencia en WikiText-2.
- La nota del autor indica que esta por debajo de 4,5 bits por peso y esta pensada para entornos con memoria limitada; para produccion conviene evaluar 4-bit o superior.
- Solo ejecutable con mlx-lm u oMLX en Apple Silicon; no hay conversion a GGUF ni soporte en vLLM, TGI o llama.cpp documentados.
- La longitud de contexto, los idiomas soportados y las capacidades de tool calling no estan documentados en la informacion disponible.
- Los benchmarks de tarea del modelo base no se han publicado en la informacion consultada; las afirmaciones de superioridad frente a Qwen 3.6-35B y Gemma 4-31B provienen del propio autor.
- El recuento de parametros no esta verificado por la plataforma; no deben inferirse tamano de pesos ni VRAM a partir de el.
- El modelo base se construye sobre Qwen3.5 (Apache-2.0); la licencia MIT del derivado no elimina las obligaciones de la licencia upstream, recogidas en UPSTREAM_QWEN_LICENSE y NOTICE.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Blog de Ornith: https://deep-reinforce.com/ornith.html
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
