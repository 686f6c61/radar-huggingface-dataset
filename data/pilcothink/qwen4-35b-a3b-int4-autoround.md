# Pilcothink/Qwen4-35B-A3B-int4-AutoRound

## Resumen

Qwen4-35B-A3B-int4-AutoRound es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por Pilcothink mediante Intel AutoRound sobre una unica GPU Intel Arc Pro B70. El checkpoint resultante emplea el esquema W4A16 (pesos de 4 bits, activaciones de 16 bits), simetrico y con tamano de grupo 128, empaquetado en formato AutoRound GPTQ. El objetivo es reducir el espacio en disco y los requisitos de memoria para permitir el despliegue del modelo base en hardware de gama profesional y consumer.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen-texto a texto, orientado a tareas de razonamiento, generacion de codigo y comprension de imagenes. La cuantizacion conserva practicamente intacta la precision del checkpoint original en las pruebas publicadas: la tasa de recuperacion supera el 99,5% en GSM8K, BoolQ y HellaSwag, y la puntuacion de tool calling incluso mejora ligeramente (92/100 frente a 91/100 del original).

La relevancia de esta ficha reside en que demuestra que un modelo MoE multimodal de gran tamano puede servirse en 4 bits con perdida de precision marginal, con un peso de 21,85 GB (excluyendo la tabla de embeddings n-gram) y con throughput medible en GPUs Intel Arc, DGX Spark y configuraciones duales de RTX 3090 Ti. Es una opcion practica para equipos que quieran desplegar Qwen4 en infraestructura no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), pipeline image-text-to-text |
| Parametros totales | 26.942.564.755 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el identificador A3B sugiere ~3B activos, sin confirmacion numerica en la informacion) |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio vLLM; limite nativo del modelo base no disponible |
| Tipos de cuantizacion | W4A16, simetrico, group size 128, empaquetado AutoRound GPTQ; KV cache FP8 en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AutoRound GPTQ packing), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B en la revision c06f0c1. La arquitectura subyacente es una mezcla de expertos (MoE) con capacidad multimodal image-text-to-text, etiquetada como qwen4_moe en el repositorio. El modelo incorpora una tabla de embeddings n-gram (engram) que se excluye del computo del tamano de pesos cuantizados: el peso neto sin esa tabla es de 21,85 GB (20,35 GiB), mientras que el repositorio completo ocupa 62,8 GB. Tambien soporta decodificacion especulativa mediante MTP (multi-token prediction) con `num_speculative_tokens` configurable, aunque su validacion en Arc B70 esta pendiente segun la model card.

El proceso de cuantizacion se realizo con Intel AutoRound sobre una unica Intel Arc Pro B70 de 32 GB usando PyTorch XPU. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta ficha es el propio pipeline de cuantizacion AutoRound W4A16 con group size 128, que permite mantener la precision con recuperaciones superiores al 99,5% en los benchmarks evaluados, ademas del soporte de carga lazy de safetensors para mantener la tabla n-gram mapeada a disco y enviar solo las filas solicitadas a la GPU.

## Capacidades

- Generacion de texto y razonamiento general, con resultados de 91,53% en MMLU-Redux 2.0 y 90,81% en HellaSwag tras la cuantizacion.
- Razonamiento matematico: 96,89% en GSM8K, con una recuperacion del 99,69% respecto al checkpoint original.
- Comprension de imagenes: el pipeline es image-text-to-text, por lo que acepta entradas multimodales de imagen y texto.
- Tool calling y function calling: puntuacion de 92/100 en tool-eval-bench v3.1.1, con 192/208 puntos y 91 casos superados de 100.
- Razonamiento multi-paso y uso en agentes, derivado de la capacidad de tool calling y del contexto de 32.768 tokens configurado.
- Decodificacion especulativa MTP: soportada a nivel de configuracion (`--speculative-config`), pendiente de validacion en Arc B70.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 32.768 tokens, suficiente para historiales largos y documentacion de soporte adjunta, con tool calling para consultar sistemas internos (pedidos, estado de cuenta).
- Generacion de codigo en produccion: la puntuacion de 92/100 en tool-eval-bench indica que puede integrarse en pipelines que invoquen herramientas externas (linters, ejecutores de tests, APIs de repositorio) y razonar sobre los resultados en varios pasos.
- Asistente multimodal de documentacion: al ser image-text-to-text, puede procesar capturas de pantalla, diagramas o documentos escaneados junto a instrucciones textuales para generar explicaciones o resumenes.
- Despliegue en infraestructura Intel Arc: el checkpoint esta pensado para servirse en una unica Arc Pro B70 de 32 GB con vLLM y KV cache FP8, lo que permite montar un endpoint de inferencia en hardware Intel sin GPUs NVIDIA.
- Servicio en DGX Spark: los datos de throughput (53-55 tokens/s en decode con W4A16 frente a 30-34 tokens/s del original) lo hacen viable para prototipos y entornos de desarrollo en esta plataforma.
- Evaluacion de agentes con herramientas: el modelo es adecuado como sujeto de pruebas en benchmarks de tool calling (tool-eval-bench) y para construir agentes que encadenen llamadas a funciones con contexto largo.
- Razonamiento matematico asistido: con 96,89% en GSM8K, puede emplearse en tutoria o resolucion de problemas aritmeticos de varios pasos en entornos educativos o de analisis.

## Benchmarks y rendimiento

Resultados de precision (EvalScope 1.15.0 contra endpoints vLLM, maximo de 8.192 tokens de salida, concurrencia 20):

| Benchmark | Metrica | Ejemplos | Qwen4-35B-A3B | W4A16-G128 | Recuperacion |
|---|---|---:|---:|---:|---:|
| MMLU-Redux 2.0 | Accuracy | 5.700 | no disponible | 91,53% (5.217) | no disponible |
| GSM8K | Accuracy | 1.319 | 97,19% (1.282) | 96,89% (1.278) | 99,69% |
| BoolQ | Accuracy | 3.270 | 91,31% (2.986) | 90,86% (2.971) | 99,50% |
| HellaSwag | Accuracy | 10.042 | 91,22% (9.160) | 90,81% (9.119) | 99,55% |

Tool calling (tool-eval-bench v3.1.1.dev12, vLLM 0.1.dev26393):

| Metrica | Qwen4-35B-A3B | W4A16-G128 |
|---|---:|---:|
| Puntuacion | 91/100 | 92/100 |
| Puntos obtenidos | 189/208 | 192/208 |
| Superados / parciales / fallidos | 90 / 9 / 5 | 91 / 10 / 3 |

Throughput (llama-benchy, prefill de 2.048 tokens, generacion de 256, media prefill/decode en tokens/s):

| Profundidad de contexto | Arc Pro B70 W4A16 | 2x RTX 3090 Ti W4A16 | DGX Spark original | DGX Spark W4A16 |
|---:|---:|---:|---:|---:|
| 0 | 302,38 / 33,10 | 6.129,31 / 193,69 | 1.858,30 / 34,64 | 3.750,00 / 54,31 |
| 1.024 | 459,89 / 35,95 | 4.869,55 / 197,31 | 1.706,04 / 30,61 | 4.044,94 / 54,41 |
| 4.096 | 568,90 / 39,66 | 5.380,86 / 196,30 | 1.834,20 / 30,96 | 4.333,57 / 53,45 |
| 8.192 | 595,30 / 40,44 | 5.000,84 / 203,03 | 1.899,87 / 32,67 | 4.247,79 / 54,74 |
| 16.384 | 578,92 / 36,83 | 5.259,58 / 189,99 | 1.868,65 / 32,90 | 4.273,40 / 53,24 |

## Requisitos de hardware

- VRAM estimada: el peso cuantizado sin tabla n-gram es de 21,85 GB, por lo que se necesita al menos esa cantidad mas la KV cache. Con KV cache FP8 y 2 GB reservados (`--kv-cache-memory-bytes 2147483648`) cabe en una GPU de 32 GB.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) como plataforma de referencia, DGX Spark, y configuraciones duales de RTX 3090 Ti (24 GB cada una) con offload de la tabla n-gram a SSD.
- Cabe en GPU consumer: si, en GPUs de 24 GB o mas siempre que se gestione el offload de la tabla n-gram (por ejemplo, 2x RTX 3090 Ti con offload SSD). En una unica GPU de 24 GB no se indica soporte.
- Opciones de despliegue: vLLM (build con soporte de Qwen4 MoE y AutoRound en el dispositivo objetivo), con `--trust-remote-code`, `--language-model-only`, `--safetensors-load-strategy lazy`, `--compilation-config '{"cudagraph_mode":"NONE"}'`, `--tensor-parallel-size 1`, `--max-model-len 32768`, `--kv-cache-dtype fp8`, `--enable-prefix-caching` y `--enable-chunked-prefill`. En CUDA con soporte de offload de disco: `--engram-config '{"disk_offload":true}'`.
- Latencia y throughput: en Arc Pro B70, decode de 33-40 tokens/s y prefill de 302-595 tokens/s segun profundidad. En DGX Spark W4A16, decode de 53-55 tokens/s. En 2x RTX 3090 Ti, decode de ~190-203 tokens/s y prefill de ~4.900-6.100 tokens/s.
- Decodificacion especulativa MTP: configurable con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, pendiente de validacion en B70.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B (original) | ~27B reales | no disponible | Apache 2.0 | safetensors BF16 | Precision de referencia; decode 30-34 tok/s en DGX Spark |
| Qwen4-35B-A3B-int4-AutoRound (esta ficha) | ~27B reales | 32.768 en ejemplo | Apache 2.0 | safetensors W4A16 | 21,85 GB sin tabla n-gram; decode 33-55 tok/s segun plataforma |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce una perdida de precision pequena pero medible: recuperacion del 99,50-99,69% en GSM8K, BoolQ y HellaSwag. En tareas sensibles a la precision numerica conviene validar contra el checkpoint original.
- El resultado de MMLU-Redux 2.0 del modelo original no esta disponible porque la ejecucion expiro antes de producir puntuacion, por lo que no se puede calcular la recuperacion en ese benchmark.
- La decodificacion especulativa MTP no esta validada en Arc Pro B70 para este checkpoint; su uso en produccion sobre esa plataforma es experimental.
- El ejemplo de servicio usa `--language-model-only`, es decir, inferencia de texto; el uso multimodal image-text-to-text requiere una configuracion de servicio distinta no documentada en la model card.
- La tabla de embeddings n-gram no esta incluida en el computo de 21,85 GB y requiere gestion explicita (carga lazy en XPU u offload a disco en CUDA). Omitir esta gestion puede provocar fallos de memoria.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion especifico ni limitaciones de contexto del modelo base en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales de uso y atribucion.
- El repositorio ocupa 62,8 GB, muy por encima del peso neto cuantizado, lo que condiciona el almacenamiento y la velocidad de carga inicial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-int4-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Intel AutoRound: https://github.com/intel/auto-round
