# Twu31/Qwen3.8-27B-AWQ-INT4-ZhChat-MTP

## Resumen

Qwen3.8-27B-AWQ-INT4-ZhChat-MTP es una cuantización de precisión reducida del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario Twu31. El checkpoint principal emplea AutoRound con cuantización simétrica W4A16 (grupo de 128) en formato `compressed-tensors`, acompañada de una cabeza de salida en INT8 y de una cabeza borrador MTP (multi-token prediction) integrada en BF16 para decodificación especulativa. La torre de visión permanece en BF16. Aunque el nombre del repositorio conserva "AWQ", la model card aclara que las variantes reales de AWQ y GPTQ residen en ramas separadas.

El modelo resuelve el problema de servir un modelo multimodal de 27B con latencia baja sobre una única GPU: el checkpoint ocupa unos 18,2 GB en INT4 y, combinado con un borrador DFlash2 opcional en INT4, alcanza 171,64 tokens/s en respuestas de 512 tokens en un solo flujo sobre una RTX 6000 Ada de 48 GB. Su relevancia actual radica en que demuestra decodificación especulativa adaptativa por tamaño de lote sobre vLLM estándar, reduciendo la latencia de respuestas cortas en tráfico mixto sin sacrificar el rendimiento agregado.

El pipeline declarado es `image-text-to-text` y los idiomas soportados son inglés y chino (`en`, `zh`), con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión en BF16 + LLM con cabeza MTP); etiqueta de arquitectura `qwen3_5` |
| Parametros totales | No disponible con verificación; el recuento de parámetros del hub no está verificado y no se debe inferir de él |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 12 288 tokens en la configuración de servicio medida (`--max-model-len 12288`); no disponible el máximo teórico del modelo base |
| Tipos de cuantizacion | Main: AutoRound W4A16 simétrico, grupo 128, `compressed-tensors`, kernel Marlin; cabeza de salida en INT8; torre de visión y cabeza MTP en BF16; ramas alternativas AWQ y GPTQ (`llmcompressor`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (68,2 GB de tamaño total del repositorio, incluyendo ramas y artefactos) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización posterior al entrenamiento del modelo base Qwen/Qwen3.8-27B, no un modelo entrenado desde cero. La cuantización principal se generó con AutoRound en precisión W4A16 con tamaño de grupo 128 y empaquetado `compressed-tensors`, pensada para los kernels Marlin de vLLM. Se mantienen en mayor precisión la cabeza de salida (INT8), la torre de visión (BF16) y una cabeza MTP en BF16 que permite decodificación especulativa integrada sin borrador externo (modo MTP-2).

La innovación técnica destacable es la combinación de esa cabeza MTP con un borrador externo DFlash2 en INT4 y con verificación adaptativa por tamaño de lote: `num_speculative_tokens_per_batch_size` configura 5 tokens especulativos con 1 petición, 7 con 2-5 peticiones y 0 (pausa de propuestas) con 6-8 peticiones. En las pruebas del autor, pausar a partir de 6 peticiones redujo la P95 de finalización de respuestas cortas en un 14,4 % frente a K7 fijo y retuvo el 99,35 % del rendimiento agregado de peticiones. Las mediciones se hicieron con vLLM `0.36.0rc1.dev521+g628f5ce85`, Marlin y CUDA graphs sobre una RTX 6000 Ada de 48 GB con 9 GiB reservados para caché KV. La model card no detalla datos de entrenamiento (tokens, composición del corpus ni si hubo RLHF/DPO); esa información corresponde al modelo base y no está disponible en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de entradas de imagen y texto (`image-text-to-text`) gracias a la torre de visión en BF16.
- Razonamiento y modo de pensamiento (`enable_thinking` en la plantilla de chat), con parser de razonamiento `qwen3` en vLLM.
- Decodificación especulativa: modo MTP-2 integrado o borrador DFlash2 externo con muestreo greedy y tokens especulativos adaptativos por lote.
- Servicio de baja latencia con prefix caching, CUDA graphs completos y parciales y programación de batches de hasta 8 peticiones.
- Compatible con `transformers` y con la etiqueta `endpoints_compatible`.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades de audio o vídeo: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales bilingües inglés-chino: el modelo gestiona diálogos multi-turno con ventana de 12 288 tokens y prefix caching, de modo que los prefijos sistémicos repetidos no se recalculan.
- Atención al cliente con tráfico en ráfagas: con la configuración adaptativa (pausa a partir de 6 peticiones) la P95 de finalización de respuestas cortas baja a 436,16 ms con hasta 8 peticiones concurrentes, sin perder throughput agregado.
- Preguntas y respuestas sobre imágenes en producción: la torre de visión en BF16 permite tareas de captioning y VQA manteniendo la precisión del encoder visual mientras el LLM corre en INT4.
- Pipelines de automatización con respuestas largas: en un solo flujo el modelo sostiene 171,64 tokens/s en respuestas de 512 tokens, adecuado para generación de informes o resúmenes extensos.
- Despliegue econ\u00f3mico en una sola GPU de 48 GB: el checkpoint de 18,2 GB más 9 GiB de caché KV deja margen para el borrador DFlash2 en la misma RTX 6000 Ada, evitando infraestructura multi-GPU.
- Backend de chatbots interactivos de baja latencia: el TTFT P95 medido ronda los 243-245 ms en carga mixta, dentro de los umbrales habituales para interfaces de chat en streaming.
- Evaluación de decodificación especulativa como referencia técnica: sirve para comparar MTP-2 integrado, K7 fijo y DFlash2 adaptativo con pesos idénticos en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son de rendimiento de servicio sobre vLLM estándar en una RTX 6000 Ada de 48 GB:

| Configuracion vLLM | Un flujo, 512 tokens (tok/s) | TTFT P95 trafico mixto | Finalizacion P95 respuestas cortas | Peticiones/s agregadas |
|---|---:|---:|---:|---:|
| K7 fijo | 171,73 | 243,86 ms | 509,59 ms | 5,008 |
| Pausa a 2 | 171,73 | 242,58 ms | 437,30 ms | 4,764 |
| Pausa a 6 | 171,64 | 244,97 ms | 436,16 ms | 4,976 |

En el escenario de 8 peticiones activas, la P95 de finalización de respuestas cortas bajó de 513,48 ms a 438,39 ms. La reducción frente a K7 fijo fue de 73,43 ms con intervalo de confianza del 95 % de 57,73-89,00 ms. Las pruebas usaron temperatura 0 y `enable_thinking` desactivado.

## Requisitos de hardware

- VRAM estimada: el checkpoint INT4 ocupa unos 18,2 GB según la model card; la configuración medida añade 9 GiB de caché KV (bfloat16) y reserva 9663676416 bytes, con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: RTX 6000 Ada de 48 GB, hardware con el que se validaron las cifras de rendimiento. Otras GPU con al menos 24-32 GB de VRAM son plausibles pero no están validadas en la información proporcionada.
- GPU de consumo: cabe en consumer GPU de gama alta con 24 GB o más (por ejemplo, RTX 4090/5090) solo si se reduce la longitud de contexto o el presupuesto de caché KV; no hay mediciones publicadas para esas tarjetas.
- Despliegue: vLLM 0.29 o superior (probado con `0.36.0rc1.dev521+g628f5ce85`), con kernels Marlin y CUDA graphs; también carga en `transformers`. Compatibilidad con llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: 171,64 tokens/s en un flujo con 512 tokens de salida; TTFT P95 de 243-245 ms y finalización P95 de respuestas cortas de 436-438 ms con hasta 8 peticiones concurrentes; 4,976 peticiones/s agregadas.
- Borrador DFlash2 opcional: revisión INT4 publicada en Twu31/Qwen3.8-27B-DFlash2-INT8-LowLatency (rama `int4`), que debe cargarse junto al modelo principal.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Contexto de servicio | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen3.8-27B-AWQ-INT4-ZhChat-MTP (este) | AutoRound W4A16 + salida INT8 | 12 288 tokens | 171,64 tok/s (1 flujo, 512 tokens) | Apache 2.0 | Hugging Face, 428 descargas, 9 likes |
| Rama AWQ (`awq-llmcompressor`) del mismo repo | AWQ generada con llmcompressor | No disponible | No disponible | Apache 2.0 | Misma repo, rama separada |
| Rama GPTQ (`gptq-llmcompressor`) del mismo repo | GPTQ generada con llmcompressor | No disponible | No disponible | Apache 2.0 | Misma repo, rama separada |
| Qwen/Qwen3.8-27B (modelo base) | BF16 | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El nombre del repositorio mantiene "AWQ", pero los pesos de `main` son AutoRound W4A16 en `compressed-tensors`; mezclar configuraciones de las ramas AWQ o GPTQ con el kernel esperado puede causar errores de carga.
- El repositorio incluye el nombre "ZhChat" y solo declara inglés y chino; no hay evidencia de rendimiento en castellano.
- La cuantización INT4 introduce degradación de precisión frente al modelo base; no se han publicado evaluaciones de calidad (MMLU, HumanEval, etc.) para cuantificar esa pérdida.
- Las cifras de rendimiento provienen de una única configuración de hardware (RTX 6000 Ada) y de una versión concreta de vLLM; no se garantizan en otras GPU ni versiones.
- La longitud de contexto validada es de 12 288 tokens; no se ha verificado el comportamiento con contextos mayores ni el coste de memoria correspondiente.
- El schedule adaptativo DFlash2 está especificado para un máximo de 8 peticiones concurrentes; superarlo invalida las garantías de latencia medidas.
- El texto generado puede variar con el tamaño de lote, según advierte el propio autor.
- La torre de visión en BF16 y la cabeza MTP en BF16 no se cuantizan, lo que mantiene un consumo de VRAM no comprimido adicional al checkpoint INT4.
- Licencia Apache 2.0: permite uso comercial; prevalecen los términos de la licencia del modelo base Qwen/Qwen3.8-27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-ZhChat-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de pesos de la model card (con variantes AWQ/GPTQ/INT4): https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency
- Borrador DFlash2 INT8/INT4: https://huggingface.co/Twu31/Qwen3.8-27B-DFlash2-INT8-LowLatency/tree/int4
- Repositorio vLLM usado en las pruebas: https://github.com/vllm-project/vllm/tree/628f5ce85be7dcb296b5d41c1b665ebff0ddea93
- Licencia: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
