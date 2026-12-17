# scottlowry/Qwen3.8-Flash-Next-oQ4e-ngram-mtp

## Resumen

Qwen3.8-Flash-Next-oQ4e-ngram-mtp es una cuantizacion mixta del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario scottlowry en Hugging Face. El checkpoint se ha generado con la herramienta oQ (oMLX v0.8.6rc2) y se distribuye en formato MLX safetensors, pensado para ejecucion en Apple Silicon a traves del framework MLX. El repositorio ocupa 178,1 GB y contiene 180.000 millones de pesos logicos, de los cuales 51.200 millones corresponden a una tabla de embeddings N-gram que domina el almacenamiento.

La particularidad de esta version es la combinacion de cuantizacion de precision mixta (afina 4 bits y 8 bits con distintos tamanos de grupo, mas una parte en BF16) con una cabeza MTP (multi-token prediction) y una tabla N-gram. El resultado es una media efectiva de 4,700 bits por peso si se excluye la tabla N-gram, o 7,914 bits por peso considerando el checkpoint completo. Es relevante para desarrolladores que quieran ejecutar un modelo de la familia Qwen con decodificacion especulativa y aceleracion por N-gram en hardware Apple, reduciendo el peso del transformer a ~4,5 bits por peso.

No se dispone de informacion sobre la licencia, los idiomas soportados ni el pipeline de la model card, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP y tabla de embeddings N-gram (familia Qwen, variante Flash-Next); detalles internos no disponibles |
| Parametros totales | 180.000 millones (pesos logicos, segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 8-bit grupo 64, affine 8-bit grupo 128, BF16 e I64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base. En cuanto a la arquitectura, la tabla de desglose indica que el checkpoint se compone de cuatro bloques: el modelo de lenguaje (125,744B de pesos logicos, 68,227 GiB), la tabla de embeddings N-gram (51,200B, 95,368 GiB), el modulo de vision (0,449B, 0,836 GiB) y la cabeza MTP (2,607B, 1,409 GiB). La presencia de un modulo de vision y de una cabeza MTP sugiere un modelo multimodal con capacidad de prediccion multitoken, aunque no se detalla el mecanismo interno.

La cuantizacion oQ aplica precision mixta por capas: el 68,507% de los pesos logicos (123,313B) se almacena en affine 4-bit con grupo 64 (4,50 bits por peso efectivos), un 2,628% (4,731B) en affine 8-bit grupo 64 (8,50 bits), un 0,134% (0,241B) en affine 8-bit grupo 128 (8,25 bits) y un 28,731% (51,716B) permanece en BF16 (16,00 bits). La mayor parte del BF16 corresponde a la tabla N-gram, que no se cuantiza. El resultado global es de 7,914 bits por peso sobre los 165,841 GiB de almacenamiento de tensores.

## Capacidades

- Generacion de texto y razonamiento: el modelo base pertenece a la familia Qwen3.8-Flash-Next, orientada a tareas de lenguaje general, aunque no se detallan capacidades concretas en la model card.
- Vision: el checkpoint incluye un modulo de vision de 0,449B de parametros, lo que indica soporte multimodal de imagen.
- Prediccion multitoken (MTP): la cabeza MTP de 2,607B puede usarse para decodificacion especulativa y acelerar la generacion.
- Aceleracion por N-gram: la tabla de embeddings N-gram de 51,200B sugiere soporte para tecnicas de lookup N-gram, habituales en decodificacion asistida.
- Tool calling y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y cuantizado a ~4,5 bits por peso en el transformer, lo que permite ejecutarlo en Macs con memoria unificada alta mediante el framework MLX.
- Decodificacion especulativa: la cabeza MTP incluida permite acelerar la generacion de tokens verificando predicciones multitoken, reduciendo la latencia en tareas de generacion larga.
- Generacion asistida por N-gram: la tabla N-gram de 51,200B puede emplearse para recuperar secuencias frecuentes y acelerar dominios con vocabulario repetitivo (codigo, plantillas, logs).
- Procesamiento multimodal de imagenes: el modulo de vision permite tareas de descripcion de imagenes o extraccion de informacion visual, aunque no se especifican los benchmarks.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia para comparar precision mixta oQ frente al modelo base en tareas de calidad y latencia.
- Prototipado de pipelines de razonamiento multitoken: la combinacion de MTP y N-gram es util para experimentar con estrategias de decodificacion especulativa en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 165,841 GiB de tensores (178,1 GB de repositorio), por lo que la inferencia requiere al menos ~170 GB de memoria disponible si se carga entero.
- El transformer de lenguaje por si solo ocupa 68,227 GiB en almacenamiento, lo que reduce el requisito si se omite la tabla N-gram.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (M-series con memoria unificada de 192 GB o superior para cargar el checkpoint completo).
- Compatibilidad con GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090 con 24 GB) por el tamano del checkpoint.
- Opciones de despliegue: MLX (libreria declarada), oMLX; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ4e-ngram-mtp | 180.000M (logicos) | no disponible | no disponible | MLX safetensors | Hugging Face (55 descargas) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoria mas alla del modelo base referenciado.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar el uso comercial; debe verificarse en el repositorio del modelo base Qwen/Qwen3.8-Flash-Next.
- El checkpoint es una cuantizacion de terceros (scottlowry) y no una publicacion oficial de Qwen; la calidad puede diferir del modelo base.
- La cuantizacion mixta a 4 bits en el 68,5% de los pesos puede introducir degradacion en tareas sensibles a precision, no medida en benchmarks publicados.
- El checkpoint completo ocupa 178,1 GB, lo que restringe su despliegue a equipos con memoria unificada muy alta; la tabla N-gram de 95,368 GiB es el principal consumidor.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar cobertura multilingue o ventanas largas.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Qwen3.8-Flash-Next-oQ4e-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
