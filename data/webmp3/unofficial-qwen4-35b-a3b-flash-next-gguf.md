# webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next-GGUF

## Resumen

Unofficial-Qwen4-35B-A3B-Flash-Next es una edicion hibrida de la comunidad, publicada por el usuario webmp3, sobre el modelo base Qwen/Qwen4-35B-A3B. No es un lanzamiento oficial del equipo Qwen. Su rasgo distintivo es el injerto de una tabla de busqueda N-gram de 320 millones de filas (base de 20M) procedente de Qwen/Qwen3.8-Flash-Next, que sustituye a la tabla nativa de 160 millones de filas (base de 10M) en el mecanismo de Per-Layer N-Gram Embeddings (PLE) de la arquitectura qwen4exp.

El modelo mantiene el presupuesto de aproximadamente 3B de parametros activos por token del MoE original, mientras el conteo total de parametros reportado en safetensors asciende a 76.856.428.416. La edicion se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_XL dinamico de Unsloth), dividida en dos shards, con un proyector de vision F16 heredado del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una tecnica poco habitual de expansion de memoria lexica via PLE sin coste computacional activo adicional; por otro, ilustra los riesgos de las ediciones no oficiales (dependencia de versiones concretas de llama.cpp, incompatibilidad de shards, validacion limitada). La licencia declarada es apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Per-Layer N-Gram Embeddings (PLE), arquitectura qwen4exp |
| Parametros totales | 76.856.428.416 (dato de safetensors del modelo base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (mezcla dinamica: Q5_K 38,24%, Q4_K 29,33%, Q6_K 23,08%, Q8_0 7,53%, IQ4_NL 1,16%, F32/BF16 0,67% en shard 1; IQ4_NL 100% en shard 2) |
| Idiomas soportados | en, de, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards) + mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

La arquitectura de base es un transformer con mezcla de expertos (MoE) de 40 capas, con expertos compartidos y capas de atencion completa, sobre la que se aplica el mecanismo PLE de qwen4exp: una tabla de embeddings N-gram con hash que inyecta memoria lexica de bigramas y trigramas directamente en la capa 1 mediante `per_layer_token_embd.weight`, sin coste de computo activo adicional por token. La edicion Flash-Next amplia esa tabla de 160.000.768 filas (base 10M) a 320.001.536 filas (base 20M), duplicando el tamano del shard 2 de 11,52 GB a 23,04 GB.

El procedimiento de construccion descrito en la model card consiste en proyectar por cabeza la tabla de 160 dimensiones por cabeza (2560 dimensiones totales) del modelo Flash-Next al interfaz PLE de 128 dimensiones de Qwen4 (16 x 160 a 128), con inicializacion mediante calibracion Ridge + SVD, y refinamiento conjunto de extremo a extremo con destilacion KL + CE sobre Modal H200. Se entrenaron 800 pasos con 13,1M de tokens, ajustando `w_svd`, `blk.1.ple_*`, hiperconexiones, expertos compartidos en las 40 capas y capas de atencion completa, con cuantizacion consciente mediante straight-through IQ4_NL. La model card fija `tokenizer.ggml.pre = "qwen35"` para compatibilidad con llama.cpp b12973 o superior.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles, aleman y chino.
- Razonamiento de multiples pasos heredado del modelo base, aunque no validado de forma independiente en esta edicion.
- Entrada de imagen y video mediante el proyector de vision `mmproj-F16.gguf` heredado del modelo base.
- Memoria lexica N-gram ampliada para mejorar la perplejidad en dominios con vocabulario repetitivo (la model card reporta mejora en DE/EN held-out).
- Compatibilidad con endpoints y con llama.cpp moderno para despliegue local.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre PLE y memorias lexicas N-gram: el modelo sirve como banco de pruebas para estudiar como afecta duplicar la tabla N-gram (10M a 20M) a la perplejidad y al comportamiento generativo, con una linea base medible (1,8484 frente a 1,8345 de PPL).
- Generacion de texto en aleman e ingles con vocabulario tecnico repetitivo: la tabla N-gram ampliada inyecta memoria de bigramas y trigramas en la capa 1 sin coste activo, lo que puede beneficiar a dominios como documentacion legal o manuales tecnicos.
- Despliegue local en estaciones con GPU de 32 GB o 48 GB: el reparto de shards permite mantener los 22,74 GiB de pesos en VRAM y transmitir la tabla N-gram desde NVMe, habilitando inferencia privada sin servicios en la nube.
- Prototipado multimodal en local: con `mmproj-F16.gguf` se puede procesar imagen y video en flujos de captioning o descripcion de documentos, aunque la validacion de calidad queda pendiente.
- Evaluacion comparativa de cuantizaciones: el desglose detallado de tipos de cuantizacion por shard lo convierte en un caso de estudio para medir el impacto de IQ4_NL en tablas de embeddings frente a Q4_K_XL en el tronco MoE.
- Pruebas de compatibilidad de llama.cpp: util para verificar el comportamiento de `--lazy-mode auto`, `-ot "per_layer_token_embd=CPU"` y `--n-cpu-moe` en versiones b12973 o superiores.
- Fine-tuning experimental o destilacion sobre el tronco MoE: el tronco de 40 capas con expertos compartidos admite tecnicas de adaptacion, aunque la licencia y la falta de validacion desaconsejan uso en produccion critica.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de perplejidad con `llama-perplexity` (b13032, CUDA, held-out DE/EN, contexto 512, 12 chunks):

| Variante | Shard 1 | Shard 2 | PPL DE/EN held-out |
|---|---:|---:|---:|
| Qwen4-35B-A3B-UD-Q4_K_XL (referencia) | 24,72 GB | 11,52 GB | 1,8484 +/- 0,05304 |
| Adaptador local v1 (SVD-128 + Ridge, sin destilar) | 24,72 GB | 23,04 GB | 2,3352 +/- 0,07915 |
| Adaptador local v2 (Ridge 1,2M tokens, sin destilar) | 24,72 GB | 23,04 GB | 2,2745 +/- 0,07867 |
| Esta release (destilada de extremo a extremo) | 24,72 GB | 23,04 GB | 1,8345 +/- 0,04700 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La mejora de PPL frente a la referencia es de aproximadamente 0,014 puntos, con solapamiento de intervalos de confianza, por lo que la significancia estadistica no esta demostrada.

## Requisitos de hardware

- VRAM para pesos en GPU: 24,42 GB (22,74 GiB) con `-ngl 99`, excluyendo la tabla N-gram y el embedding de tokens.
- Tabla N-gram Flash-Next: 23,04 GB, no se carga en VRAM por defecto; se lee desde disco con `--lazy-mode auto` o se fija en RAM del sistema con `-ot "per_layer_token_embd=CPU"`.
- Embedding de tokens: 0,29 GB (0,27 GiB) en RAM del sistema.
- GPU de 32 GB o 48 GB (o 64 GB de memoria unificada tipo Strix Halo o Apple Silicon): caben los pesos completos con unos 9,3 GiB libres para KV cache y `mmproj-F16.gguf` (8,4 GiB con vision).
- GPU de 24 GB (RTX 3090, RTX 4090): quedan unos 1,26 GiB tras los pesos, por lo que se requiere `--no-mmproj-offload` con contexto corto o descarga parcial de capas MoE a RAM con `--n-cpu-moe 4` a `--n-cpu-moe 8`.
- GPU de 16 GB: requiere descarga parcial de capas MoE a CPU; la model card indica que no se ha probado en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp b12973 o superior (Vulkan, CUDA, CPU); no se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | PPL DE/EN (c=512) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Unofficial-Qwen4-35B-A3B-Flash-Next (esta ficha) | 76,86B | ~3B | no disponible | 1,8345 | apache-2.0 | GGUF, 2 shards, comunidad |
| Qwen4-35B-A3B-UD-Q4_K_XL (referencia upstream) | 76,86B | ~3B | no disponible | 1,8484 | apache-2.0 | GGUF, oficial |
| webmp3/Unofficial-Qwen4-25B-A3B-GGUF | no disponible | ~3B | no disponible | no disponible | apache-2.0 | GGUF, comunidad |
| webmp3/Unofficial-Qwen4-19B-A3B-GGUF | no disponible | ~3B | no disponible | no disponible | apache-2.0 | GGUF, comunidad |

La tabla se limita a los modelos citados en la informacion disponible; no se dispone de datos de benchmarks estandar para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo no oficial: no procede del equipo Qwen y no cuenta con validacion ni soporte del mismo.
- La mejora de perplejidad (1,8345 frente a 1,8484) es marginal y los intervalos de confianza se solapan; no hay evidencia de mejora en tareas generativas reales.
- Los shards no son intercambiables con los del modelo upstream ni con borradores locales v1/v2; descargar solo uno de los dos produce un modelo invalido.
- Requiere llama.cpp b12973 o superior y la etiqueta de tokenizer `qwen35`; versiones anteriores pueden fallar sin `--override-kv`.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de uso o validacion por terceros.
- Idiomas limitados a en, de y zh; no se declara soporte de castellano.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; se heredan los del modelo base sin auditoria adicional.
- La cuantizacion IQ4_NL de la tabla N-gram puede introducir perdida de fidelidad en la memoria lexica, aunque la model card reporta entrenamiento consciente de cuantizacion.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base y de Qwen3.8-Flash-Next antes de uso comercial.
- No hay datos de contexto maximo, tool calling ni modo thinking, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Origen de la tabla N-gram: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Edicion compacta 25B: https://huggingface.co/webmp3/Unofficial-Qwen4-25B-A3B-GGUF
- Edicion compacta 19B: https://huggingface.co/webmp3/Unofficial-Qwen4-19B-A3B-GGUF
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
