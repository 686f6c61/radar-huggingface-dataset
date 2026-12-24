# nokeepai/Qwen4-35B-A3B-Unbound-LoRA

## Resumen

Qwen4-35B-A3B-Unbound-LoRA es un adaptador LoRA publicado por nokeep labs que permite reconstruir la version 1.4 BF16 de Qwen4-35B-A3B-Unbound a partir de los pesos BF16 de la version 1.3. No es un modelo entrenado desde cero, sino un delta de actualizacion en formato `q4lora` (110,17 MB) que se aplica mediante un script de fusion incluido en el repositorio. El modelo subyacente es Qwen4-35B-A3B, una variante MoE de 35.000 millones de parametros totales y 3.000 millones activos, afinada por nokeep para eliminar el rechazo excesivo ("abliterated", "uncensored") y corregir problemas de la version stock como respuestas en idioma incorrecto, llamadas a herramientas inestables y falta de espacio para responder tras el razonamiento.

La relevancia de esta publicacion es la reproducibilidad: el autor documenta y verifica hashes de los 250 tensores modificados y de los 33 shards finales, con resultados de reconstruccion reproducidos en PyTorch `2.14.0+cu132` y safetensors `0.8.0`. Publicada bajo licencia Apache 2.0, la ficha corresponde al adaptador LoRA, no al modelo completo; la tarjeta deriva a los repositorios de BF16, GGUF, FP8, NVFP4 y cuantizaciones MLX para el modelo fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (base: Qwen4-35B-A3B-Unbound) |
| Parametros totales | 35 000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3 000 millones (MoE, modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (objetivo de reconstruccion); el ecosistema ofrece FP8, NVFP4 y MLX de 4, 6 y 8 bits, aunque no dentro de este repositorio |
| Idiomas soportados | no disponibles (etiqueta "multilingual" sin listado confirmado) |
| Licencia | Apache 2.0 (con termino de atribucion de uso alojado en NOTICE) |
| Formato de pesos | Safetensors (`adapters/14_v1_4_dpo.safetensors`, formato `q4lora`) y GGUF/FP8/NVFP4/MLX en repositorios derivados |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador de tipo LoRA pensado para reconstruir la version 1.4 de Qwen4-35B-A3B-Unbound a partir de los pesos BF16 de la version 1.3. El delta aplica sobre los tensores modificados del modelo base, que es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. El nombre del archivo (`14_v1_4_dpo.safetensors`) sugiere afinado con DPO para la iteracion 1.4, aunque la tarjeta no detalla el dataset ni el numero de tokens de entrenamiento.

La innovacion operativa esta en el formato `q4lora` y en el proceso de verificacion: el script `scripts/reconstruct_v1_4.py` aplica el delta en FP32 y redondea una sola vez a BF16, verifica el adaptador, el indice de entrada y los 33 shards, escribe siete shards modificados (22,73 GB) y enlaza simbolicamente los 26 restantes al checkpoint base. Se han reproducido los 250 hashes de tensores modificados y los 33 hashes de shard final. Un directorio de salida autocontenido con `--copy` requiere unos 114 GB.

## Capacidades

- Generacion de texto y escritura creativa (etiquetas "creative-writing" y "text-generation").
- Generacion de codigo (etiqueta "coding").
- Tool calling y function calling (etiqueta "tool-calling", con mejora medida de 87,0% a 91,7% en Tool-Eval-Bench).
- Razonamiento con espacio adicional para responder tras el bloque de razonamiento (etiquetas think).
- Capacidad multilingue declarada por etiqueta, con correccion especifica de respuestas en idioma incorrecto frente a versiones previas.
- Modo "uncensored"/"abliterated": responde a peticiones que un modelo con alineamiento estandar rechazaria.
- Reconstruccion reproducible y verificable por hashes sobre el modelo base 1.3.

## Casos de uso

- Actualizacion controlada de despliegues existentes: si ya se sirve Qwen4-35B-A3B-Unbound v1.3 en BF16, aplicar este LoRA una sola vez (110,17 MB) permite pasar a 1.4 con hashes de integridad verificados, sin redescargar el modelo completo.
- Auditoria de cambios de modelo: los hashes de los 250 tensores modificados y de los 33 shards permiten a un equipo de MLOps certificar exactamente que pesos se estan ejecutando en produccion.
- Investigacion en seguridad y abliteration: permite reproducir y estudiar el impacto de eliminar el comportamiento de rechazo con resultados medidos (Tool-Eval-Bench 87,0% a 91,7%, MMLU 233 a 244 sobre 300) frente a la version stock.
- Agentes con tool calling: la mejora sobre Tool-Eval-Bench y la estabilizacion de llamadas a herramientas lo hacen apto para pipelines de automatizacion donde un rechazo erroneo o una llamada mal formada rompe el flujo, siempre con moderacion independiente.
- Codigo asistido en entornos internos: la combinacion de generacion de codigo y tool calling permite integrarlo en asistentes IDE o en tareas de CI/CD, con la advertencia de que el modo abliterado requiere revision humana de salidas.
- Publicacion de cuantizaciones propias: a partir de los pesos reconstruidos (BF16) se pueden generar derivados FP8, NVFP4 o MLX para despliegue en Apple Silicon o GPUs con cuantizacion nativa, usando los repositorios ya publicados como referencia.
- Escritura creativa sin filtros editoriales: para autores que necesitan asistencia en generacion de ficcion con contenido sensible, el modo uncensored elimina fricciones de rechazo, con la responsabilidad legal y de moderacion del operador.

## Benchmarks y rendimiento

Los datos disponibles se refieren al modelo completo reconstruido (checkpoint de referencia BF16), comparando v1.3 con v1.4:

| Benchmark | Unbound v1.3 | Unbound v1.4 | Nota |
|---|---|---|---|
| Tool-Eval-Bench | 87,0% | 91,7% | Promedio de tres ejecuciones emparejadas |
| MMLU | 233/300 | 244/300 | 300 preguntas, aciertos |

No se han publicado resultados adicionales (HumanEval, GSM8K y similares) en la informacion disponible. El informe completo esta en el repositorio del modelo base, separando resultados BF16 de comprobaciones de runtime.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 110,17 MB; el proceso de reconstruccion requiere disponer del modelo base 1.3 BF16 completo, del orden de decenas de GB (se mencionan aproximadamente 114 GB para una copia autocontenida con `--copy`).
- Inferencia con el modelo fusionado en BF16: el peso completo de 35.000 millones de parametros en BF16 se sitúa alrededor de 70 GB, por encima de una GPU consumer; se necesita una GPU profesional con 80 GB (A100 80 GB, H100 SXM) o reparto multi-GPU.
- En consumer GPU solo es viable en versiones cuantizadas: los repositorios derivados publicados por el autor (GGUF, NVFP4, MLX 4/6/8 bits) permiten intentar despliegue en GPUs de 24 GB (RTX 4090) o 16-24 GB (MLX en Apple Silicon) segun cuantizacion; no hay cifras de VRAM especificas en la informacion disponible.
- Opciones de despliegue: llama.cpp/Ollama por la ruta GGUF, MLX para Apple Silicon, vLLM/TGI para BF16 o FP8 en servidor; la reconstruccion se hace con Python 3.11+ y PyTorch con CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada; en un MoE con 3.000 millones de parametros activos cabe esperar un rendimiento muy superior al de un modelo denso de 35B, pero no hay mediciones publicadas en esta ficha.
- Requisito de fusion: PyTorch `2.14.0+cu132` y safetensors `0.8.0` son las versiones con las que se reprodujeron los hashes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 (fusionado) | 35B totales / 3B activos | no disponible | Tool-Eval-Bench 91,7%, MMLU 244/300 | Apache 2.0 | BF16, GGUF, FP8, NVFP4, MLX, Basalt, Strata |
| Qwen4-35B-A3B-Unbound v1.3 | 35B / 3B activos | no disponible | Tool-Eval-Bench 87,0%, MMLU 233/300 | Apache 2.0 | BF16 y derivados |
| Qwen4-35B-A3B (stock) | 35B / 3B activos | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos abliterated de la misma familia y tamano para una comparativa adicional.

## Limitaciones y advertencias

- Safety notice explicita del autor: el modelo puede responder a peticiones perjudiciales; el autor recomienda moderacion independiente y aprobacion obligatoria para efectos secundarios fuera del modelo.
- Riesgo de alucinacion no medido en los benchmarks publicados; al tratarse de un afinado con DPO y no de un modelo con verificacion factual integrada, debe asumirse riesgo estandar.
- Longitud de contexto e idiomas exactos no documentados en esta ficha; las etiquetas declaran multilingual y etiquetas think, pero no hay lista de idiomas ni limite de contexto confirmado.
- Este repositorio es solo el adaptador: aplicar el delta a un Qwen4 stock produce un modelo distinto al esperado. Debe partirse de la revision exacta de 1.3 (`488cdfe13bc814abd8f1594ec67c59c814f237d3`).
- Licencia Apache 2.0 con un termino adicional de atribucion para uso alojado recogido en `NOTICE`; conviene revisarlo antes de ofrecer el modelo como API comercial.
- Los enlaces simbolicos de la reconstruccion por defecto apuntan al base 1.3; si se mueve o elimina el directorio base, los shards enlazados dejan de ser validos (usar `--copy` para una copia independiente).
- Verificar siempre con `SHA256SUMS_v1_4.txt` y `scripts/v1_4_hashes.json`; no hay garantia de integridad si se descarga por partes sin comprobar.

## Enlaces

- Adaptador LoRA (este repositorio): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Modelo base y version fusionada: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Revision v1.4 del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Seccion "What unbound fixes": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#what-unbound-fixes
- Seccion "What's new in 1.4": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#whats-new-in-14
- Releases anteriores (adaptadores 01-13): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA/tree/v1.3
- GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- MLX 4-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- MLX 6-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- MLX 8-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Basalt y Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- API alojada: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivos de verificacion en el repositorio: `adapters/SHA256SUMS_v1_4.txt`, `scripts/v1_4_hashes.json`, `scripts/reconstruct_v1_4.py`, `docs/UPGRADE.md`, `SHA256SUMS.txt`, `NOTICE`
