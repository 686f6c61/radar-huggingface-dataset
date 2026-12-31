# Xylolabs/gemma-4-E2B-GGUF

## Resumen

Gemma 4 E2B es un modelo multimodal de Google DeepMind, publicado en pesos abiertos bajo licencia Apache 2.0, que forma parte de la familia Gemma 4 (junto a E4B, 12B, 26B A4B y 31B). La variante E2B está disenada para ejecucion en dispositivo (laptops, moviles y GPUs de gama media) y procesa texto, imagen, video y audio como entrada, generando texto como salida. Esta ficha cubre la version cuantizada en GGUF publicada por Xylolabs para su uso con llama.cpp.

La relevancia de esta publicacion radica en que ofrece 18 variantes de cuantizacion (desde Q8_0 hasta IQ1_S) con matrices de importancia (imatrix) propias y proyectores multimodales cuantizados en Q8_0 y BF16, lo que permite desplegar el modelo en GPUs de 8 GB con contexto de 32K. El modelo original declara una ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas.

El repositorio acumula 67.648 descargas y un tamano total de 57,4 GB repartido entre todos los archivos de cuantizacion. Los metadatos del Hub indican 4.647.450.147 parametros de pesos completos para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, video y audio en entrada); variante densa y MoE en la familia, la topologia concreta de E2B no disponible |
| Parametros totales | 4.647.450.147 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (familia Gemma 4); el archivo Q8_0 cabe en 8 GB de VRAM con 32K de contexto |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko en los metadatos de este repo a partir de la model card; la familia Gemma 4 declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), proyectores multimodales Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-E2B, es un modelo multimodal de Google DeepMind que procesa texto, imagen (con soporte de relacion de aspecto y resolucion variables), video y audio, y genera texto. La familia Gemma 4 incluye arquitecturas tanto densas como de mezcla de expertos, con modos de razonamiento configurables (etiquetas think), y variantes preentrenadas e instruidas. La topologia exacta de E2B, el numero de capas, las dimensiones ocultas y el reparto de atencion no aparecen en la informacion disponible.

Sobre el proceso de entrenamiento no hay datos en la informacion proporcionada: no se indican el numero de tokens de preentrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La publicacion de Xylolabs es una cuantizacion derivada: aplica un proceso de cuantizacion GGUF con matriz de importancia (archivo gemma-4-E2B.imatrix) y publica mediciones de divergencia KL frente a BF16 en WikiText-2 (0,0017 para Q8_0; 0,0036 para Q4_K_M; 0,0406 para IQ1_S), en texto coreano y de codigo reservado para evaluacion y en continuaciones generadas por el propio BF16.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal: imagen con soporte de relacion de aspecto y resolucion variables, video y audio (audio nativo en E2B, E4B y 12B).
- Generacion de codigo: el repo incluye evaluacion de divergencia KL sobre texto de codigo reservado, lo que indica uso previsto en tareas de programacion.
- Capacidades multilingues: la familia declara mas de 140 idiomas; este repo declara en y ko y evalua explicitamente texto en coreano.
- Uso como modelo base preentrenado (tag pretrained), apto para ajuste posterior.
- Compatible con endpoints de inferencia del Hub (tag endpoints_compatible) y con llama.cpp mediante llama-completion y llama-mtmd-cli.
- Soporte de plantillas de chat mediante la flag --jinja de llama.cpp; el modelo base no incluye plantilla propia.

## Casos de uso

- Inferencia local en portatil con GPU de 8 GB: el archivo Q8_0 ocupa 2,447 GB en tarjeta y permite contexto de 32K, por lo que se puede ejecutar llama-completion con -ngl 99 en equipos de gama media sin servidor.
- Asistentes de razonamiento en dispositivo: los modos de pensamiento configurables y una ventana declarada de hasta 256K tokens permiten mantener cadenas de razonamiento largas en tareas de analisis de documentos.
- Procesamiento de imagenes y video con llama-mtmd-cli: la entrada multimodal con resolucion variable admite clasificacion, descripcion y extraccion de informacion de fotogramas o imagenes en flujos locales.
- Transcripcion y analisis de audio en dispositivo: el soporte nativo de audio en la variante E2B permite alimentar el modelo con audio sin depender de APIs externas.
- Cuantizacion para despliegue en CPU y entornos restringidos: las variantes IQ2 e IQ1 (2,348 GB a 2,583 GB) permiten ejecutar el modelo en maquinas sin GPU, con divergencia KL de 0,0184 a 0,0406 frente a BF16.
- Evaluacion de calidad de cuantizacion en pipelines internos: la tabla de divergencia KL por cuantizacion y los benchmarks en BENCHMARKS.md sirven como criterio objetivo para elegir el equilibrio tamano/calidad antes de desplegar.
- Generacion asistida de codigo en local: el modelo declara soporte de codigo y el repo incluye evaluacion sobre texto de codigo, lo que permite integrarlo en flujos de autocompletado o revision sin enviar codigo a servicios externos.
- Base para ajuste fino: al publicarse como modelo preentrenado con licencia Apache 2.0, puede servir de punto de partida para adaptaciones en dominios concretos en ingles o coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (como MMLU, HumanEval o GSM8K) en la informacion disponible. La unica metrica objetiva publicada es la divergencia KL frente a BF16 y el acuerdo Top-1 con BF16, medida por Xylolabs sobre WikiText-2, texto coreano y de codigo reservado, y continuaciones del propio BF16:

| Cuantizacion | Tamano | En tarjeta | WikiText-2 KL | KL reservado | KL continuacion |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 2,447 GB | 0,0017 | 0,0020 | 0,0012 |
| Q6_K | 3,840 GB | 2,209 GB | 0,0032 | 0,0035 | 0,0025 |
| Q5_K_M | 3,627 GB | 2,363 GB | 0,0033 | 0,0042 | 0,0027 |
| Q4_K_M | 3,426 GB | 2,162 GB | 0,0036 | 0,0046 | 0,0029 |
| IQ4_NL | 3,369 GB | 2,105 GB | 0,0039 | 0,0047 | 0,0031 |
| Q4_K_S | 3,365 GB | 2,101 GB | 0,0040 | 0,0047 | 0,0031 |
| IQ4_XS | 3,303 GB | 2,039 GB | 0,0043 | 0,0051 | 0,0033 |
| Q3_K_M | 3,200 GB | 1,936 GB | 0,0054 | 0,0058 | 0,0041 |
| IQ3_M | 3,143 GB | 1,880 GB | 0,0059 | 0,0063 | 0,0045 |
| IQ3_S | 3,121 GB | 1,857 GB | 0,0061 | 0,0065 | 0,0046 |
| Q2_K | 2,987 GB | 1,962 GB | 0,0078 | 0,0100 | 0,0073 |
| IQ3_XXS | 2,677 GB | 1,652 GB | 0,0150 | 0,0169 | 0,0130 |
| IQ2_M | 2,583 GB | 1,558 GB | 0,0184 | 0,0204 | 0,0158 |
| IQ2_S | 2,531 GB | 1,506 GB | 0,0215 | 0,0232 | 0,0186 |
| IQ2_XS | 2,509 GB | 1,483 GB | 0,0232 | 0,0244 | 0,0201 |
| IQ2_XXS | 2,452 GB | 1,427 GB | 0,0278 | 0,0281 | 0,0233 |
| IQ1_M | 2,387 GB | 1,362 GB | 0,0357 | 0,0363 | 0,0293 |
| IQ1_S | 2,348 GB | 1,323 GB | 0,0406 | 0,0411 | 0,0346 |

La medicion corresponde a los pesos que -ngl 99 coloca en VRAM, sin contar el contexto.

## Requisitos de hardware

- VRAM para inferencia: con Q8_0, 2,447 GB en tarjeta y ajuste completo en GPU de 8 GB con contexto de 32K segun la model card. En Q4_K_M, 2,162 GB en tarjeta; en IQ1_S, 1,323 GB en tarjeta.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas para Q8_0 y cuantizaciones Q; GPUs de 4-6 GB para IQ3 e IQ2; variantes IQ1 aptas para entornos con menos de 4 GB o inferencia en CPU.
- Cabe en GPU consumer: si, el autor indica explicitamente que Q8_0 cabe en 8 GB con contexto de 32K.
- Opciones de despliegue: llama.cpp (version b8730 o superior), llama-completion para texto y llama-mtmd-cli para imagen, ambos con selector -hf; el repo es compatible con endpoints del Hub (endpoints_compatible). No se indica soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se documenta que se usan proyectores multimodales en Q8_0 y BF16 y una matriz de importancia (gemma-4-E2B.imatrix) para las cuantizaciones IQ.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E2B (GGUF, Xylolabs) | 4.647.450.147 pesos totales | hasta 256K (familia); 32K en Q8_0 sobre 8 GB | texto, imagen, video y audio | Apache 2.0 | GGUF en Hugging Face |
| gemma-4-E4B | no disponible | hasta 256K (familia) | texto, imagen, video y audio | Apache 2.0 | Google DeepMind |
| gemma-4-12B | no disponible | hasta 256K (familia) | texto, imagen, video y audio | Apache 2.0 | Google DeepMind |
| gemma-4-26B A4B | no disponible | hasta 256K (familia) | texto, imagen y video | Apache 2.0 | Google DeepMind |
| gemma-4-31B | no disponible | hasta 256K (familia) | texto, imagen y video | Apache 2.0 | Google DeepMind |

Las cifras de parametros de las demas variantes no aparecen en la informacion proporcionada. No se dispone de datos de benchmarks comparativos frente a modelos de terceros.

## Limitaciones y advertencias

- La model card advierte de que el modelo base no incluye plantilla de chat; para uso conversacional hay que aportar una plantilla propia (en el ejemplo se usa una que solo repite el prompt con --jinja).
- Los archivos IQ4_NL y todas las cuantizaciones IQ3, IQ2 e IQ1 contenian por error los pesos de gemma-4-E2B-it antes del 25 de diciembre de 2026; es necesario volver a descargarlos. El resto de cuantizaciones, salvo Q8_0, fueron reemplazadas en esa misma fecha por versiones mas cercanas a BF16.
- La divergencia KL crece de forma marcada por debajo de Q3: IQ3_XXS llega a 0,0150 e IQ1_S a 0,0406 en WikiText-2, con riesgo de degradacion apreciable de calidad.
- La cuantizacion esta orientada a llama.cpp; la ejecucion en otros motores no esta documentada en el repo.
- Riesgo de alucinacion: no se aportan datos especificos sobre tasas de alucinacion del modelo ni de las variantes cuantizadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura de idiomas: el repo declara en y ko y evalua texto en coreano; el soporte de mas de 140 idiomas corresponde a la declaracion de la familia y no esta verificado a nivel de archivo concreto.
- Restricciones de licencia: Apache 2.0, con archivos LICENSE y NOTICE incluidos; no se detallan restricciones adicionales.
- La parametrizacion de entorno de ejecucion minima (llama.cpp b8730 o superior) debe respetarse para evitar incompatibilidades con los proyectores multimodales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Revision del modelo base citada: https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: BENCHMARKS.md dentro del repositorio de Hugging Face
