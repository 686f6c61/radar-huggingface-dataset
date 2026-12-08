# Ternii/Qwen4-35B-A3B-TR2.53-G

## Resumen

Qwen4-35B-A3B-TR2.53-G es una traduccion cuantizada del modelo Qwen4-35B-A3B del equipo Qwen, publicada por el usuario Ternii (Wai Chung) bajo licencia Apache-2.0. No se trata de un modelo nuevo ni de un fine-tuning: es el mismo modelo base, con la misma arquitectura, tokenizador y plantilla de chat, pero cuyos pesos se almacenan como digitos ternarios (trits) en lugar de BF16. La cuantizacion, denominada TR Quantisation, codifica cada peso como un entero pequeno sobre una rejilla simetrica de 9 o 27 niveles, con una escala de 16 bits por grupo de pesos, sin reentrenamiento ni ajuste posterior.

El resultado es una media de 2.53 trits por peso contando la tabla de embeddings n-gram (2.25 sin ella), lo que reduce el peso en memoria de GPU a unos 18.11 GiB en servicio, incluyendo las cabezas MTP y de borrador. El repositorio ocupa 33.3 GB, de los cuales 13.8 GB corresponden a un fichero de tabla de embeddings n-gram que el runtime lee desde el SSD en lugar de mantenerlo en memoria. El modelo se sirve exclusivamente mediante vLLM 0.32.0 con el plugin `tritq-qwen38` version 0.4, que anade el metodo de cuantizacion `trit`.

La relevancia de esta publicacion es doble: por un lado, demuestra que es posible comprimir un modelo MoE de 35B parametros totales a una representacion ternaria manteniendo la precision del modelo original en los benchmarks evaluados; por otro, expone las limitaciones practicas de la aproximacion, ya que esta version decodifica a 102.9 tokens/s frente a los 182.3 tokens/s de la release anterior Qwen3.6-35B-A3B TR2.25-G del mismo autor, y requiere un runtime propietario y una unidad NVMe local para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con hyper-connections y cabeza de prediccion multi-token (MTP); pesos en trits |
| Parametros totales | 10.599.266.211 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuracion de referencia (`--max-model-len 16384`); no se especifica el maximo del modelo base |
| Tipos de cuantizacion | TR Quantisation ternaria: 2.53 trits por peso de media (2.25 sin la tabla n-gram), rejilla simetrica de 9 o 27 niveles, escala de 16 bits por grupo, codigos de capas lineales calibrados con GPTQ |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tensores trit empaquetados) + `ngram_tq27.bin` (tabla de embeddings n-gram empaquetada a 3 trits por fila) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) que incorpora hyper-connections (mezcladores entre capas) y una cabeza de prediccion multi-token (MTP) utilizada para decodificacion especulativa. La traduccion TR2.53-G no modifica esta arquitectura: conserva los enrutadores, los pesos de hyper-connection, las normas y la cabeza MTP en BF16 tal como aparecen en el checkpoint original de Qwen, y solo convierte las capas lineales y la cabeza de salida a representacion ternaria. La tabla de embeddings n-gram se almacena aparte como filas empaquetadas de 3 trits y el runtime la lee desde disco.

No hubo reentrenamiento ni fine-tuning: los codigos ternarios de las capas lineales se calibraron con GPTQ a partir de los pesos BF16 de Qwen, y el resto de componentes se cuantiza en carga a los mismos valores de 8 bits del checkpoint GGUF del mismo autor, verificados bit a bit. Los datasets listados en la model card (OpenCodeInstruct, hendrycks_math, gsm8k, oasst2, aya_dataset) corresponden al material de calibracion y evaluacion, no a un entrenamiento del modelo. La decodificacion especulativa MTP se activa con un umbral de confianza (`draft_confidence_threshold` 0.7, profundidad de fallback 3) y en la benchmark de un usuario acepta el 76 % de los tokens borrador, con 2.17 tokens por paso de verificacion.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso, con modo thinking desactivable mediante `chat_template_kwargs` (`enable_thinking: false`); las benchmarks del autor se ejecutaron con thinking off.
- Generacion de codigo, respaldada por el uso de OpenCodeInstruct en la calibracion y evaluacion.
- Razonamiento matematico, con evaluacion sobre GSM8K y Hendrycks MATH.
- Capacidades multilingues limitadas: la model card declara unicamente ingles, aunque se uso aya_dataset en el proceso.
- Decodificacion especulativa con MTP y parada por confianza del borrador, que acelera la generacion en vLLM.
- Servicio mediante API compatible con OpenAI a traves de vLLM.
- No incluye vision: el encoder visual fue eliminado del repositorio y el servicio se lanza con `--language-model-only`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat e instrucciones en ingles sobre infraestructura con una sola GPU: el modelo ocupa 18.11 GiB en memoria de servicio y se puede lanzar con `--gpu-memory-utilization 0.6` en un DGX Spark, lo que lo hace adecuado para asistentes conversacionales autoalojados con contexto de 16.384 tokens.
- Generacion de codigo en pipelines internos: al estar calibrado y evaluado con OpenCodeInstruct y servirse mediante una API compatible con OpenAI, puede integrarse en herramientas de autocompletado o revision de codigo que ya hablen el protocolo de OpenAI.
- Razonamiento matematico asistido: los resultados en GSM8K y Hendrycks MATH del modelo base se mantienen en esta traduccion, por lo que sirve para tutoria o verificacion de calculos en entornos educativos.
- Despliegue en hardware con memoria limitada: la representacion ternaria reduce el peso en GPU a 18.11 GiB frente a lo que exigiria un checkpoint BF16 de 35B parametros, lo que permite ejecutar el modelo en una unica GPU de 24 GB o en un DGX Spark.
- Experimentacion con cuantizacion ternaria: investigadores que estudien tecnicas de compresion extrema pueden usar este repositorio y su runtime como referencia reproducible, comparando los codigos y escalas con el GGUF equivalente.
- Evaluacion comparativa de runtimes: al existir una version GGUF para llama.cpp y esta version para vLLM con resultados equivalentes en benchmarks, sirve para medir el coste de servir el mismo modelo ternario en dos stacks distintos.
- Procesamiento por lotes de documentos en ingles: con 16.384 tokens de contexto y decodificacion especulativa configurable, es viable para resumen y extraccion sobre lotes moderados, aunque el throughput cae a 38.4 tokens/s por usuario con 8 usuarios concurrentes.

## Benchmarks y rendimiento

La model card no publica una tabla de resultados por benchmark con puntuaciones numericas; indica que el modelo puntua al mismo nivel que la misma traduccion ejecutada con llama.cpp en los cuatro benchmarks principales y en matematicas multilingues, sin diferencias significativas item a item. Los datos de rendimiento disponibles son de velocidad y memoria:

| Metrica | Qwen4-35B-A3B TR2.53-G | Qwen3.6-35B-A3B TR2.25-G | Ratio |
|---|---|---|---|
| Decodificacion, 1 usuario (tokens/s) | 102.9 | 182.3 | x0.56 |
| Respuestas largas, 1 / 4 / 8 usuarios (tokens/s) | 99.2 / 54.4 / 38.4 | 161.9 / 81.5 / 54.1 | x0.61 / x0.67 / x0.71 |
| Procesamiento de prompt de 2.048 tokens (tokens/s) | ~2.9k | ~3.4k | x0.84 |
| Pesos en GPU en servicio (GiB) | 18.11 | 17.43 | +0.7 GiB |
| Descarga (GB) | 33.3 | 18.0 | mayor |
| Tokens borrador aceptados (1 usuario) | 76 % | 83 % | — |
| Tokens por paso de verificacion | 2.17 | 2.87 | — |

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K) con cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18.11 GiB de pesos en memoria de servicio, incluyendo cabezas MTP y de borrador; la configuracion de referencia usa `--gpu-memory-utilization 0.6` sobre un DGX Spark.
- GPU recomendadas: el autor valida el despliegue en NVIDIA DGX Spark; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: con 18.11 GiB de pesos, encaja en GPUs de 24 GB o mas, aunque no hay validacion publicada en RTX 4090 ni en otras tarjetas consumer.
- Almacenamiento: requiere una unidad NVMe local, ya que la tabla n-gram de 13.8 GB se lee desde el SSD durante la inferencia y no se mantiene en memoria.
- Opciones de despliegue: exclusivamente vLLM 0.32.0 con el plugin `tritq-qwen38` 0.4 (imagen Docker `ghcr.io/ternii-ai/tritq-qwen38:0.4`); existe una version GGUF equivalente para llama.cpp en macOS publicada por el mismo autor.
- Latencia y throughput: 102.9 tokens/s en decodificacion con un usuario y ~2.9k tokens/s de procesamiento de prompt de 2.048 tokens en DGX Spark, con decodificacion especulativa MTP activada.
- Ajustes relevantes: `--max-model-len 16384`, `--max-num-seqs 8`, `--moe-backend triton`, `--language-model-only` y `--speculative-config` con `num_speculative_tokens` 6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad (1 usuario) | Pesos en GPU | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B TR2.53-G (este) | 10.599.266.211 (safetensors) | 16.384 configurado | 102.9 tokens/s | 18.11 GiB | Apache-2.0 | vLLM + plugin tritq-qwen38 |
| Qwen3.6-35B-A3B TR2.25-G (mismo autor) | no disponible | no disponible | 182.3 tokens/s | 17.43 GiB | no disponible | vLLM + plugin tritq-qwen36 |
| Qwen4-35B-A3B (base BF16) | 35B (segun nombre) | no disponible | no disponible | no disponible | Apache-2.0 | vLLM estandar |
| Checkpoint NVFP4 de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible (no encontrado en Hugging Face a 2026-12-07) |

La comparacion con el modelo base en BF16 no puede completarse porque la informacion proporcionada no incluye sus requisitos de memoria ni su rendimiento. El autor senala que no existe un checkpoint NVFP4 de Qwen4-35B-A3B en Hugging Face en la fecha de publicacion, por lo que no hay comparacion directa con esa cuantizacion.

## Limitaciones y advertencias

- Solo ingles declarado: la model card lista unicamente `en`, aunque se uso aya_dataset en la calibracion; el rendimiento en otros idiomas no esta documentado.
- Sin vision: el encoder visual fue eliminado del repositorio y el servicio se lanza con `--language-model-only`.
- Runtime propietario y versionado: requiere vLLM 0.32.0 y el plugin `tritq-qwen38` 0.4 exactamente; los niveles de trit por modulo y las filas n-gram de 128 son nuevos en esa version y no funcionan en versiones anteriores.
- Dependencia de almacenamiento local: la tabla n-gram de 13.8 GB se lee desde el SSD en tiempo de ejecucion, por lo que el modelo no funciona correctamente sobre almacenamiento en red o discos lentos.
- Rendimiento inferior a la release anterior del mismo autor: decodifica a x0.56 de velocidad y requiere una descarga de 33.3 GB frente a 18.0 GB, con un consumo de memoria ligeramente superior.
- Menor aceptacion de borradores MTP (76 % frente a 83 %), lo que reduce la eficacia de la decodificacion especulativa.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion ternaria no lo mitiga y el autor no publica evaluaciones de fidelidad factual.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el runtime deben cumplir sus propias condiciones; verificar la licencia del plugin antes de desplegar en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en la fecha de consulta, sin validacion independiente de los resultados mas alla de las pruebas del autor.
- La model card marca `inference: false` en el frontmatter, lo que puede afectar a la integracion automatica en plataformas de inferencia gestionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.53-G
- Version GGUF del mismo autor: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.53-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime y plugin vLLM: https://github.com/ternii-ai/tritq-vllm
- Imagen Docker: ghcr.io/ternii-ai/tritq-qwen38:0.4
