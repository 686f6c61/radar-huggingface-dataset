# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear

## Resumen

Selenite-Qwen4-35B-A3B-Abliterated-Clear es una variante del modelo multimodal Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador) publicada por Tsotchke-Corporation. El modelo combina dos modificaciones: por un lado, una "abliteracion de rechazos" realizada con Heretic v2.1.0 (Trial 47, con 0/100 rechazos y una divergencia KL de 0,1727 frente al modelo original en 100 ensayos de Optuna), que elimina las respuestas de negativa del modelo base; por otro lado, una compresion sin perdidas mediante el esquema GeoRefine BCTX v2, que reduce el checkpoint BF16 de 113,68 GB a 74,55 GB (ratio 1,5249x, 10,4952 bits por peso) manteniendo una reconstruccion bit-exacta.

La relevancia practica de esta ficha reside en que el checkpoint comprimido cabe en una unica GPU de 96 GB (por ejemplo, H100 NVL o A100 80 GB con holgura limitada) en lugar de requerir dos, y ademas puede restaurarse de forma bit-identica al checkpoint BF16 original para usarse en cualquier motor de inferencia estandar (vLLM, SGLang, llama.cpp, Ollama, LM Studio, mlx-lm, transformers). El modelo conserva la torre de vision y los 31 tensores de cabezas de decodificacion especulativa MTP del modelo base, por lo que mantiene el pipeline image-text-to-text y la aceleracion mediante decodificacion especulativa.

La licencia declarada es Apache 2.0, heredada del modelo base. El modelo se publico el 15 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta qwen4_moe) con torre de vision y cabezas MTP de decodificacion especulativa |
| Parametros totales | 35.000 millones (segun el identificador 35B-A3B; no se detalla desglose por componente) |
| Parametros activos | 3.000 millones (segun el identificador A3B; no se detalla el numero exacto de expertos activos por token) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Checkpoint BF16 comprimido con GeoRefine BCTX v2 (10,4952 bpw); restaurable a BF16 bit-exacto; no se listan otros formatos cuantizados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete comprimido GeoRefine Clear (BCTX v2) con manifiesto SHA-256; restaurable a safetensors/BF16 para transformers, vLLM, SGLang, llama.cpp, Ollama, LM Studio y mlx-lm |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb), un transformer de mezcla de expertos (MoE) multimodal con 40 capas de lenguaje, 256 expertos enrutados por capa, embeddings por capa repartidos en 128 shards (Per-Layer Embeddings), torre de vision y 31 cabezas de decodificacion especulativa MTP. El checkpoint resultante contiene 1.466 tensores en total, todos preservados en la verificacion bit-exacta (1.466/1.466 sin discrepancias, con verificacion SHA-256 tras el roundtrip de decodificacion). Los 31 tensores mtp.* (1,72 GB) se restauran desde el modelo padre exacto.

El entrenamiento del modelo base (Qwen4-35B-A3B) no se documenta en la informacion proporcionada: no se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. La modificacion realizada por Tsotchke-Corporation consiste en una abliteracion de rechazos con Heretic v2.1.0 (100 ensayos de Optuna, Trial 47) aplicada sobre las capas 15 a 37 en BF16 completo, con un resultado medido de 0/100 rechazos y KL de 0,1727 respecto al modelo original. La compresion posterior con GeoRefine BCTX v2 es sin perdidas: el paquete final ocupa 74.552.803.006 bytes frente a los 113.684.810.802 bytes del BF16 original, con un ratio de 1,5249x y 10,4952 bits por peso. El manifiesto package/manifest.json tiene SHA-256 9ca4c24c10a9afe0d8610a32676387ab272f3c5faa53f38aa95c5f1daa5cb8f9.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B (no se detallan evaluaciones especificas en la informacion disponible).
- Decodificacion especulativa: conserva las 31 cabezas MTP del modelo padre, lo que permite acelerar la inferencia en motores que soporten MTP.
- Eliminacion de rechazos: la abliteracion Heretic v2.1.0 reduce las negativas del modelo a 0/100 en la evaluacion realizada, con una divergencia KL de 0,1727 frente al modelo original.
- Restauracion bit-exacta: el paquete comprimido puede decodificarse al BF16 original sin perdida de bits, lo que permite usar cualquier motor de inferencia estandar.
- Servicio directo con kernels GeoRefine Clear CUDA y Apple Silicon Metal E4M8, sin necesidad de restaurar el BF16.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada (se asumen heredadas del modelo base, pero no se documentan).

## Casos de uso

- Despliegue en una unica GPU de 96 GB: el paquete comprimido de 74,55 GB permite servir el modelo en una H100 NVL o una A100 de 80 GB con margen limitado, evitando la configuracion de dos GPU que exige el BF16 original de 113,68 GB. Es el caso de uso principal declarado por el autor.
- Investigacion sobre alineamiento y seguridad: la variante abliterada (0/100 rechazos, KL 0,1727) sirve para estudiar el efecto de eliminar los mecanismos de rechazo sobre el comportamiento del modelo en tareas de evaluacion de seguridad y red-teaming.
- Pipelines de vision-lenguaje: al conservar la torre de vision y el pipeline image-text-to-text, el modelo puede usarse para descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos escaneados.
- Restauracion y uso en motores estandar: el roundtrip bit-exacto permite decodificar el paquete a BF16 y cargarlo en vLLM, SGLang, llama.cpp, Ollama, LM Studio, mlx-lm o transformers sin cambios en el codigo de inferencia.
- Aceleracion con decodificacion especulativa: las 31 cabezas MTP restauradas permiten usar decodificacion especulativa en motores compatibles para reducir la latencia de generacion en produccion.
- Servicio directo con kernels GeoRefine Clear: en entornos CUDA o Apple Silicon Metal, los kernels E4M8 permiten servir el modelo comprimido sin restaurar el BF16, ahorrando espacio en disco y tiempo de carga.
- Verificacion de integridad en produccion: el manifiesto SHA-256 y la verificacion bit-exacta de los 1.466 tensores permiten auditar la procedencia y la integridad del checkpoint antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones de la abliteracion (0/100 rechazos, KL 0,1727 en 100 ensayos de Optuna, Trial 47) y de la compresion (ratio 1,5249x, 10,4952 bpw, 1.466/1.466 tensores bit-exactos). No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete comprimido ocupa 74,55 GB (69,43 GiB) en disco; el BF16 restaurado ocupa 113,68 GB (105,88 GiB). La VRAM necesaria para inferencia depende del motor y de la longitud de contexto, pero el autor indica que el paquete comprimido cabe en una GPU de 96 GB.
- GPU recomendadas: H100 NVL (96 GB) para el paquete comprimido; el BF16 restaurado requiere dos GPU de 80 GB o una de 96 GB con margen muy ajustado.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en BF16 ni en el paquete comprimido de 74,55 GB. No se documentan cuantizaciones de menor precision.
- Opciones de despliegue: GeoRefine Clear CUDA y Apple Silicon Metal E4M8 para servir el paquete comprimido directamente; vLLM, SGLang, llama.cpp, Ollama, LM Studio, mlx-lm y transformers tras restaurar el BF16 bit-exacto.
- Latencia y throughput: no disponible en la informacion proporcionada. La presencia de 31 cabezas MTP sugiere soporte de decodificacion especulativa, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Abliterated-Clear | 35B totales / 3B activos (MoE) | No disponible | Sin benchmarks publicados; 0/100 rechazos, KL 0,1727 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb) |
| Otras variantes abliteradas de Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa solida que permite la informacion disponible es frente al modelo base Qwen/Qwen4-35B-A3B: misma arquitectura, mismos 1.466 tensores y misma licencia, con la diferencia de la abliteracion Heretic (0/100 rechazos, KL 0,1727) y la compresion GeoRefine BCTX v2 (74,55 GB frente a 113,68 GB). No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo (0/100 en la evaluacion del autor), lo que implica que el modelo puede generar contenido que el modelo base rechazaria. No es apto para despliegues en produccion sin filtros de seguridad externos.
- La divergencia KL de 0,1727 respecto al modelo original indica que la abliteracion no es neutra: puede degradar capacidades o introducir sesgos no medidos. No se publican benchmarks que cuantifiquen ese impacto.
- No se dispone de datos sobre sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.
- El paquete comprimido requiere los kernels GeoRefine Clear (CUDA o Apple Silicon Metal E4M8) o una restauracion previa al BF16; no es un checkpoint safetensors estandar cargable directamente por transformers sin ese paso.
- El modelo no cabe en GPU de consumo; el despliegue en produccion exige hardware de 80-96 GB de VRAM o configuraciones multi-GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y se publico el 15 de diciembre de 2026: no hay validacion independiente de la comunidad.
- La longitud de contexto no se documenta, lo que impide planificar cargas con ventanas largas sin verificar el config del modelo base.
- El modelo base Qwen/Qwen4-35B-A3B no documenta en la informacion proporcionada sus datos de entrenamiento ni sus fases de alineamiento, por lo que no se puede evaluar el impacto de la abliteracion sobre el alineamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recibo de procedencia (relativo al repo): provenance/heretic_trial47_provenance.json
- Recibo de compresion (relativo al repo): package/clear_pack_receipt.json
- Manifiesto del paquete (relativo al repo): package/manifest.json (SHA-256 9ca4c24c10a9afe0d8610a32676387ab272f3c5faa53f38aa95c5f1daa5cb8f9)
