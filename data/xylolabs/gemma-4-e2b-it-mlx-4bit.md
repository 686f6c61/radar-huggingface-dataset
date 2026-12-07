# Xylolabs/gemma-4-E2B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E2B-it-MLX-4bit` es una cuantizacion a 4 bits del modelo multimodal `google/gemma-4-E2B-it`, empaquetada en formato MLX para su ejecucion sobre Apple Silicon. El modelo base es un modelo de Google de la familia Gemma 4, con 4.628.569.379 parametros totales y una pipeline declarada de `image-text-to-text`, lo que indica capacidad de entrada de imagen y texto. La cuantizacion la publica Xylolabs, un tercero no afiliado a Google, y se distribuye bajo licencia Apache 2.0.

El interes de esta publicacion es practico: reduce el peso del checkpoint a 3.2 GB (3.16 GB de pesos) frente a los 4.918 GB de la variante de 8 bits del mismo autor, lo que permite ejecutar el modelo en equipos Apple Silicon con memoria unificada modesta. La model card documenta explicitamente la perdida de calidad frente a una referencia BF16 mediante divergencia KL y acuerdo top-1 sobre tres conjuntos de evaluacion (WikiText-2, Chat y Held-out), lo que permite cuantificar el coste de la compresion.

No obstante, la informacion publicada es limitada en varios frentes: no se detalla la composicion del dataset de entrenamiento original, no se declaran los idiomas soportados y no se aportan resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). La ficha refleja esa situacion y marca como "no disponible" todo aquello que la model card no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de capas y atencion no disponibles |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (este repo); existe variante de 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | safetensors en formato MLX (`mlx`, `safetensors`) |
| Tamano del repo | 3.2 GB (pesos de 3.16 GB) |
| Modelo base | google/gemma-4-E2B-it |
| Libreria de inferencia | mlx-lm |
| Fecha de publicacion | 2026-12-01 (actualizado 2026-12-06) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: no se especifica el numero de capas, la dimension oculta, el tipo de atencion ni el mecanismo de fusion de modalidades imagen-texto. Lo unico confirmado es que se trata de un transformer multimodal con pipeline `image-text-to-text`, con 4.628.569.379 parametros totales y una ventana de contexto de 32K tokens.

Respecto al entrenamiento, no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Esta publicacion concreta es una cuantizacion post-entrenamiento: el autor aplica un esquema de cuantizacion a 4 bits sobre los pesos de `google/gemma-4-E2B-it` y empaqueta el resultado para MLX. La model card indica que el 2026-12-01 se reemplazaron los pesos de 4 bits, mejorando la divergencia KL en WikiText-2 de 0.661602 a 0.064472, en Chat de 0.427339 a 0.049181 y en Held-out de 0.605774 a 0.061667, lo que sugiere una revision del esquema de cuantizacion tras la primera publicacion. No se detalla el algoritmo exacto empleado (el autor mantiene un repositorio `tensix-bfp-gptq`, pero la model card no confirma que este checkpoint use ese metodo).

## Capacidades

- Generacion de texto conversacional en modo chat, con instrucciones (sufijo `-it` del modelo base).
- Entrada multimodal imagen-texto: la pipeline declarada es `image-text-to-text`, por lo que acepta imagenes junto con texto.
- Conversacion multi-turno con ventana de contexto de 32K tokens.
- Razonamiento y respuesta a instrucciones heredados del modelo base (sin datos especificos de rendimiento publicados).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: con 3.2 GB de pesos y 32K de contexto, el modelo cabe en equipos Apple Silicon con memoria unificada y permite desplegar un chat privado sin conexion usando `mlx_lm.chat`.
- Prototipado rapido de aplicaciones multimodales: la pipeline `image-text-to-text` permite construir demos de descripcion de imagenes o preguntas sobre capturas en un portatil Apple, sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 32K tokens admite resumir o extraer informacion de contratos, articulos o transcripciones de varias decenas de paginas en una sola pasada.
- Evaluacion comparativa de cuantizaciones: la model card publica divergencia KL y acuerdo top-1 frente a BF16, lo que facilita medir el impacto de 4 bits frente a 8 bits antes de adoptar una variante en produccion.
- Educacion e investigacion: servir como modelo de referencia pequeno (4.6B parametros) para experimentos de alineacion, prompting o evaluacion multimodal en hardware de consumo.
- Herramienta de escritorio integrada: al ejecutarse con `mlx-lm` sobre Metal, puede embeberse en aplicaciones macOS nativas que requieran inferencia local con baja latencia y sin enviar datos a la nube.
- Generacion de codigo asistida: el modelo base es de proposito general con instrucciones, por lo que puede usarse para autocompletado y explicacion de fragmentos, aunque no hay benchmarks que confirmen su calidad en este dominio.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a una referencia BF16, no benchmarks de tareas estandar.

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 3.16 GB | 4.918 GB |
| WikiText-2 KL | 0.064472 | 0.007957 |
| WikiText-2 top-1 | 90.20% | 96.74% |
| Chat KL | 0.049181 | 0.006385 |
| Chat top-1 | 94.24% | 98.22% |
| Held-out KL | 0.061667 | 0.006573 |
| Held-out top-1 | 91.91% | 97.10% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3.2 GB solo para pesos; hay que sumar la cache KV para 32K de contexto, que no se cuantifica en la model card.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card lista configuraciones de 128 GB, 256 GB y 512 GB, todas apuntando al mismo fichero de 4 bits con contexto de 32K.
- GPU consumer: al ser formato MLX, esta pensado para chips Apple (M-series); no se indica soporte para CUDA ni para GPU NVIDIA.
- Despliegue: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`) sobre el framework MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-4bit | 4.63B | 32K | 4 bits MLX | Apache 2.0 | Este checkpoint; KL 0.064 en WikiText-2 |
| Xylolabs/gemma-4-E2B-it-MLX-8bit | 4.63B | 32K | 8 bits MLX | Apache 2.0 | Mismo autor; KL 0.008, 4.918 GB |
| google/gemma-4-E2B-it | 4.63B | 32K | BF16 (referencia) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks de tareas que permitan comparar con otras familias de modelos del mismo tamano; la comparacion se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Perdida de calidad medible: el acuerdo top-1 cae al 90.20% en WikiText-2 y al 91.91% en Held-out frente a BF16, con divergencia KL de 0.064 y 0.062 respectivamente. Para tareas sensibles a la precision, la variante de 8 bits es mas fiable.
- Sesgos conocidos: no documentados en la model card; al heredar el modelo base de Google, arrastra los sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones de veracidad publicadas.
- Idiomas: no se declara la cobertura linguistica, por lo que no se puede garantizar un rendimiento aceptable fuera del ingles sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo base y a un fichero `NOTICE` con los cambios; conviene revisar ambos antes de desplegar.
- Dependencia de plataforma: el formato MLX limita la ejecucion a Apple Silicon; no es portable a CUDA sin conversion.
- Contexto: los 32K tokens figuran en la tabla de hardware, pero no se detalla como se gestiona la cache KV a esa longitud ni el consumo de memoria asociado.
- Madurez: el repositorio tiene 87 descargas y 0 likes, y los pesos se reemplazaron a los pocos dias de la publicacion; conviene fijar una revision concreta en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante de 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit/blob/main/BENCHMARKS.md
