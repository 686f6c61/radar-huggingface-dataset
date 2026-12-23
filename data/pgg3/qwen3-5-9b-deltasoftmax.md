# pgg3/Qwen3.5-9B-DeltaSoftmax

## Resumen

Qwen3.5-9B-DeltaSoftmax es un checkpoint de adaptacion sobre el modelo base Qwen/Qwen3.5-9B (9B parametros) publicado por el usuario pgg3. Sustituye la atencion softmax estandar por Delta-Softmax Attention en las 8 capas de atencion completa del backbone, que permanece 100% congelado. El checkpoint anade unicamente 33,96 millones de parametros (+0,38%) y ocupa 130 MB, e introduce un modulo de borrado selectivo (erasure) que permite decodificar con un presupuesto de memoria KV fijo (0,0 B/token adicionales) independientemente de la longitud de la secuencia.

Su relevancia radica en que resuelve el cuello de botella de memoria del KV cache en contextos largos: con un pool fijo de 640 MB mantiene 68,34% en RULER a 128K frente al 28,25% de StreamingLLM, y con 2048 MB alcanza 78,99%. Ademas supera al modelo base con memoria completa en LongBench v2 (55,47% ilimitado, 54,87% en 2048 MB frente a 53,28%) y en la suite EvalScope de 5 tareas (80,13% / 78,86% frente a 77,60%). La arquitectura subyacente es un transformer con atencion Delta-Softmax y RoPE de tiempo de supervivencia, entrenado con RLSE (Reinforcement Learning with Selective Erasure).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con Delta-Softmax Attention en las 8 capas de atencion completa (backbone congelado) |
| Parametros totales | 33.956.096 parametros anadidos (+0,38% sobre el backbone de 9B); backbone Qwen3.5-9B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262K tokens evaluados (RULER 4K-128K, LongBench v2 con CoT de 32K); estado de 262K comprimido a 689 MB en pool de 640 MB |
| Tipos de cuantizacion | No disponible (checkpoint en BF16; el runtime soporta kv_dtype configurable, p. ej. bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (130 MB, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B completamente congelado y anade Delta-Softmax Attention en las 8 capas de atencion completa mediante un modulo de borrado selectivo de 33,96M de parametros. La innovacion central es un mecanismo de erasure con tope esferico y alineacion por paginas (B = 16) combinado con Survival-Time RoPE: mantiene decaimiento exacto cero sobre hechos persistentes mientras evacua fisicamente borradores obsoletos, lo que permite un KV cache de memoria constante (0,0 B/token) con presupuesto configurable (640 MB, 2048 MB o ilimitado).

El entrenamiento utiliza RLSE (Reinforcement Learning with Selective Erasure). Las ablaciones controladas en pool de 2048 MB muestran que eliminar la atencion del profesor (lambda_attn = 0) degrada LongBench v2 de 54,87% a 49,70%, y sustituir Survival-Time RoPE por reloj de pared lo baja a 52,29%. El baseline solo con GRPO obtiene 52,09% en LongBench v2 y 79,59% en EvalScope. El checkpoint se evalua en BF16 con EvalScope 1.15.1 y NVIDIA RULER (500 prompts por tarea, lm-eval 0.4.13).

## Capacidades

- Generacion de texto autoregresiva con decodificacion de memoria constante en contextos largos (hasta 262K tokens).
- Razonamiento de multiples pasos con cadenas de pensamiento largas (evaluado con CoT de 32K en LongBench v2 y CoT de 64K en HMMT).
- Razonamiento matematico avanzado: HMMT Feb25 (83,33% ilimitado, 80,00% en 2048 MB) y HMMT Nov25 (80,00%).
- Razonamiento cientifico: GPQA-D (82,32%).
- Seguimiento de instrucciones: IFEval (91,31%) e IFBench (63,67% ilimitado, 64,00% en 2048 MB).
- Comprension de documentos largos: LongBench v2 (short/medium/long) y RULER de 4K a 128K.
- Presupuesto de memoria KV configurable en tiempo de inferencia (pool_mb = 640, 2048 o ilimitado) con la misma arquitectura.
- Capacidades del backbone Qwen3.5-9B (heredadas): no detalladas en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en produccion: el modelo procesa hasta 262K tokens con un pool KV fijo de 640-2048 MB, lo que permite desplegar comprension de contratos, informes o expedientes largos en GPUs con VRAM limitada sin degradar la calidad como hace StreamingLLM.
- Razonamiento matematico con cadenas de pensamiento largas: con CoT de 64K mantiene 66,67% en HMMT Feb25 bajo un pool de 640 MB, adecuado para tutoria automatica o resolucion de problemas paso a paso con presupuesto de memoria acotado.
- Agentes con memoria persistente: el mecanismo de erasure con cero decaimiento sobre hechos persistentes permite mantener informacion clave entre turnos sin que el KV cache crezca, util en asistentes multi-turno de larga duracion.
- Evaluacion de instrucciones complejas: IFEval de 91,31% e IFBench de 64,00% lo hacen apto para pipelines que requieren seguir formatos estrictos (JSON, plantillas, restricciones de salida).
- Servicio de chat con contexto largo en una sola GPU: la decodificacion con 0,0 B/token adicionales y menos del 3,0% de impacto en velocidad frente al modelo base permite atender sesiones de 128K-262K en GPUs de 24-80 GB.
- Investigacion en mecanismos de atencion: el checkpoint y el runtime Apache-2.0 (pgg3/delta-softmax) sirven como base reproducible para estudiar erasure selectivo, RLSE y escalado de memoria constante.
- Procesamiento de preguntas sobre corpus cientifico: GPQA-D de 82,32% lo hace util en asistentes de dominio cientifico con documentos de referencia largos.

## Benchmarks y rendimiento

Suite oficial EvalScope (BF16):

| Modelo | Pool | GPQA-D | HMMT Feb25 | HMMT Nov25 | IFEval | IFBench | Media 5 tareas |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B (memoria completa) | Ilimitado | 81,82 | 73,33 | 80,00 | 91,50 | 61,33 | 77,60 |
| Qwen3.5-9B-DeltaSoftmax | Ilimitado | 82,32 | 83,33 | 80,00 | 91,31 | 63,67 | 80,13 |
| Qwen3.5-9B-DeltaSoftmax | 2048 MB | 82,32 | 80,00 | 76,67 | 91,31 | 64,00 | 78,86 |

LongBench v2 (503 preguntas, CoT de 32K):

| Modelo | Pool | KV pico (MB) | Short | Med. | Long | Overall |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (memoria completa) | Ilimitado | 2.918/5.024 | 61,11 | 49,77 | 47,22 | 53,28 |
| Qwen3.5-9B (StreamingLLM) | 640 MB | 638/640 | 49,44 | 30,70 | 37,04 | 38,77 |
| Qwen3.5-9B-DeltaSoftmax | Ilimitado | 3.003/5.183 | 61,67 | 53,95 | 48,15 | 55,47 |
| Qwen3.5-9B-DeltaSoftmax | 2048 MB | 1.745/2.048 | 62,22 | 51,63 | 49,07 | 54,87 |
| Qwen3.5-9B-DeltaSoftmax | 640 MB | 638/640 | 61,67 | 36,28 | 43,52 | 46,92 |

NVIDIA RULER (13 tareas, 500 prompts/tarea, lm-eval 0.4.13):

| Configuracion | 4K | 8K | 16K | 32K | 64K | 128K |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (memoria completa) | 96,00 | 96,03 | 94,29 | 94,32 | 94,04 | 94,00 |
| Qwen3.5-9B (StreamingLLM, 640 MB) | 96,00 | 96,13 | 94,31 | 61,42 | 37,61 | 28,25 |
| Qwen3.5-9B-DeltaSoftmax (2048 MB) | 95,99 | 96,09 | 94,51 | 94,22 | 92,68 | 78,99 |
| Qwen3.5-9B-DeltaSoftmax (640 MB) | 95,99 | 96,09 | 94,51 | 82,19 | 72,51 | 68,34 |

Ablaciones controladas en pool de 2048 MB:

| Variante | EvalScope 5 tareas | LB v2 Med. | LB v2 Long | LB v2 Overall |
|---|---|---|---|---|
| DeltaSoftmax (RLSE completo) | 78,86 | 51,63 | 49,07 | 54,87 |
| Sin atencion del profesor (lambda_attn = 0) | 79,11 | 41,40 | 43,52 | 49,70 |
| Sin Survival-Time RoPE (reloj de pared) | No disponible | 47,44 | 46,30 | 52,29 |
| Baseline solo GRPO | 79,59 | 46,98 | 46,30 | 52,09 |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint anadido ocupa 130 MB; el backbone Qwen3.5-9B congelado en BF16 requiere aproximadamente 18 GB de pesos. El KV cache es configurable: 640 MB, 2048 MB o ilimitado (2.918-5.024 MB pico medido en LongBench v2 con memoria completa).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para contextos de 128K-262K con pool de 2048 MB; RTX 4090 (24 GB) para el backbone en BF16 con pool de 640-2048 MB, o con cuantizacion adicional no documentada.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con pool de 640-2048 MB, siempre que los pesos quepan en BF16; no se documentan cuantizaciones GGUF.
- Opciones de despliegue: runtime propio delta-softmax (Apache-2.0, instalable con pip install -e . desde github.com/pgg3/delta-softmax) sobre transformers; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el estado de 262K se comprime de 8.241 MB a 689 MB en pool de 640 MB con menos del 3,0% de impacto en velocidad de decodificacion; no se publican valores absolutos de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LongBench v2 | RULER 128K | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | 262K | 53,28 | 94,00 | No disponible |
| Qwen3.5-9B (StreamingLLM, 640 MB) | 9B | 262K | 38,77 | 28,25 | No disponible |
| Qwen3.5-9B-DeltaSoftmax (640 MB) | 9B + 33,96M | 262K | 46,92 | 68,34 | Apache-2.0 |
| Qwen3.5-9B-DeltaSoftmax (2048 MB) | 9B + 33,96M | 262K | 54,87 | 78,99 | Apache-2.0 |

Frente al modelo base con memoria completa, DeltaSoftmax iguala o supera la calidad con un 3,9x menos de estado KV a 262K (2.097 MB frente a 8.241 MB) y con un pool fijo de 2048 MB. Frente a StreamingLLM en el mismo pool de 640 MB, la mejora es de +8,15 puntos en LongBench v2 y +40,09 puntos en RULER a 128K. No se dispone de comparativas con otros modelos de 9B fuera de la familia Qwen3.5.

## Limitaciones y advertencias

- El backbone Qwen3.5-9B permanece congelado: las capacidades finales dependen del modelo base y de su licencia, no disponible en la informacion proporcionada.
- El modelo requiere un runtime especifico (delta-softmax) y no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, lo que limita su integracion en stacks estandar.
- En pool de 640 MB la degradacion es notable en tareas medias de LongBench v2 (36,28% frente a 51,63% en 2048 MB) y en HMMT con CoT de 64K (66,67%/63,33%), por lo que el presupuesto de memoria debe elegirse segun la tarea.
- La evaluacion se realiza en BF16; no se documentan resultados con cuantizacion, por lo que el rendimiento en GPUs de consumo con pesos cuantizados es desconocido.
- No se especifican idiomas soportados ni sesgos conocidos; el riesgo de alucinacion no se cuantifica en la informacion disponible.
- Licencia Apache-2.0 para el checkpoint y el runtime, pero el uso comercial del backbone Qwen3.5-9B debe verificarse contra la licencia del modelo base.
- El mecanismo de erasure descarta informacion fisicamente: en tareas que requieren recuperacion exacta de hechos antiguos no persistentes puede haber perdidas no medidas en los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv:2612.20844): https://arxiv.org/abs/2612.20844
- Pagina interactiva del proyecto: https://papers.guo-ping.com/delta-softmax/
- Repositorio GitHub del runtime: https://github.com/pgg3/delta-softmax
