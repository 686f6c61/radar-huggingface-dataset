# sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp es una cuantizacion de 6 bits en formato oQh (trellis, oQh v2) del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune orientado a razonamiento eficiente de Qwen/Qwen4-35B-A3B. Lo publica el usuario sprisa y esta pensado para ejecutarse en Apple Silicon mediante oMLX 0.8.6rc2 o superior, no siendo compatible con mlx-lm, mlx-vlm ni versiones anteriores de oMLX.

El checkpoint incluye el modelo de lenguaje, la tabla de embeddings n-gram, el codificador de vision y la cabeza de prediccion multi-token (MTP), por lo que soporta decodificacion especulativa Lightning MTP en oMLX. La particularidad de esta variante es que la tabla n-gram (20.5B valores, 41 GB) se conserva en BF16 sin cuantizar, lo que reduce la divergencia KL respecto a BF16 un 7% frente a la variante oQ6h estandar, a cambio de 23 GB adicionales en disco.

La relevancia practica radica en el mecanismo SSD N-gram Offload de oMLX: al no existir multiplicaciones contra la tabla, esta puede residir en disco y leerse solo las filas necesarias por token (256 bytes por consulta, menos de 1 MB/s a velocidades normales de decodificacion). Con el offload activado, el modelo ocupa 30.1 GB de pesos en memoria, los mismos que la variante oQ6h; con el offload desactivado, requiere 71.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con tabla de embeddings n-gram y cabeza MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6h (6 bits, grupo 32; formato oQh trellis v2); tabla n-gram en BF16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato oQh v2, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Qwen4 con 35B parametros totales y 3B activos, segun la nomenclatura del propio identificador. Ademas del embedding de tokens habitual, Qwen4 incorpora una tabla de lookup n-gram de 20.5B valores: para cada token, el modelo consulta varias filas indexadas por pares y triples de tokens recientes y las suma a su estado oculto cerca del inicio de la red. Esta tabla no interviene en operaciones matriciales, lo que permite mantenerla en SSD sin penalizacion significativa. El checkpoint tambien incluye un codificador de vision (pipeline image-text-to-text) y una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa Lightning MTP.

El proceso de cuantizacion se realizo en oMLX v0.8.6rc2 con nivel oQ6 y precision oQh, partiendo de sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp y sustituyendo su tabla n-gram de 6 bits por la tabla BF16 del checkpoint fuente ukisai/Swift-Qwen4-35B-A3B. Solo cambian 128 shards de la tabla y sus 128 entradas de cuantizacion en config.json; el resto de tensores es identico bit a bit al build oQ6h. La sensibilidad se midio sobre ukisai/Swift-Qwen4-35B-A3B-MLX-8bit y la calibracion uso la imatrix oqe_code_multilingual (384 muestras x 512 tokens, 99.95% de expertos enrutados activos). El informe completo se distribuye como oq_imatrix_report.json. No hay datos disponibles sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto, razonamiento y modo de razonamiento configurable (la evaluacion del autor usa reasoning effort xhigh).
- Procesamiento de imagen y texto (pipeline image-text-to-text, con codificador de vision incluido en el checkpoint).
- Decodificacion especulativa mediante cabeza MTP (Lightning MTP en oMLX).
- Capacidades de codigo: la calibracion emplea una imatrix orientada a codigo multilingue (oqe_code_multilingual).
- Capacidad multilingue: no disponible como lista explicita, aunque la imatrix de calibracion es multilingue.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico de alta dificultad en local: el modelo se evalua con GPQA-Diamond en modo xhigh, por lo que es adecuado para preguntas de nivel experto ejecutadas en un Mac con Apple Silicon sin depender de la nube.
- Analisis de documentos con imagenes: al incluir codificador de vision y pipeline image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con texto en un flujo unico.
- Asistente de programacion en estacion de trabajo: la imatrix de calibracion orientada a codigo multilingue sugiere buen comportamiento en tareas de codigo, y el formato MLX permite ejecutarlo integrado en herramientas locales sobre macOS.
- Despliegue con memoria limitada: con SSD N-gram Offload activado los pesos ocupan 30.1 GB, lo que permite ejecutar un MoE de 35B en equipos de 64 GB o menos, reservando el resto para KV cache y buffers.
- Evaluacion y benchmarking reproducible: el checkpoint publica el informe de calibracion y las instrucciones del harness (UkisAI/Benchmark_configs), util para comparar cuantizaciones con la misma configuracion de muestreo.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite probar Lightning MTP en oMLX sin necesidad de artefactos adicionales.
- Investigacion sobre cuantizacion de tablas de embeddings: la comparativa entre builds oQ6h y oQ6h-ngram (KL 0.026 frente a 0.024) sirve como caso de estudio del impacto de cuantizar tablas de lookup.

## Benchmarks y rendimiento

El autor reporta evaluacion en GPQA-Diamond con el harness de UkisAI (benchmarks/gpqa.py), reasoning effort xhigh, temperature 1.0, top_p 0.95, top_k 20, limite de salida de 100k tokens, una peticion a la vez y tabla n-gram en memoria. Los builds de sprisa se ejecutaron con una sola semilla (seed 0, 198 preguntas). La informacion proporcionada se corta antes de incluir las puntuaciones numericas, por lo que no se dispone de resultados de GPQA-Diamond.

| Metrica | oQ6h-ngram (este modelo) | oQ6h | oQ3h-ngram | oQ3h | oQ8e |
|---|---|---|---|---|---|
| Disco | 71.6 GB | 48.5 GB | 59.0 GB | 30.9 GB | 62.1 GB |
| Memoria con SSD N-gram Offload on | 30.1 GB | 30.1 GB | 17.8 GB | 17.8 GB | 38.1 GB |
| Memoria con offload off | 71.1 GB | 48.1 GB | 58.8 GB | 30.6 GB | 61.1 GB |
| KL respecto a BF16 (menor es mejor) | 0.024 | 0.026 | 0.089 | 0.097 | 0.023 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria de pesos medida en oMLX: 30.1 GB con SSD N-gram Offload activado; 71.1 GB con el offload desactivado. KV cache y buffers de runtime se suman a estas cifras.
- Las mediciones del autor se realizaron en un Apple Silicon M5 Ultra con 96 GB de memoria unificada.
- Compatibilidad: requiere oMLX 0.8.6rc2 o superior; mlx-lm, mlx-vlm y versiones anteriores de oMLX no pueden cargarlo. No es un checkpoint GGUF ni esta pensado para CUDA/vLLM.
- Con offload activado, el modelo cabe en equipos Apple Silicon de 64 GB dejando margen para KV cache; la variante oQ3h-ngram (17.8 GB) es la opcion para equipos mas ajustados.
- Requiere Trust Remote Code activado, ya que el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: no disponibles. El autor indica que las lecturas de la tabla n-gram suponen menos de 1 MB/s de disco a velocidades normales de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria (offload on) | KL vs BF16 | Licencia | Runtime |
|---|---|---|---|---|---|---|---|
| sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp (este) | 35B / 3B activos | no disponible | oQ6h, n-gram BF16 | 30.1 GB | 0.024 | apache-2.0 | oMLX 0.8.6rc2+ |
| sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp | 35B / 3B activos | no disponible | oQ6h, n-gram 6 bits | 30.1 GB | 0.026 | apache-2.0 | oMLX 0.8.6rc2+ |
| sprisa/Swift-Qwen4-35B-A3B-oQ3h-ngram-mtp | 35B / 3B activos | no disponible | oQ3h, n-gram BF16 | 17.8 GB | 0.089 | apache-2.0 | oMLX 0.8.6rc2+ |
| sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp | 35B / 3B activos | no disponible | oQ8e estandar MLX | 38.1 GB | 0.023 | apache-2.0 | MLX estandar |
| Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp | 35B / 3B activos | no disponible | oQ6h, n-gram BF16 | no disponible | no disponible | no disponible | oMLX |

Frente al build oQ6h, este modelo iguala el uso de memoria con offload activado y reduce la divergencia KL un 7%, a costa de 23 GB mas de disco. Frente a oQ8e, este ultimo tiene menor drift (0.023) pero usa 8 GB mas de memoria y no requiere oMLX. Frente a oQ3h-ngram, este ultimo ahorra 12.3 GB de memoria con un drift aproximadamente 3.7 veces mayor.

## Limitaciones y advertencias

- Solo funciona en oMLX 0.8.6rc2 o superior; no es cargable en mlx-lm, mlx-vlm ni versiones antiguas de oMLX.
- Requiere Trust Remote Code activado: el tokenizer y el renderizado de chat ejecutan codigo Python del repositorio, lo que implica revisar dicho codigo antes de usarlo en produccion.
- Con SSD N-gram Offload desactivado, la tabla n-gram de 41 GB se carga en memoria y el modelo necesita 71.1 GB, lo que puede provocar fallos de memoria en equipos de 64 GB.
- El tamano del repositorio (71.6 GB) es considerable y la descarga y el almacenamiento requieren planificacion.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado.
- La evaluacion publicada usa una sola semilla (198 preguntas), con un error estandar que el autor indica como apreciable; los resultados no deben tratarse como definitivos.
- No hay informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B y del original Qwen/Qwen4-35B-A3B antes de desplegar.
- El formato oQh es propietario de oMLX y no es portable a otros runtimes como vLLM, TGI o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ6h: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp
- Variante oQ8e: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Variante oQ3h-ngram: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-ngram-mtp
- Variante oQ3h: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp
- Build de referencia del autor de oMLX: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-mtp
- Build n-gram de referencia del autor de oMLX: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
- Checkpoint de sensibilidad: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Runtime oMLX: https://github.com/jundot/omlx
- Harness de evaluacion: https://github.com/UkisAI/Benchmark_configs
