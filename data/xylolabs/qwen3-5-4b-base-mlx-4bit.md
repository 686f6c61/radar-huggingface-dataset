# Xylolabs/Qwen3.5-4B-Base-MLX-4bit

## Resumen

Qwen3.5-4B-Base-MLX-4bit es una cuantizacion en 4 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs en formato MLX para ejecucion en Apple silicon. El repositorio contiene pesos de 2,51 GB y se distribuye como base model (no instruct), pensado para inferencia de texto mediante `mlx-lm` y `oMLX`.

La relevancia practica de esta ficha es que permite ejecutar un modelo de 4 mil millones de parametros en memoria unificada de Apple silicon con un peso de 2,5 GB, manteniendo una fidelidad de top-1 del 90,35% en WikiText-2 respecto a la referencia BF16. La model card declara el pipeline como `image-text-to-text`, aunque el propio autor indica que se trata de pesos de un modelo de texto.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio incluye un drafter MTP en 8 bits para decodificacion especulativa en oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); existe version 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2,51 GB; drafter MTP en `model-mtp.safetensors` (140 MB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. Se trata de una cuantizacion post-entrenamiento del modelo Qwen/Qwen3.5-4B-Base, que conserva la arquitectura del original y solo modifica la precision de los pesos. El autor declara que los cambios respecto al original se listan en el fichero `NOTICE`.

El repositorio incluye un drafter MTP (multi-token prediction) en 8 bits con 29 tensores `language_model.mtp.*`, destinado a decodificacion especulativa en `oMLX >= 0.8.6rc1` mediante la opcion `mtp_enabled = true`. Este drafter ocupa 140 MB y se anade a los 2,51 GB de los pesos principales.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin ajuste instructivo).
- Razonamiento y generacion de codigo: no verificable a partir de la informacion disponible, ya que no hay benchmarks de tarea publicados en la model card.
- Soporte de tool calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Multilingue: no disponible; la model card no enumera idiomas.
- Decodificacion especulativa mediante drafter MTP en oMLX.
- El pipeline declarado es `image-text-to-text`, pero el autor describe los pesos como de modelo de texto; no se documenta soporte real de vision.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el modelo cabe en 2,5 GB de memoria unificada y se ejecuta con `mlx_lm.generate`, adecuado para prototipos y pruebas en portatiles con 16 GB o mas de RAM.
- Fine-tuning y adaptacion como base model: al ser un modelo base, sirve como punto de partida para ajuste supervisado en tareas especificas, con menos requisitos de memoria que la version BF16.
- Generacion de texto en aplicaciones de escritorio: integrable en herramientas macOS que usan MLX como backend de inferencia sin depender de la nube.
- Evaluacion de cuantizacion: util para comparar el impacto de 4 bits frente a 8 bits con las metricas KL y top-1 publicadas.
- Servicio local con contexto de 32K: adecuado para tareas de resumen o analisis de documentos largos en local, siempre que se acepte la perdida de fidelidad del 4 bits.
- Banco de pruebas para decodificacion especulativa: el drafter MTP incluido permite medir aceleracion en oMLX frente a generacion estandar.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16, no benchmarks de tarea (MMLU, HumanEval, GSM8K no estan disponibles).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,51 GB | 0,029900 | 90,35% | 0,033316 | 90,46% |
| Xylolabs MLX 8-bit | 4,61 GB | 0,000775 | 97,77% | 0,000784 | 98,19% |

La cuantizacion 4-bit pierde aproximadamente 7,4 puntos de top-1 en WikiText-2 respecto a la 8-bit, con una divergencia KL dos ordenes de magnitud mayor.

## Requisitos de hardware

- VRAM/memoria unificada: alrededor de 2,5 GB para los pesos 4-bit; el consumo real depende del contexto y del runtime.
- Hardware objetivo: Apple silicon con memoria unificada. La model card cita configuraciones de 128 GB, 256 GB y 512 GB, aunque el modelo cabe en equipos con mucha menos memoria.
- GPU consumer: no aplica directamente; MLX esta orientado a Apple silicon. No se documenta soporte para GPU NVIDIA.
- Despliegue: `mlx-lm` y `oMLX` (con soporte de drafter MTP desde 0.8.6rc1). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Base MLX 4-bit | 4B | 32K | MLX safetensors, 2,51 GB | Apache-2.0 | KL 0,0299; top-1 90,35% (WikiText-2) |
| Xylolabs Qwen3.5-4B-Base MLX 8-bit | 4B | 32K | MLX safetensors, 4,61 GB | Apache-2.0 | KL 0,000775; top-1 97,77% (WikiText-2) |
| Qwen/Qwen3.5-4B-Base (BF16) | 4B | no disponible | safetensors | Apache-2.0 | Referencia BF16 |

No se dispone de datos publicados en la model card para comparar con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no esta alineado para seguir instrucciones ni para conversacion directa sin ajuste adicional.
- La cuantizacion 4-bit reduce la fidelidad de forma notable frente a 8 bits (top-1 90,35% frente a 97,77% en WikiText-2).
- No se documentan sesgos conocidos ni riesgo de alucinacion medido.
- No se enumeran idiomas soportados; el rendimiento multilingue no esta verificado.
- El pipeline declarado (`image-text-to-text`) no se corresponde con lo que describe el autor (pesos de texto); no asumir capacidades de vision.
- El soporte esta restringido al ecosistema MLX (Apple silicon); no hay pesos GGUF ni integracion documentada con otros runtimes.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia Apache-2.0: uso comercial permitido, con obligacion de conservar avisos y NOTICE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
