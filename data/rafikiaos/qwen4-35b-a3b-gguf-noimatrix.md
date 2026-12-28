# rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix

## Resumen

Qwen4-35B-A3B-GGUF-noimatrix es un conjunto de cuatro cuantizaciones GGUF no oficiales del modelo base Qwen/Qwen4-35B-A3B, publicadas por el usuario rafikiaos. El modelo original, desarrollado por el equipo Qwen de Alibaba Cloud, es un transformer de tipo mezcla de expertos (MoE) con unos 35.000 millones de parametros, de los cuales 3.000 millones se activan por token. El paquete de pesos completo almacena 55.518.065.792 valores porque el modelo incorpora ademas una tabla de embeddings n-grama de 20.500 millones de elementos y una cabeza MTP de 2.000 millones, aunque estas no anaden computo por token.

El problema que resuelven estas cuantizaciones es permitir la inferencia local en llama.cpp con un consumo de memoria mucho menor que los pesos en precision completa. La aportacion diferencial del autor es un procedimiento reproducible sin matriz de importancia (no importance matrix) ni datos de calibracion, con hashes SHA256 verificados, una lista de tensores preservados a mayor precision (keep.txt) y mediciones comparativas frente a una referencia Q8_0 de ggml-org.

La relevancia actual radica en que, aunque ya existen GGUF de Qwen4 publicados por otros, este repositorio documenta metricas de perplexidad, cumplimiento de reglas duras y preferencia por juicio por pares entre sus cuatro variantes, lo que permite elegir la cuantizacion segun la memoria disponible. Con 16.028 descargas y licencia Apache 2.0, los archivos son de texto unicamente: no incluyen proyector de vision ni cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), nombre GGUF `qwen4exp` |
| Parametros totales | 35.000 millones regulares + 20.500 millones de tabla de embeddings n-grama + 2.000 millones de MTP; 55.518.065.792 valores almacenados en total |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 131.072 tokens (medida por el autor con cache KV q8_0); no se indica en los metadatos si es nativa |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M y Q6_K (esta ficha cubre las cuatro); referencia Q8_0 de ggml-org no incluida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF, un unico archivo por cuantizacion, sin shards |

## Arquitectura y entrenamiento

Los archivos contienen el backbone de texto del modelo Qwen4-35B-A3B. La arquitectura es de tipo MoE con 35.000 millones de parametros regulares y 3.000 millones activos por token, a la que se anaden una tabla de embeddings n-grama de 20.500 millones de elementos y una cabeza MTP (multi-token prediction) de 2.000 millones. La tabla de embeddings funciona como un mecanismo de consulta (lookup) y no implica computo adicional por token. El nombre de arquitectura en los metadatos GGUF es `qwen4exp`. No se incluyen el proyector de vision (mmproj) ni el modelo borrador MTP.

El proceso de cuantizacion parte de los pesos originales en BF16 convertidos a un GGUF BF16, a partir del cual se genero cada cuantizacion, de modo que los errores no se acumulan entre cuantizaciones. Se utilizo el commit `1579b02545274244eb159d204218d8dfab37baf0` de llama.cpp y la revision `849378c8db0d4537b7c6731738147378729d8920` del repositorio base. No se empleo matriz de importancia ni datos de calibracion: es un baseline plano, por lo que las mediciones del autor no extrapolan a cuantizaciones con imatrix. El archivo `keep.txt` documenta los tensores mantenidos a mayor precision para reproducir la receta. No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (el registro de idiomas no esta disponible en los metadatos).
- Razonamiento de varios pasos y generacion de codigo: el autor reporta puntuaciones especificas en tareas de codigo (0,873 para Q4_K_M y 0,922 para la referencia Q8_0 sobre cinco tareas).
- Matematicas y resolucion de problemas como parte de la suite de 36 tareas evaluada por el autor.
- Inferencia local con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- No incluye capacidades de vision: el proyector mmproj no esta en estos archivos, pese a que la etiqueta `image-text-to-text` aparece heredada de la conversion.
- No incluye decodificacion especulativa con MTP: la cabeza MTP no esta en los archivos.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: IQ4_XS ocupa 21,6 GiB de VRAM tras la carga con contexto de 131.072 tokens y cache KV q8_0, por lo que puede ejecutarse en GPUs de 24 GiB como una RTX 4090. Es adecuado para prototipado y desarrollo sin infraestructura de nube.
- Servidor de inferencia en GPUs de gama profesional: Q5_K_M (26,7 GiB) o Q6_K (30,0 GiB) caben en A6000 (48 GiB) o A100 (40/80 GiB) y ofrecen la mejor calidad dentro de este repositorio segun las mediciones del autor.
- Generacion de codigo asistida en local: la puntuacion de codigo de Q4_K_M (0,873) y Q5_K_M frente a Q8_0 (0,922) sirve para elegir la variante segun el umbral de calidad exigido en pipelines de desarrollo.
- Entornos con memoria muy limitada: IQ4_XS es la opcion mas pequena (32,1 GB en disco, 21,6 GiB en GPU) para maquinas con GPU de 24 GiB y 16 GiB de RAM del sistema.
- Evaluacion comparativa de cuantizaciones: los resultados publicados (36 tareas, 3 pasadas con semillas fijas, perplexidad y juicio por pares) permiten reproducir la seleccion de cuantizacion en tareas propias.
- Procesamiento de documentos largos: el contexto medido de 131.072 tokens con cache KV q8_0 facilita tareas de resumen y analisis de textos extensos en local.
- Integracion en aplicaciones conversacionales mediante llama.cpp y endpoints compatibles con la API de chat, utilizando la plantilla de chat heredada del modelo base.

## Benchmarks y rendimiento

El autor publica mediciones propias en una suite de 36 tareas con 3 pasadas y semillas fijas, mas perplexidad. Seis de las 36 tareas fallaron en todas las pasadas y en todos los builds, incluido Q8_0. Las metricas agregadas disponibles son las siguientes:

| Build | Puntuacion media de suite | Perplexidad | Violaciones de reglas duras (en 3 pasadas) | Puntuacion de codigo (5 tareas) |
|---|---|---|---|---|
| IQ4_XS | no disponible | 7,6272 + 0,24 % sobre el minimo | 4 | no disponible |
| Q4_K_M | 0,918 en la peor pasada | no disponible | 2 | 0,873 |
| Q5_K_M | 0,948 (media mas alta) | minimo de las cinco: 7,6272 (dentro del ruido) | 1 | no disponible |
| Q6_K | 0,938 | no disponible | no disponible | no disponible |
| Q8_0 (ggml-org, referencia) | 0,945 | no disponible | 1 | 0,922 |

En juicio por pares, Q8_0 fue preferido a Q6_K en 37 de 58 comparaciones, Q6_K a Q8_0 en 21 y hubo 8 empates. La velocidad de decodificacion en una sola corriente no diferencio los builds. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM tras la carga, con contexto de 131.072 tokens y cache KV q8_0 (mediciones del autor): IQ4_XS 21,6 GiB; Q4_K_M 23,6 GiB; Q5_K_M 26,7 GiB; Q6_K 30,0 GiB; referencia Q8_0 37,3 GiB.
- RAM del sistema adicional a la GPU: unos 11 GiB para todos los builds medidos.
- Tamano en disco: 32,1 GB (IQ4_XS), 34,3 GB (Q4_K_M), 37,6 GB (Q5_K_M) y 41,2 GB (Q6_K).
- GPUs recomendadas: RTX 4090 (24 GiB) para IQ4_XS y Q4_K_M; A6000 (48 GiB) o A100 (40/80 GiB) para Q5_K_M y Q6_K; H100 (80 GiB) sin restricciones.
- Cabe en GPU de consumo: si, IQ4_XS y Q4_K_M en tarjetas de 24 GiB; Q5_K_M y Q6_K requieren GPUs de 32 GiB o mas.
- Opciones de despliegue: llama.cpp con un build que soporte la arquitectura `qwen4exp` (se uso el commit `1579b02545274244eb159d204218d8dfab37baf0`), endpoints compatibles con la libreria GGUF.
- Latencia y throughput: el autor indica que la velocidad de decodificacion en una sola corriente no diferencio los builds; no se publican cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B noimatrix (este repo) | Q8_0 de ggml-org | Qwen/Qwen4-35B-A3B (modelo base) |
|---|---|---|---|
| Parametros activos | 3.000 millones por token | 3.000 millones por token | 3.000 millones por token |
| Parametros almacenados | 55,5 mil millones | no disponible | 55,5 mil millones (metadatos) |
| Contexto medido | 131.072 tokens (cache KV q8_0) | igual (referencia usada) | no disponible |
| Cuantizaciones | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K | Q8_0 | pesos originales BF16 en el repositorio |
| Calidad en suite del autor | hasta 0,948 (Q5_K_M) | 0,945 | no evaluado en esta suite |
| VRAM tras carga | 21,6 a 30,0 GiB | 37,3 GiB | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (no indicada en la fuente) | Apache 2.0 |
| Mantenimiento | no oficial, autor individual | oficial ggml-org | oficial equipo Qwen |

No hay datos suficientes en la informacion proporcionada para comparar con otros modelos MoE de tamano similar (por ejemplo, alternativas de terceros) en parametros activos, contexto o rendimiento.

## Limitaciones y advertencias

- No oficial: el repositorio no esta afiliado ni respaldado por el equipo Qwen ni por ggml-org.
- Sin matriz de importancia: son baseline planos; las mediciones no dicen nada sobre cuantizaciones con imatrix, que pueden comportarse distinto.
- Sin vision ni decodificacion especulativa: los archivos solo contienen el backbone de texto; la etiqueta `image-text-to-text` esta heredada y no funciona con estos GGUF.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; como modelo de texto generativo presenta los riesgos habituales.
- Diferencias de calidad entre cuantizaciones: IQ4_XS registro la mayor perplexidad (+0,24 %) y mas violaciones de reglas duras (4 frente a 1 de Q8_0); Q4_K_M obtuvo la puntuacion de codigo mas baja (0,873 frente a 0,922).
- Seis de las 36 tareas de la suite fallaron en todos los builds, lo que indica limites en la evaluacion o en el modelo que el autor no desglosa.
- Idiomas soportados no disponibles en los metadatos; no se puede garantizar cobertura multilingue especifica sin probarlo.
- Compatibilidad de llama.cpp: requiere un build que reconozca la arquitectura `qwen4exp`; versiones antiguas no cargaran los archivos.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de pesos modificados conviene verificar el cumplimiento de las condiciones de atribucion del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion del autor (guia de archivos, FAQ y results.json): https://rafikiaos.com/models/qwen4-35b-a3b-gguf/
- Tooling: llama.cpp, commit 1579b02545274244eb159d204218d8dfab37baf0 (no se proporciona URL directa de ese commit en la informacion disponible)
- Archivos de referencia Q8_0 de ggml-org: mencionados en la model card sin URL en la informacion disponible
