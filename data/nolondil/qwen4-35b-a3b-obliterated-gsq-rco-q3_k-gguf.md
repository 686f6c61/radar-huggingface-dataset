# Nolondil/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q3_K-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en formato Q3_K de Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts de 35 mil millones de parametros totales y 3 mil millones activos, derivado de Qwen/Qwen4-35B-A3B. La particularidad de esta build es que combina dos linajes: por un lado, los pesos "abliterated" de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, en los que se ha eliminado el comportamiento de rechazo (safety refusal) mediante tecnicas de abliteration; por otro, la cuantizacion GSQ-RCO Q3_K de ISTA-DASLab, que incluye una tabla n-gram y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

El autor, Nolondil, no ha realizado una recalibracion GSQ completa sobre los pesos abliterated, sino un empalme (splice) de los 93 tensores modificados por OBLITERATUS dentro del shard Q3_K de ISTA-DASLab. El resultado es un GGUF de 16,61 GB (shard 1 de 2) que debe emparejarse obligatoriamente con la tabla n-gram Q8_0 de 21,76 GB del repositorio upstream para funcionar.

Su relevancia es practica: ofrece una variante sin censura de Qwen4-35B-A3B en un formato Q3_K que ISTA-DASLab recomienda por su equilibrio entre velocidad y calidad, pensada para servir con llama.cpp o LM Studio, incluso en equipos con GPU de gama consumer y RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura Qwen4-35B-A3B; no se detalla en la informacion disponible |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de llama-server usa `-c 16384` |
| Tipos de cuantizacion | Q3_K escalar (shard 1) + tabla n-gram Q8_0 o BF16 (shard 2, externa); MTP head `blk.40` en Q4_K con proyecciones indexer BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards), compatible con llama.cpp y LM Studio |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Esta build concreta no reentrena el modelo: parte de los pesos BF16 de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, en los que 93 tensores fueron editados para eliminar rechazos de seguridad. Esos 93 tensores se convirtieron a GGUF con `convert_hf_to_gguf.py` (con el `tokenizer-compat/` de Qwen/Qwen4-35B-A3B), se re-cuantizaron con `llama-quantize` usando `--tensor-type-file` y la importance matrix de unsloth, y se empalmaron con `gsq.py splice` dentro del shard Q3_K de ISTA-DASLab. Todo el resto de capas, incluida la cabeza MTP actualizada (`blk.40`) para decodificacion especulativa, proviene intacto de ISTA-DASLab.

## Capacidades

- Generacion de texto en modalidad text-generation (pipeline declarado).
- Soporte de decodificacion especulativa mediante la cabeza MTP (`blk.40`, Q4_K), activable en llama.cpp con `--spec-type draft-mtp --spec-draft-n-max 3`.
- Comportamiento sin rechazos de seguridad: la abliteration elimina las negativas del modelo base en pruebas cualitativas basicas.
- Inferencia hibrida CPU/GPU con llama.cpp y LM Studio, incluyendo KV cache Q8_0 y cache de expertos MoE configurable.
- Razonamiento, codigo, matematicas, tool calling, agentes o capacidades multilingues: no se detallan en la informacion disponible para esta ficha.

## Casos de uso

- Investigacion en seguridad de LLMs: analizar el efecto de la abliteration sobre el comportamiento de rechazo comparando esta build con el Q3_K stock de ISTA-DASLab en los mismos prompts.
- Servicio de generacion en local con presupuesto ajustado: usar el Q3_K (16,61 GB) junto con la tabla n-gram Q8_0 (21,76 GB) para servir el modelo con llama-server y `-c 16384` en un equipo con 32 GB de RAM y una GPU de 8 GB, como el entorno probado por el autor.
- Evaluacion de cuantizaciones hibridas: medir el impacto de empalmar tensores re-cuantizados con imatrix sobre tensores GSQ nativos, comparando calidad frente a una cuantizacion Q4_K_M completa (~32,9–35,5 GB).
- Decodificacion especulativa en produccion: activar la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) para reducir la latencia en generacion autoregresiva de texto largo.
- Prototipado en LM Studio: configurar el modelo con Flash Attention, KV cache Q8_0, MoE Expert Cache de 2048 MiB y MTP con 3 tokens de borrador para flujos de experimentacion en escritorio.
- Generacion de contenido sin filtros editoriales en entornos controlados: redaccion de ficcion, guiones o escenarios adversos donde el modelo base rechazaria prompts, revisando manualmente las salidas antes de usarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se ha ejecutado ninguna suite formal de evaluacion y que la verificacion fue cualitativa en LM Studio (desaparicion de rechazos en prompts basicos y velocidad de generacion normal con offload CPU/GPU).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor lo probo con una RTX 3070 de 8 GB de VRAM y 32 GB de DDR4, con offload automatico de GPU en Auto.
- Espacio en disco: shard 1 de 16,61 GB (15,47 GiB) mas shard 2 n-gram Q8_0 de 21,76 GB (20,27 GiB); opcion BF16 para shard 2 si hay RAM/disk adicional.
- No cabe completo en una GPU consumer; requiere offload parcial a RAM del sistema dado el tamano total de ambos shards.
- Opciones de despliegue: llama.cpp (`llama-server`) y LM Studio; no se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Ajustes probados: Automatic Optimize Based on Hardware On, Flash Attention On, KV cache Q8_0 (K y V), Max Concurrent Predictions 1, MoE Expert Cache 2048 MiB, Speculative Decoding MTP con 3 tokens de borrador.
- Latencia y throughput: no disponibles en cifras; solo se confirma velocidad de generacion normal en el equipo de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Decodificacion especulativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nolondil/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q3_K-GGUF (este) | 35B totales / 3B activos | Q3_K + n-gram Q8_0 | 16,61 GB + 21,76 GB | Si (MTP en `blk.40`) | Apache 2.0 | Hugging Face, 963 descargas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (Q3_K stock) | 35B / 3B | Q3_K + n-gram | Similar al de este repo | Si (MTP) | Apache 2.0 | Hugging Face; conserva rechazos de seguridad |
| PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-GGUF (IQ3_XXS) | 35B / 3B | IQ3_XXS | ~15,5 GB shard 1 | No indicado | Apache 2.0 | Hugging Face; build mas pequena sin censura |
| Uploads OBLITERATED en Q4_K_M | 35B / 3B | Q4_K_M | ~32,9–35,5 GB | No indicado | Apache 2.0 | Hugging Face; una sola etapa, mas pesado |

## Limitaciones y advertencias

- Advertencia de seguridad: el modelo tiene eliminado el comportamiento de rechazo (abliterated); puede generar contenido que el modelo base rechazaria. Revisar las salidas antes de usarlas en cualquier contexto.
- Sin recalibracion GSQ completa: las capas no tocadas conservan GSQ-RCO nativo de ISTA-DASLab, pero los 93 tensores abliterated se cuantizaron con `llama-quantize` e imatrix de Unsloth; puede haber diferencias de calidad entre ambos grupos de tensores.
- Sin benchmarks formales publicados: las valoraciones de calidad y velocidad son cualitativas.
- Dependencia obligatoria de dos shards: el shard 1 no funciona sin la tabla n-gram de ISTA-DASLab renombrada como `...-00002-of-00002.gguf` en la misma carpeta.
- Licencia Apache 2.0: permite uso comercial, siempre que se mantengan las atribuciones; comprobar tambien las condiciones de las repositorios upstream.
- MoE de 35B totales con Q3_K: el nivel de cuantizacion es bajo, con posible perdida de calidad frente a Q4_K_M, y el offload a RAM implica latencia mayor que un modelo completamente residente en GPU.
- Idiomas, sesgos y longitud de contexto maxima: no disponibles en la informacion proporcionada; el ejemplo de llama-server fija 16384 tokens.

## Enlaces

- Repositorio principal: https://huggingface.co/Nolondil/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q3_K-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos abliterated: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Base GSQ-RCO Q3_K y tabla n-gram: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (tabla n-gram en https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram)
- Scripts de splice y `changed-tensors.txt`: https://huggingface.co/PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-GGUF
- Importance matrix (`imatrix_unsloth.gguf_file`): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
