# Xylolabs/KORMo-Web-11B-MLX-8bit

## Resumen

KORMo-Web-11B-MLX-8bit es una cuantizacion en 8 bits del modelo KORMo-Web-11B (KORMo-VL/KORMo-Web-11B), un decoder de estilo Llama de 10,76 mil millones de parametros, convertida al formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. La publica Xylolabs, que no es el autor del modelo original sino el responsable de la conversion y cuantizacion: ha eliminado la torre de vision y el proyector de imagenes del modelo base y ha conservado unicamente los pesos del modelo de lenguaje.

El interes de esta ficha esta en que ofrece un modelo de 11B en precision de 8 bits con un tamano de 11,43 GB, lo que permite ejecutarlo en equipos Mac con memoria unificada de 36 GB o superior con ventanas de contexto de hasta 64K tokens (128K en configuraciones de 48 GB o mas). La cuantizacion esta validada contra BF16 con metricas de divergencia KL y acuerdo top-1, lo que permite evaluar la perdida de calidad de forma objetiva antes de desplegarlo.

El modelo esta orientado a generacion de texto y conversacion, con soporte declarado de coreano e ingles, y se distribuye bajo licencia Apache 2.0. Es relevante para desarrolladores que trabajan en el ecosistema Apple y necesitan un modelo de ~11B con contexto largo sin recurrir a GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama |
| Parametros totales | 10,76 mil millones (10.76B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K en 36 GB de memoria unificada; 128K en 48 GB o mas |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits del mismo autor |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer de estilo Llama con 10,76 mil millones de parametros. La version aqui descrita es una conversion a MLX del modelo de lenguaje, sin la torre de vision ni el proyector de imagenes que si forman parte del modelo original KORMo-Web-11B (de ahi la denominacion "VL" del repositorio base). Por tanto, esta variante es exclusivamente de texto.

La cuantizacion a 8 bits se ha realizado con el pipeline de Xylolabs (repositorio `tensix-bfp-gptq`) y se ha evaluado frente a los pesos BF16 originales mediante divergencia KL y acuerdo top-1 sobre tres conjuntos: WikiText-2, conversacion (Chat) y texto largo (Long-text). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; esos datos no estan incluidos en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento y respuesta a instrucciones en formato chat (soporte de `mlx_lm.chat`).
- Procesamiento de contexto largo: hasta 64K tokens en 36 GB y hasta 128K en 48 GB o mas de memoria unificada.
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- No incluye capacidades de vision: la torre de vision y el proyector han sido eliminados en esta conversion.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: con `mlx_lm.chat` se puede desplegar un chatbot multi-turno en un Mac Studio con 36 GB de memoria unificada, aprovechando la ventana de 64K tokens para mantener historiales largos sin salir del equipo.
- Procesamiento de documentos extensos en coreano e ingles: la ventana de 128K tokens en configuraciones de 48 GB o mas permite resumir o extraer informacion de contratos, informes o articulos largos en una sola pasada.
- Generacion de texto asistida en flujos editoriales: redaccion y reescritura de contenido bilingue ko/en en estaciones de trabajo Apple, sin enviar datos a servicios en la nube.
- Prototipado e investigacion en el ecosistema MLX: sirve como banco de pruebas para comparar la calidad de la cuantizacion 8 bits frente a BF16 usando las metricas KL y top-1 publicadas.
- Traduccion y adaptacion de contenido entre coreano e ingles: el modelo declara soporte de ambos idiomas, adecuado para tareas de localizacion interna.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente y bajo Apache 2.0, permite integrar el modelo en productos comerciales sin depender de APIs externas, siempre que se valide la calidad en el dominio concreto.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16 publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Long-text KL | Long-text top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 11,43 GB | 0,000651 | 98,740% | 0,001227 | 98,804% | 0,000587 | 98,900% |
| MLX 4-bit | 6,56 GB | 0,048169 | 90,309% | 0,101587 | 90,059% | 0,037632 | 91,113% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria necesaria para los pesos en 8 bits: 11,43 GB.
- Mac con 36 GB de memoria unificada (por ejemplo, Mac Studio M5 Max con GPU de 32 nucleos): contexto de hasta 64K tokens.
- Mac con 48 GB o mas de memoria unificada (M5 Max de 40 nucleos, M5 Ultra): contexto de hasta 128K tokens.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX, especifico de Apple Silicon.
- Despliegue mediante `mlx-lm` version 0.32.2, con los comandos `mlx_lm.generate` y `mlx_lm.chat`.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| KORMo-Web-11B-MLX-8bit | 10,76B | 64K-128K segun memoria | MLX, Apple Silicon | Apache 2.0 |
| KORMo-Web-11B-MLX-4bit | 10,76B | No disponible | MLX, Apple Silicon | Apache 2.0 |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | No disponible | Pesos originales, incluye vision | Apache 2.0 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Esta version no procesa imagenes: la torre de vision y el proyector del modelo base han sido eliminados. Para tareas multimodales hay que usar el modelo original.
- Solo se declaran coreano e ingles; el rendimiento en castellano no esta verificado y probablemente sea limitado.
- La cuantizacion introduce una perdida de calidad medible: el acuerdo top-1 frente a BF16 es del 98,7-98,9%, con divergencia KL no nula. En tareas sensibles a la precision conviene validar contra el modelo en BF16.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversion.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo LICENSE y las condiciones del modelo base antes de un uso comercial en produccion.
- El recuento de parametros indicado por la plataforma no esta verificado; el dato de 10,76B procede de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 4 bits: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
