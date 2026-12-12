# Xylolabs/gemma-4-12B-GGUF

## Resumen

gemma-4-12B-GGUF es la distribucion cuantizada en formato GGUF del modelo google/gemma-4-12B, preparada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 11.907.350.576 parametros (aproximadamente 12B) desarrollado por Google, del que esta version elimina las proyecciones de entrada de vision y audio, conservando unicamente los pesos de texto. La relevancia de esta publicacion radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware de consumo mediante cuantizacion, con un rango de ficheros que va desde 12,670 GB (Q8_0) hasta 2,984 GB (IQ1_S).

El repositorio incluye un total de veinte variantes de cuantizacion, ademas de una matriz de importancia (imatrix) de 15 MB y dos ficheros de proyeccion multimodal (mmproj) en BF16 y Q8_0, lo que permite recuperar capacidades de vision si se usa con llama-mtmd-cli. La model card documenta la precision de cada cuantizacion frente a los pesos BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto de texto reservado.

El modelo esta publicado bajo licencia Apache 2.0, soporta los idiomas ingles y coreano segun los metadatos del repositorio, y ha acumulado 19.941 descargas desde su creacion el 27 de noviembre de 2026. La model card no proporciona datos sobre arquitectura interna, longitud de contexto nativa ni composicion del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (contexto recomendado en la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original usa safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-12B: no se especifica si emplea atencion lineal, mezcla de expertos, estado espacio-temporal hibrido ni el numero de capas o cabezas de atencion. Lo que si se confirma es que se trata de un transformer de aproximadamente 12B parametros y que el modelo original incorpora proyecciones de entrada de vision y audio, que esta version GGUF omite deliberadamente para producir pesos exclusivamente de texto. Los ficheros mmproj permiten reincorporar la entrada multimodal si se usa la herramienta adecuada.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. La model card unicamente enlaza a la model card original de Google en un commit concreto (1a2c77293925) como referencia upstream, sin reproducir su contenido. La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion con imatrix propia: Xylolabs genera una matriz de importancia de 15 MB y publica mediciones de divergencia KL y acuerdo top-1 frente a los pesos BF16 para cada variante, lo que permite elegir el nivel de compresion con datos objetivos de degradacion.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, segun los idiomas declarados en el repositorio.
- Capacidades multimodales (vision y audio) recuperables mediante los ficheros mmproj BF16 o Q8_0 y la herramienta llama-mtmd-cli, aunque no forman parte de los pesos GGUF principales.
- Ejecucion local con llama.cpp a partir de la version b8730, con soporte de cuantizacion en GPU mediante -ngl.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con servidores de inferencia compatibles con la API de llama.cpp.
- Generacion determinista configurable (la model card muestra un ejemplo con --temp 0).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking ni matematicas avanzadas.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: con el fichero Q4_K_M (7,381 GB) el modelo cabe en GPUs de 8-12 GB de VRAM y permite desplegar un asistente de texto sin conexion a servicios externos.
- Despliegue en equipos Apple Silicon: la tabla de hardware de la model card recomienda Q8_0 (12,7 GB) para Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 GB o superior, con contexto de 32K.
- Procesamiento de documentos en coreano e ingles: al declarar ambos idiomas, el modelo puede emplearse en tareas de resumen, traduccion y extraccion de informacion sobre corpus bilingues, siempre que se valide la calidad real en coreano.
- Servidores de inferencia autoalojados con llama.cpp: el tag endpoints_compatible y el ejemplo de llama-completion permiten montar un endpoint HTTP local para prototipos de chatbot o generacion por lotes.
- Analisis de imagenes con el mmproj: cargando mmproj-gemma-4-12B-BF16.gguf junto al fichero de texto en llama-mtmd-cli se recupera la entrada visual del modelo original para tareas de descripcion de imagenes o extraccion de texto de capturas.
- Entornos con memoria muy limitada: las variantes IQ2 e IQ1 (desde 2,984 GB) permiten ejecutar el modelo en GPUs de 4 GB o en CPU, aceptando la perdida de calidad documentada (el Q2_K baja al 73,250% de acuerdo top-1 medio).
- Evaluacion y comparacion de cuantizaciones: los datos de divergencia KL y top-1 publicados permiten a un equipo elegir el fichero optimo para su presupuesto de memoria sin tener que medir por su cuenta.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es una tabla de fidelidad de cuantizacion frente a los pesos BF16, medida como divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto de texto reservado:

| Cuantizacion | Tamano | KL WikiText-2 | top-1 WikiText-2 | KL reservado | top-1 reservado | KL media | top-1 medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 12,670 GB | 0,002641 | 98,196% | 0,004226 | 98,078% | 0,0034335 | 98,137% | 5/7 |
| Q6_K | 9,786 GB | 0,006105 | 97,069% | 0,008533 | 96,569% | 0,007319 | 96,819% | 4/7 |
| Q5_K_M | 8,547 GB | 0,012492 | 95,824% | 0,017216 | 95,412% | 0,014854 | 95,618% | 5/7 |
| Q4_K_M | 7,381 GB | 0,036705 | 93,363% | 0,048709 | 92,451% | 0,042707 | 92,907% | 5/7 |
| Q4_K_S | 7,024 GB | 0,042997 | 92,794% | 0,057802 | 91,490% | 0,0503995 | 92,142% | 5/7 |
| IQ4_XS | 6,635 GB | 0,051350 | 92,078% | 0,069030 | 89,000% | 0,060190 | 90,539% | 4/7 |
| Q3_K_M | 6,087 GB | 0,127171 | 86,873% | 0,174189 | 83,843% | 0,150680 | 85,358% | 5/7 |
| Q2_K | 4,830 GB | 0,436462 | 76,696% | 0,607151 | 69,804% | 0,5218065 | 73,250% | 6/7 |

Las variantes IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S aparecen marcadas como "pending" en la model card, sin mediciones publicadas. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,984 GB (IQ1_S) y 12,670 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto KV, que la model card no cuantifica.
- GPU recomendadas segun la tabla del autor: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada o dos GPUs de 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, desde el Q4_K_M (7,381 GB) en GPUs de 8 GB, y las variantes IQ2/IQ1 (desde 2,984 GB) en GPUs de 4 GB o en CPU.
- Memoria unificada: la model card valida Mac Studio M5 Max y M5 Ultra (128 GB o mas) y DGX Spark (128 GB unificados) con Q8_0.
- Opciones de despliegue: llama.cpp version b8730 o superior (llama-completion, llama-mtmd-cli para multimodal); el tag endpoints_compatible sugiere servidores compatibles con la API de llama.cpp. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye datos de otros modelos comparables (parametros, contexto, rendimiento o licencia) mas alla de las referencias internas a las cuantizaciones rivales en BENCHMARKS.md, cuyo contenido no se ha proporcionado. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-12B-GGUF (Xylolabs) | 11,9B | 32K | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni evaluaciones de seguridad; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni de tareas abiertas en la informacion disponible.
- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta validado y podria degradarse notablemente.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_M, IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) se marcan como "for memory-limited use" y no tienen mediciones de fidelidad publicadas.
- La degradacion medida es severa en Q2_K (73,250% de acuerdo top-1 medio) y presumiblemente mayor en las variantes IQ1/IQ2 sin datos.
- Esta version omite las proyecciones de vision y audio de los pesos principales; para multimodal hay que cargar explicitamente los ficheros mmproj, y solo funciona con llama-mtmd-cli.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar los ficheros correctamente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio y la licencia del modelo base google/gemma-4-12B antes de desplegar en produccion.
- El repositorio ocupa 108,5 GB, por lo que la descarga completa de todas las variantes requiere un plan de almacenamiento previo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Model card upstream (commit 1a2c77293925): https://huggingface.co/google/gemma-4-12B/blob/1a2c7729392586f5ecddae8807ee2ef741eabb9a/README.md
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (assets y herramienta tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en los tags (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
