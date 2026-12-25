# Nolondil/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q3_K-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q3_K-GGUF es una cuantizacion GGUF de tipo scalar Q3_K del modelo Qwen4-35B-A3B tras haber sido sometido a un proceso de "abliteration" (eliminacion de los mecanismos de rechazo de seguridad) por parte de OBLITERATUS. El modelo subyacente es un transformer MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token. El autor de esta ficha (Nolondil) ha construido el fichero empalmando ("splicing") 93 tensores modificados por OBLITERATUS sobre la base cuantizada GSQ-RCO Q3_K publicada por ISTA-DASLab, en lugar de recalibrar completamente el modelo.

La relevancia de este artefacto es practica: permite ejecutar un modelo MoE de 35B en hardware modesto (se ha probado en una RTX 3070 de 8 GB junto con 32 GB de RAM DDR4) usando una cuantizacion de 3 bits con una tabla n-gram Q8_0 como segundo shard obligatorio. El resultado es un modelo sin filtros de rechazo, distribuido bajo licencia Apache 2.0, con una ventana de contexto probada de 16.384 tokens.

No obstante, se trata de un build experimental sin benchmarks formales publicados, con validacion meramente cualitativa en LM Studio, y con una metodologia de cuantizacion mixta que puede introducir degradaciones de calidad no evaluadas. Deberia tratarse como artefacto de investigacion o uso personal, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura Qwen4-35B-A3B; no se detalla en la ficha) |
| Parametros totales | 35.000 millones (según nombre del modelo) |
| Parametros activos | 3.000 millones (según sufijo A3B del nombre) |
| Longitud de contexto | 16.384 tokens (configuración probada por el autor); contexto máximo nativo del modelo base: no disponible |
| Tipos de cuantizacion | Scalar Q3_K para los pesos; KV cache Q8_0 recomendada; tabla n-gram Q8_0 o BF16 como segundo shard |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: 16,61 GB pesos + 21,76 GB tabla n-gram Q8_0) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y 3B activos. Sobre esa base, OBLITERATUS publicó una variante "abliterated" en la que se modificaron 93 tensores para suprimir el comportamiento de rechazo. ISTA-DASLab publicó una version cuantizada con su esquema propio GSQ-RCO en formato GGUF, con un head MTP actualizado (blk.40) y una tabla n-gram separada.

Este repo no reentrena ni recalibra: parte del GGUF Q3_K de ISTA-DASLab, convierte la variante BF16 de OBLITERATUS a GGUF con `convert_hf_to_gguf.py` (con `--no-ple` y compatibilidad de tokenizer), extrae los tipos de cuantizacion por tensor de los 93 tensores editados, los recuantiza con `llama-quantize` usando el importance matrix de Unsloth y, finalmente, los empalma (`gsq.py splice`) sobre el shard 1 de ISTA-DASLab. Todas las capas no editadas conservan la cuantizacion GSQ-RCO original. No hay datos públicos sobre composicion del dataset de entrenamiento, tokens vistos, RLHF, DPO ni innovaciones adicionales mas alla del MTP head mencionado.

## Capacidades

- Generacion de texto autoregresiva en el idioma del modelo base (idiomas concretos no disponibles).
- Razonamiento y codigo: capacidades heredadas de Qwen4-35B-A3B, sin evaluacion publicada en esta ficha.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en este build.
- Uso como agente multi-turno: la ventana de 16.384 tokens permite conversaciones con contexto moderado; no hay informes de pruebas de agentes.
- Comportamiento sin rechazos: la abliteracion elimina las negativas de seguridad tipicas del modelo original, segun validacion cualitativa del autor en LM Studio.
- MTP head (multi-token prediction): preservado del shard de ISTA-DASLab (blk.40), util para decodificacion especulativa si el runtime lo soporta.
- Compatibilidad con LM Studio y llama.cpp (incluido `llama-server`).
- Capacidades multimodales, de vision o audio: no disponibles.

## Casos de uso

- **Evaluacion de seguridad en investigacion**: el modelo permite estudiar como se comporta un MoE de 35B tras abliteracion, comparando respuestas rechazadas en el build de ISTA-DASLab frente a las del build empalmado, como ya hizo el autor en pruebas cualitativas con prompts basicos.
- **Generacion de codigo en local sin conexion**: con 16.384 tokens de contexto y ejecucion en llama.cpp, puede usarse para autocompletar y revisar ficheros de codigo en un portatil con RTX 3070 de 8 GB y 32 GB de RAM.
- **Redaccion creativa sin filtros de contenido**: el modelo no aplica rechazos, por lo que puede usarse para ficcion adulta, escenarios oscuros o generacion de dialogos que otros modelos rechazarian; requiere revision humana por riesgo de alucinacion.
- **Servicio de chat en LM Studio**: el autor verifico generacion a velocidad normal con offload CPU/GPU y Flash Attention activo; util para prototipos locales de asistentes.
- **Base para experimentos de cuantizacion mixta**: el repo sirve como ejemplo reproducible de `splice` de 93 tensores con tipos por tensor, interpolando dos builds GSQ-RCO.
- **Despliegue en contenedores con llama.cpp**: `llama-server -m shard1.gguf -c 16384` junto con el symlink al n-gram como shard 2 permite exponer una API compatible con OpenAI en una GPU consumer.
- **Generacion larga con MTP head**: si el runtime explota el head `blk.40`, puede acelerarse la decodificacion en tareas de continuacion de documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta validacion cualitativa en LM Studio y velocidad de generacion "normal" en CPU/GPU offload, sin cifras de tokens por segundo.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el shard 1 pesa 16,61 GB; el n-gram Q8_0 pesa 21,76 GB. Con KV cache Q8_0 y contexto 16.384 el consumo de VRAM depende del offload; el autor lo ha ejecutado con exito en una RTX 3070 de 8 GB VRAM + 32 GB DDR4, lo que implica offload parcial a RAM.
- **GPU recomendadas**: RTX 3070 (8 GB) es el minimo validado por el autor. Para carga completa en GPU hacen falta GPUs con al menos ~20-24 GB (RTX 3090, RTX 4090, A100 40 GB, H100).
- **Consumer GPU**: cabe por offload en GPUs de 8 GB o mas (validado en RTX 3070); en GPUs de 24 GB con offload parcial o cache reducida.
- **Despliegue**: LM Studio y llama.cpp (`llama-server`); vLLM y TGI no estan soportados de forma nativa para este formato con n-gram shard.
- **Latencia y throughput**: no disponibles numericamente; el autor indica velocidad "normal" sin cuantificar.
- **Requisito de disco**: 16,61 GB (shard 1) + 21,76 GB (shard 2 Q8_0) = ~38,4 GB. Si se usa la tabla BF16 en su lugar, el consumo es mayor.
- **Requisito de proceso**: hay que descargar tambien `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` (o BF16) y colocarlo en la misma carpeta con el nombre `Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q3_K-00002-of-00002.gguf` (symlink o copia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Q3_K splice, 93 tensores) | 35B totales / 3B activos | 16.384 probado | Sin benchmarks; validacion cualitativa | Apache 2.0 | Repo Nolondil (0 descargas) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (Q3_K) | 35B / 3B | 16.384+ (no detallado) | Sin benchmarks en la ficha | Apache 2.0 | Publico, base de este build; conserva rechazos |
| PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-GGUF (IQ3_XXS) | 35B / 3B | no disponible | Sin benchmarks; validacion cualitativa | Apache 2.0 | Publico; shard 1 de ~15,5 GB |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (Q4_K_M, ~32,9-35,5 GB) | 35B / 3B | no disponible | Sin benchmarks | Apache 2.0 | Publico; mayor huella de disco |

## Limitaciones y advertencias

- **Sin recalibracion GSQ completa**: los 93 tensores abliterados se cuantizan con `llama-quantize` + imatrix de Unsloth, mientras el resto conserva GSQ-RCO. La mezcla de esquemas puede degradar calidad de forma no medida.
- **Sin benchmarks**: no hay MMLU, HumanEval, GSM8K ni evaluaciones de seguridad formales; todo el soporte empirico es cualitativo (rechazos eliminados en prompts basicos en LM Studio).
- **Modelo abliterated**: se ha eliminado el comportamiento de rechazo; los outputs deben revisarse antes de usarse, especialmente en contextos de cara al publico.
- **Riesgo de alucinacion**: heredado del modelo base y potencialmente agravado por la cuantizacion Q3_K y la mezcla de esquemas; sin medicion especifica.
- **Idiomas**: no se han publicado idiomas soportados para este build; asumir que los del modelo base.
- **Requisito de dos ficheros**: no funciona solo con el shard 1; sin el n-gram Q8_0 como shard 2 el modelo no carga correctamente.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base Qwen y los derivados mantienen esa misma licencia; verificad cumplimiento en produccion.
- **Cero adopcion**: el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay retroalimentacion de terceros.
- **Contexto**: 16.384 tokens es la configuracion probada; el contexto nativo del modelo base no se detalla en la informacion disponible.
- **Despliegue no estandar**: no compatible con vLLM/TGI sin adaptaciones; limitado a llama.cpp y LM Studio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nolondil/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q3_K-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos abliterados: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Shard Q3_K GSQ-RCO y tabla n-gram: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla n-gram (subcarpeta): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram
- Scripts de splice y `changed-tensors.txt`: https://huggingface.co/PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-GGUF
- Importance matrix de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
