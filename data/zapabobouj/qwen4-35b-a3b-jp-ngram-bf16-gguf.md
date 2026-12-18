# zapabobouj/Qwen4-35B-A3B-JP-ngram-BF16-GGUF

## Resumen

Qwen4-35B-A3B-JP-ngram-BF16-GGUF es un paquete GGUF derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario zapabobouj. Se trata de un artefacto de cuantizacion mixta en el que el tronco del modelo (trunk) permanece cuantizado en IQ4_NL, mientras que unicamente la tabla ngram/Engram (`per_layer_token_embd.weight`) se conserva en BF16. El paquete esta dividido en dos shards GGUF v3 (`split.no = 1`, `split.count = 2`), y el archivo distribuido en este repositorio contiene exclusivamente la parte correspondiente a la tabla Engram.

El modelo esta disenado para el motor de inferencia Strata (zapabob/Strata, proyecto "Hakua"), cuyo lector PLE (per-layer embedding) transmite la tabla Engram fila a fila desde el shard 2. La propuesta tecnica es preservar la precision de la tabla de embeddings por capa en BF16 mientras se mantiene la compresion del tronco, un compromiso habitual en modelos MoE de gran tamano donde la tabla de embeddings tiene impacto desproporcionado en la calidad frente a su coste en memoria.

El modelo base es Qwen4-35B-A3B, de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. El repositorio no incluye benchmarks, no declara idiomas soportados y no redistribuye los pesos originales mas alla de lo permitido por la licencia Qwen Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla Engram/PLE por capa; tronco cuantizado IQ4_NL y tabla `per_layer_token_embd.weight` en BF16 |
| Parametros totales | 35.000 millones (segun el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (segun el identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tronco IQ4_NL; tabla ngram/Engram en BF16 |
| Idiomas soportados | no disponible (el sufijo "JP" del base sugiere enfasis en japones, sin confirmacion en la ficha) |
| Licencia | qwen-community-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF v3, dividido en 2 shards (`split.no = 1`, `split.count = 2`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del modelo base Qwen/Qwen4-35B-A3B. Sobre esa base, este repositorio introduce una modificacion de empaquetado: la tabla `per_layer_token_embd.weight`, asociada al mecanismo Engram/PLE (per-layer embedding), se mantiene en BF16 mientras el resto del tronco se conserva en IQ4_NL. El paquete se genera con el divisor `tools/evolution/qwen4_split_fast.py`, que fija ambos archivos de salida con SHA-256 (`sha256_pins` con las claves `native_trunk40` y `ple_source`).

El modelo de partida indicado en la procedencia es Huihui-Qwen4-35B-A3B-abliterated-JP en cuantizacion UD-IQ4_NL para el tronco, con la tabla ngram en BF16. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion o atencion mas alla del mecanismo PLE/Engram. El publicador indica que la verificacion se realizo en hardware real con zapabob/Strata (Hakua) y que no reclama reproduccion independiente.

## Capacidades

- Generacion de texto autoregresiva mediante el tronco MoE de Qwen4-35B-A3B.
- Razonamiento y generacion de codigo heredados del modelo base, aunque no se documentan evaluaciones especificas en este repositorio.
- Soporte de la tabla Engram/PLE en BF16 para el lector row-by-row del motor Strata.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el sufijo "JP" del modelo de procedencia sugiere especializacion en japones, sin confirmacion.
- Tool calling, function calling y soporte de agentes: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia con el motor Strata: el paquete esta preparado especificamente para el lector PLE de Strata, que transmite la tabla Engram fila a fila desde el shard 2, permitiendo cargar el modelo con menor huella de memoria que una version BF16 completa.
- Despliegue en entornos con VRAM limitada: al mantener el tronco en IQ4_NL y solo la tabla Engram en BF16, se reduce el requisito de memoria respecto a un GGUF BF16 completo, manteniendo mayor precision en la tabla de embeddings.
- Experimentacion con cuantizacion mixta: util para investigadores que quieran medir el impacto de preservar la tabla PLE en BF16 frente a cuantizarla, comparando calidad de generacion en tareas sensibles al vocabulario.
- Procesamiento de texto en japones (potencial): el modelo de procedencia es una variante JP abliterated, por lo que puede emplearse en tareas de generacion en japones, aunque no hay evaluaciones publicadas que lo confirmen.
- Integracion en pipelines de inferencia local con llama.cpp u otros motores compatibles con GGUF v3 dividido en shards, siempre que el motor soporte el formato de split y el lector PLE.
- Investigacion sobre arquitecturas MoE con embeddings por capa: el paquete sirve como material de estudio para analizar el mecanismo Engram/PLE en modelos Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se afirma ningun benchmark y que la precision, memoria y velocidad dependen del tronco y de la tarjeta grafica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo MoE de 35.000 millones de parametros con tronco en IQ4_NL requiere aproximadamente 18-20 GB solo para los pesos del tronco, mas la tabla Engram en BF16 cuyo tamano no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano final de la tabla Engram en BF16 y del overhead del motor Strata.
- Opciones de despliegue: motor Strata (zapabob/Strata, lector PLE); compatibilidad con llama.cpp, Ollama, vLLM o TGI no confirmada, ya que el paquete usa un split GGUF v3 con `split.no = 1` y `split.count = 2` pensado para el lector PLE de Strata.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-JP-ngram-BF16-GGUF (este) | 35B totales / 3B activos | no disponible | qwen-community-license | GGUF v3 en 2 shards, para Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | qwen-community-license | Pesos originales en Hugging Face |
| Huihui-Qwen4-35B-A3B-abliterated-JP (UD-IQ4_NL) | 35B totales / 3B activos | no disponible | qwen-community-license | GGUF cuantizado UD-IQ4_NL |

La comparativa se limita a los modelos citados en la procedencia; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- El repositorio contiene solo el shard 1 (`split.no = 1`) con la tabla Engram en BF16; el shard 2 con el tronco cuantizado no se distribuye aqui, por lo que el paquete no es funcional por si solo.
- No se redistribuyen pesos del modelo original mas alla de lo permitido por la licencia Qwen Community License; el uso comercial esta sujeto a dicha licencia.
- No hay benchmarks publicados ni reproduccion independiente; la verificacion la realizo unicamente el publicador en hardware propio.
- La precision, memoria y velocidad dependen del tronco y de la tarjeta grafica, sin cifras documentadas.
- El modelo de procedencia es una variante "abliterated", lo que puede implicar una reduccion de los filtros de seguridad del modelo original; no se documenta el alcance de dicha modificacion.
- No se declaran idiomas soportados ni longitud de contexto; el sufijo "JP" sugiere enfasis en japones sin confirmacion.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- El paquete esta orientado al motor Strata; su uso en otros motores GGUF no esta verificado y puede fallar por el formato de split y el lector PLE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zapabobouj/Qwen4-35B-A3B-JP-ngram-BF16-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto Strata (mencionado en la model card): zapabob/Strata (Hakua), sin URL directa en la informacion disponible
- Divisor de shards: `tools/evolution/qwen4_split_fast.py` (ruta citada en la model card, sin URL directa)
