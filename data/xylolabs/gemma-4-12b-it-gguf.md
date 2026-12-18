# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

`Xylolabs/gemma-4-12B-it-GGUF` es una coleccion de cuantizaciones GGUF del modelo instructivo `google/gemma-4-12B-it`, publicada por Xylolabs para su ejecucion en llama.cpp sobre CUDA, Metal o CPU. El modelo base, desarrollado por Google DeepMind, pertenece a la familia Gemma 4 y esta disenado para generacion de texto, razonamiento, codigo y comprension multimodal (texto, imagen, audio y video), con una ventana de contexto de hasta 256K tokens y soporte declarado de mas de 140 idiomas.

El modelo base es un modelo unificado multimodal de 11.907.350.576 parametros (aproximadamente 12B) con licencia Apache 2.0, lo que elimina las restricciones de uso comercial tipicas de las licencias Gemma anteriores. Esta variante GGUF incluye el codificador de vision como ficheros `mmproj` separados, permitiendo entrada de imagen en llama.cpp mediante `--mmproj`, y ofrece 18 niveles de cuantizacion desde Q8_0 (12.655 GB) hasta IQ1_S (2.984 GB), con metricas de divergencia KL medidas frente a BF16 sobre NVIDIA H200.

Su relevancia practica reside en que permite desplegar localmente un modelo multimodal de 12B en hardware de consumo, con cuantizaciones Q4_K_M (7.119 GB) y Q5_K_M (8.414 GB) que caben en GPUs de 8-12 GB de VRAM manteniendo una divergencia KL moderada (0.3547 y 0.2784 en chat, respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (encoder-free), familia Gemma 4; variante densa de 12B |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (modelo base); ejemplo de ejecucion con `-c 16384` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M-imat, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; BF16/Q8_0 para `mmproj` |
| Idiomas soportados | Modelo base: mas de 140 idiomas; metadatos de la ficha: en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros `mmproj` separados para vision |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B es un transformer multimodal unificado de arquitectura densa, sin encoder separado para vision o audio: las entradas multimodales (texto, imagen, audio y video) se procesan de forma nativa dentro del propio modelo. La familia Gemma 4 incluye tanto arquitecturas densas como Mixture-of-Experts (variantes 26B A4B y 31B), pero la variante de 12B es densa. El modelo se publica en variantes pre-entrenada e instruction-tuned, y la version `-it` emplea ajuste instructivo con soporte de modo de razonamiento (etiquetas think).

No se han proporcionado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La model card del autor de la cuantizacion indica que las mediciones de precision se realizaron con llama.cpp `e4b620af` sobre NVIDIA H200 con `-ngl 99`, comparando cada cuantizacion frente a BF16 en chat con plantilla Gemma, WikiText-2 y texto coreano y codigo reservados. Las cuantizaciones por debajo de 4.5 bpw estan marcadas como destinadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) verificado en las pruebas del autor (7 preguntas de thinking).
- Comprension multimodal: entrada de imagen, audio y video en el modelo base; en esta variante GGUF la vision se habilita con ficheros `mmproj` separados.
- Generacion de codigo y matematicas, evaluada en el conjunto de codigo reservado del autor.
- Soporte multilingue declarado de mas de 140 idiomas en el modelo base; los metadatos de esta ficha listan ingles y coreano, y las pruebas de precision incluyen texto coreano reservado.
- Conversacion multi-turno con plantilla de chat Gemma (`--jinja`).
- Capacidad de contexto largo de hasta 256K tokens en el modelo base.
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU, con soporte de `endpoints_compatible`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil o estacion de trabajo: con Q4_K_M (7.119 GB) el modelo cabe en GPUs de 8 GB de VRAM y permite conversacion multi-turno con plantilla Gemma mediante `llama-server`, sin depender de la nube.
- Analisis de imagenes en local: cargando `mmproj-gemma-4-12B-it-BF16.gguf` con `--mmproj` se habilita entrada de imagen (capturas, documentos escaneados, fotos) en el mismo proceso llama.cpp, adecuado para entornos con requisitos de privacidad.
- Generacion de codigo asistida: el modelo base esta orientado a tareas de codigo y razonamiento; con Q5_K_M (8.414 GB) se obtiene una divergencia KL de 0.4188 en WikiText-2, util para autocompletado y explicacion de codigo en IDE locales.
- Procesamiento de documentos largos: la ventana de hasta 256K tokens del modelo base permite resumir y consultar contratos, informes o transcripciones extensas, ajustando `-c` al presupuesto de memoria disponible.
- Atencion al cliente automatizada multilingue: el soporte de mas de 140 idiomas del modelo base y la capacidad conversacional permiten gestionar consultas en varios idiomas con un unico despliegue local.
- Clasificacion y extraccion de informacion en pipelines de datos: el modelo puede etiquetar texto y extraer campos estructurados en lotes mediante llama.cpp, con cuantizaciones Q6_K o Q8_0 para maximizar fidelidad (KL de chat 0.1582 y 0.1327).
- Despliegue en dispositivos con memoria muy limitada: las cuantizaciones IQ2_M (4.213 GB) e IQ3_M (5.734 GB) permiten ejecutar el modelo en equipos con 6-8 GB de RAM o VRAM, aceptando mayor divergencia KL (1.3922 y 0.8871 en chat).

## Benchmarks y rendimiento

El autor de la cuantizacion publica metricas de divergencia KL frente a BF16 medidas en NVIDIA H200 con llama.cpp `e4b620af` (`-ngl 99`), junto con el numero de respuestas correctas sobre 33 preguntas directas y 7 de razonamiento (BF16 obtiene 33/33 + 7/7).

| Cuantizacion | Tamano | KL chat | KL WikiText-2 | KL reservado | Respuestas |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 12.655 GB | 0.1327 | 0.2152 | 0.1904 | 33/33 + 7/7 |
| Q6_K | 9.786 GB | 0.1582 | 0.3155 | 0.2854 | 33/33 + 7/7 |
| Q5_K_M | 8.414 GB | 0.2784 | 0.4188 | 0.3702 | 33/33 + 7/7 |
| Q4_K_M | 7.119 GB | 0.3547 | 0.6139 | 0.5629 | 33/33 + 7/7 |
| Q4_K_S | 6.765 GB | 0.4968 | 0.8558 | 0.7699 | 33/33 + 7/7 |
| IQ4_NL | 6.716 GB | 0.5186 | 0.8657 | 0.7350 | 33/33 + 7/7 |
| IQ4_XS | 6.376 GB | 0.5461 | 0.8422 | 0.7762 | 33/33 + 7/7 |
| Q3_K_M-imat | 6.023 GB | 0.7043 | 1.2661 | 1.0716 | 33/33 + 7/7 |
| IQ3_M | 5.734 GB | 0.8871 | 1.5843 | 1.4648 | 33/33 + 7/7 |
| IQ3_S | 5.528 GB | 1.0483 | 1.9239 | 1.7912 | 33/33 + 7/7 |
| Q2_K | 4.643 GB | 1.2340 | 2.1606 | 1.8942 | 32/33 + 7/7 |
| IQ3_XXS | 4.640 GB | 1.1844 | 2.0811 | 1.7689 | 31/33 + 7/7 |
| IQ2_M | 4.213 GB | 1.3922 | 2.2765 | 2.2625 | 31/33 + 7/7 |
| IQ2_S | 4.080 GB | 1.8991 | 3.0332 | 2.9511 | 28/33 + 5/7 |
| IQ2_XS | 3.888 GB | 2.1708 | 3.5969 | 3.6953 | 13/33 + 6/7 |
| IQ2_XXS | 3.568 GB | 3.0074 | 4.8455 | 4.9994 | 7/33 + 4/7 |
| IQ1_M | 3.203 GB | 7.4768 | 8.1787 | 10.7785 | 0/33 + 0/7 |
| IQ1_S | 2.984 GB | 12.8560 | 11.8401 | 14.7852 | 0/33 + 0/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (IQ1_S, 2.984 GB de pesos) y 13 GB (Q8_0, 12.655 GB), mas el margen para la cache KV segun la longitud de contexto configurada con `-c`.
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia del autor; cualquier GPU NVIDIA con CUDA para llama.cpp (`-ngl 99`), Apple Silicon via Metal y CPU como alternativa.
- Cabe en GPU de consumo: Q4_K_M (7.119 GB) y Q4_K_S (6.765 GB) en GPUs de 8 GB; Q5_K_M (8.414 GB) y Q6_K (9.786 GB) en GPUs de 10-12 GB; Q8_0 (12.655 GB) en GPUs de 16 GB o superiores.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y cualquier runtime compatible con GGUF; los endpoints son compatibles con la API de llama-server.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Para entrada de imagen se requiere ademas el fichero `mmproj-gemma-4-12B-it-BF16.gguf` o `mmproj-gemma-4-12B-it-Q8_0.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it-GGUF | 11.907.350.576 | Hasta 256K (modelo base) | GGUF + mmproj | Apache 2.0 | Hugging Face, 34.190 descargas |
| google/gemma-4-12B-it (BF16) | 11.907.350.576 | Hasta 256K | Pesos originales (no GGUF) | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B | No disponible | Hasta 256K | Pesos originales | Apache 2.0 | Hugging Face |
| Gemma 4 31B | No disponible | Hasta 256K | Pesos originales | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos densos de 12B en GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4.5 bpw (IQ4_XS, Q3_K_M-imat, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) degradan notablemente la calidad: IQ2_XS acierta 13/33 preguntas directas e IQ1_M e IQ1_S obtienen 0/33, por lo que no son aptas para produccion.
- El propio autor advierte que, como modelo instructivo, Gemma 4 lee texto plano de forma muy distinta a BF16 incluso en Q8_0; la columna de chat es la referencia valida para evaluar la cuantizacion.
- La ficha lista solo ingles y coreano como idiomas verificados en las pruebas, aunque el modelo base declara mas de 140 idiomas; el rendimiento en otros idiomas no esta medido en esta informacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un caveat general de los modelos de lenguaje y se agrava en cuantizaciones bajas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- El repositorio ocupa 111.4 GB en total por incluir las 18 cuantizaciones; en produccion conviene descargar solo el fichero necesario.
- La entrada de vision requiere descargar y cargar el fichero `mmproj` correspondiente; sin el, el modelo solo procesa texto.
- El contexto maximo de 256K tokens del modelo base no es practico en GPUs de consumo por el coste de la cache KV; el ejemplo del autor usa `-c 16384`.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
