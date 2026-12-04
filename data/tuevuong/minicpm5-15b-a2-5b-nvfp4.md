# tuevuong/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una version cuantizada en NVFP4 del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture-of-Experts disperso con 15.000 millones de parametros totales y 2.500 millones activos por token. La cuantizacion la ha producido el usuario tuevuong mediante PTQ con llm-compressor, aplicando el esquema NVFP4 (W4A4, formato E2M1 con escalas FP8-E4M3 por bloque de 16 elementos) nativo de los Tensor Cores de las GPU Blackwell. El objetivo es reducir el checkpoint de unos 30 GB en BF16 a 9,7 GB y permitir inferencia completa en una unica RTX 5070 Ti de 16 GB.

El modelo base, desarrollado por OpenBMB, emplea 28 capas con atencion GQA (32 cabezas Q, 2 KV, head_dim 128, atencion con compuerta) y 160 expertos enrutados por capa con top-16 routing mas un experto compartido. La ventana de contexto nativa alcanza 524.288 tokens, aunque la configuracion de servicio documentada la limita a 16.384. La licencia es Apache-2.0 tanto en el modelo base como en esta cuantizacion.

La relevancia de esta ficha reside en que demuestra un caso practico de despliegue de un MoE de 15B en hardware de consumo Blackwell, con velocidades de decodificacion medidas de 150-185 tok/s y un uso de VRAM de aproximadamente 14,4 de 16,3 GiB. Es una referencia util para quienes necesitan servir modelos grandes en una sola GPU consumer sin renunciar a tool calling ni a modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (transformer MoE disperso) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B |
| Longitud de contexto | 524.288 tokens nativos; 16.384 en la configuracion de servicio |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1) con escalas FP8-E4M3 por bloque de 16; modulos criticos en BF16 y router en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (`nvfp4-pack-quantized`) + BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de 28 capas: la capa 0 usa un MLP denso y las capas 1 a 27 son capas MoE con 160 expertos enrutados cada una, routing top-16 mas un experto compartido y un tamano intermedio de experto de 512. La dimension oculta es 2048 y el vocabulario de 130.560 tokens. La atencion es GQA con 32 cabezas de consulta y 2 de clave/valor, head_dim 128 y compuerta de atencion. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

Sobre esta base, la cuantizacion se realizo como PTQ de un solo paso con llm-compressor, usando 32 muestras de 2048 tokens del dataset mlabonne/open-perfectblend y exponiendo los 160 expertos de cada capa al proceso de calibracion (`moe_calibrate_all_experts`). Se cuantizan a NVFP4 los expertos enrutados, el experto compartido y el MLP denso de la capa 0 (unos 13B parametros, con compresion de pesos de 3,9x); la atencion, el router y los embeddings/lm_head se mantienen en BF16 o FP32 por sensibilidad a precision. El resultado es un promedio efectivo de aproximadamente 5,2 bits por peso. El chat template, tokenizer y configuracion de generacion se heredan sin cambios del modelo base, con modo de razonamiento activado por defecto y soporte de tool calling.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento (etiquetas think) activable o desactivable mediante `chat_template_kwargs`.
- Tool calling y function calling, con parser dedicado (`minicpm5`) y soporte de auto tool choice en vLLM.
- Razonamiento multi-paso y uso como agente, segun la configuracion de servicio documentada.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles en esta cuantizacion (es text-generation).
- Servicio mediante API compatible con OpenAI a traves de vLLM.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con RTX 5070 Ti: el checkpoint de 9,7 GB cabe completo en 16 GB de VRAM y permite conversaciones multi-turno con contexto de 16K tokens y concurrencia de aproximadamente 6,4 peticiones simultaneas.
- Agente con tool calling en produccion interna: el parser `minicpm5` y `--enable-auto-tool-choice` permiten integrar el modelo en flujos que invocan APIs externas, bases de datos o funciones de negocio sin capa de adaptacion adicional.
- Razonamiento asistido con modo think: util para tareas de analisis, planificacion o depuracion donde conviene separar el razonamiento intermedio de la respuesta final, con temperatura 1.0 y top_p 0.95.
- Generacion de codigo en pipelines de desarrollo: el modelo puede servir como backend de autocompletado o revision en CI/CD mediante la API OpenAI-compatible, con latencia de decodificacion de 150-185 tok/s.
- Prototipado y evaluacion de modelos MoE en hardware consumer: sirve como banco de pruebas para medir el rendimiento real de NVFP4 en Blackwell antes de escalar a despliegues mayores.
- Servicio de atencion al cliente automatizada en una sola GPU: la ventana de 16K y la concurrencia de KV cache permiten gestionar varias conversaciones simultaneas con un unico contenedor Docker.
- Investigacion en cuantizacion: referencia reproducible de PTQ NVFP4 con calibracion de todos los expertos, util para comparar esquemas de cuantizacion en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de inferencia en RTX 5070 Ti:

| Metrica | Valor |
|---|---|
| Carga de pesos | 9,72 GiB |
| VRAM total en uso | ~14,4 / 16,3 GiB (gpu-memory-utilization 0.92) |
| KV cache | ~104K tokens a contexto de 16K (~6,4x concurrencia) |
| Velocidad de decodificacion medida | ~150-185 tok/s |
| Ruta de kernels | FlashInfer NVFP4 fused-MoE (w=nvfp4, a=nvfp4) con CUDA graphs |

## Requisitos de hardware

- VRAM estimada: 9,72 GiB solo para pesos; ~14,4 GiB en uso total con contexto de 16K y utilizacion 0.92.
- GPU recomendadas: cualquier Blackwell o SM100+ (RTX 50-series, serie B). En Ada/Hopper, vLLM recurre a desquantizacion FP4 solo de pesos, con menor eficiencia.
- Cabe en GPU consumer: si, en RTX 5070 Ti de 16 GB. En GPUs de 12 GB o menos no cabe con este contexto.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:nightly`) con Docker Compose; FlashInfer para kernels FP4. No se documenta soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: decodificacion de ~150-185 tok/s en RTX 5070 Ti; latencia de prefill no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-NVFP4 (esta ficha) | 15B total / 2.5B activos | 524K nativo; 16K en servicio | NVFP4 W4A4 | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B total / 2.5B activos | 524K | BF16 (~30 GB) | Apache-2.0 | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. La unica comparacion directa posible es con el modelo base, del que esta cuantizacion reduce el peso de 30 GB a 9,7 GB manteniendo atencion, router y embeddings en BF16/FP32.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede degradar la calidad frente al modelo base BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El router MoE y los modulos de atencion se mantienen en BF16/FP32, pero los expertos cuantizados pueden introducir errores en tareas sensibles a precision numerica.
- El checkpoint esta pensado para Blackwell; en Ada/Hopper el rendimiento cae por desquantizacion solo de pesos.
- La configuracion de servicio documentada limita el contexto a 16.384 tokens aunque el modelo base soporte 524.288; usar contextos mayores requiere ajustar `--max-model-len` y la VRAM disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo derivado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/tuevuong/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio OpenBMB / MiniCPM: https://github.com/OpenBMB/MiniCPM
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
