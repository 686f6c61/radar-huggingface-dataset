# nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF

## Resumen

Qwen3.5-9B-Unloop-i1-MTP-GGUF es un conjunto de cuantizaciones GGUF del modelo occ-ai/Qwen3.5-9B-Unloop, publicadas por el usuario nerun. Se trata de pesos ya convertidos y cuantizados con llama.cpp (build b12977) empleando una matriz de importancia (imatrix) calculada sobre una copia BF16 del modelo, lo que permite obtener cuantizaciones de baja precision con una perdida de calidad menor que la cuantizacion estandar. El paquete incluye 25 variantes de cuantizacion desde IQ1_S (2,9 GiB) hasta BF16 (16,9 GiB), ademas de un proyector de vision (mmproj) y una cabeza MTP independiente.

El modelo base pertenece a la familia Qwen3.5, con 9.000 millones de parametros segun su denominacion, y esta orientado a generacion de texto, razonamiento, codigo, uso agentico y vision. La particularidad tecnica mas relevante es la incorporacion de MTP (multi-token prediction), un bloque que permite decodificacion especulativa y por tanto acelerar la inferencia en llama.cpp. Las cuantizaciones incluidas ya llevan el bloque MTP embebido, de modo que no es necesario cargarlo por separado.

El interes de esta publicacion es practico: ofrece un abanico muy amplio de cuantizaciones con imatrix para ejecutar un modelo de 9B en hardware de consumo, con soporte de vision mediante mmproj y con la plantilla de chat de Qwen corregida (froggeric/Qwen-Fixed-Chat-Templates v22.5) embebida en los metadatos del tokenizador. La licencia del modelo base no esta indicada en la informacion disponible, lo que constituye una limitacion importante antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con bloque MTP para decodificacion especulativa; incluye tensores de estado SSM (`blk.0.ssm_beta.weight`) segun el aviso de compatibilidad |
| Parametros totales | 9B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-MTP-IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, MTP-BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj Q8_0 y BF16, y cabeza MTP donante Q8_0 |
| Tamano de archivos | de 2,9 GiB (IQ1_S) a 16,9 GiB (BF16) |
| Herramienta de cuantizacion | llama.cpp b12977, `llama-quantize --imatrix` |
| Version minima de llama.cpp | b12343 o superior (llama v1.0.0 es b12359) |
| Plantilla de chat | froggeric/Qwen-Fixed-Chat-Templates v22.5, embebida en `tokenizer.chat_template` |
| Matriz de importancia | `Qwen3.5-9B-Unloop.imatrix.gguf` (8 MiB), calibrada con bartowski1182's calibration_datav3 |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base occ-ai/Qwen3.5-Unloop (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el pipeline de cuantizacion: conversion a BF16 con `convert_hf_to_gguf.py` (llama.cpp b12977), calculo de la matriz de importancia con `llama-imatrix` sobre una copia BF16 usando el dataset de calibracion calibration_datav3 de bartowski1182, y generacion de cada cuantizacion con `llama-quantize --imatrix`. Este flujo produce las variantes denominadas i1, que aplican la imatrix para ponderar la precision de cada tensor.

La arquitectura presenta rasgos propios de la familia Qwen3.5, con soporte de vision a traves de un proyector multimodal separado (mmproj) y un bloque MTP (multi-token prediction) que habilita decodificacion especulativa en llama.cpp. El aviso de compatibilidad menciona el tensor `blk.0.ssm_beta.weight`, lo que sugiere la presencia de componentes de estado (SSM) en la arquitectura hibrida. El bloque MTP ya viene embebido en cada cuantizacion de la tabla de archivos; adicionalmente se ofrece una cabeza MTP donante en Q8_0 (2,3 GiB) por si se necesita por separado. La plantilla de chat fue sustituida por la version corregida de froggeric sin modificar los tensores.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat de Qwen corregida embebida en los metadatos.
- Razonamiento (etiquetas think) segun los tags del modelo base.
- Generacion de codigo y tareas de programacion, segun los tags `code` y `agentic`.
- Capacidades agenticas y de razonamiento multi-paso, segun el tag `agentic`.
- Vision: soportada mediante el proyector mmproj (Q8_0 o BF16) cargado con `--mmproj`.
- Decodificacion especulativa mediante el bloque MTP embebido, que acelera la generacion en llama.cpp.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no confirmadas en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (5,5 GiB) o Q5_K_M (6,3 GiB) permiten ejecutar un modelo de 9B en GPUs con 8-12 GB de VRAM mediante llama.cpp, manteniendo calidad razonable gracias al uso de imatrix.
- Asistente de codigo en el editor: la variante Q5_K_M o Q6_K ofrece un equilibrio entre calidad y velocidad para autocompletado y explicacion de codigo en local, sin depender de APIs externas.
- Procesamiento de documentos con imagenes: cargando el mmproj Q8_0 junto con una cuantizacion Q4_K_M o superior, el modelo puede realizar tareas de descripcion de imagenes y extraccion de informacion de capturas o diagramas.
- Experimentacion con decodificacion especulativa: el bloque MTP embebido permite medir la ganancia de velocidad frente a la decodificacion autoregresiva estandar en llama.cpp, util para investigacion sobre tecnicas de aceleracion.
- Prototipado de agentes locales: la orientacion agentica del modelo base, combinada con la plantilla de chat corregida, facilita construir bucles de razonamiento y llamadas a herramientas en entornos aislados.
- Evaluacion de cuantizaciones de baja precision: la coleccion incluye desde IQ1_S hasta Q8_0, lo que permite comparar la degradacion de calidad de cada nivel sobre el mismo modelo base para elegir el punto optimo en funcion del hardware.
- Inferencia en CPU o sistemas con poca VRAM: las variantes IQ2/IQ3 (3-5 GiB) posibilitan ejecutar el modelo en equipos sin GPU dedicada, a costa de una perdida de calidad mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~3,1 GB; IQ2_M ~4,0 GB; IQ3_M ~4,7 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,6 GB; Q8_0 ~9,8 GB; BF16 ~18,2 GB. A estas cifras hay que sumar el mmproj (~624 MB en Q8_0 o ~922 MB en BF16) si se usa vision, y el espacio de contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 para cuantizaciones medias y altas; A100 o H100 para BF16 o Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, desde GTX 1660 6 GB o RTX 3050 8 GB con cuantizaciones IQ2/IQ3, y RTX 3060 12 GB o superiores con Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con build b12343 o superior; tambien deberia funcionar en frontends basados en llama.cpp como Ollama o LM Studio, siempre que acepten la version de llama.cpp requerida.
- Latencia y throughput: no disponibles. La presencia del bloque MTP sugiere una mejora de velocidad mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-9B-Unloop-i1-MTP-GGUF (este) | 9B | no disponible | si (mmproj) | no disponible | GGUF |
| occ-ai/Qwen3.5-9B-Unloop (base) | 9B | no disponible | si (segun tags) | no disponible | safetensors (previsiblemente) |
| Otras cuantizaciones GGUF de Qwen3.5-9B | 9B | no disponible | segun mmproj | no disponible | GGUF |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La licencia del modelo base no esta indicada; antes de cualquier uso comercial es imprescindible verificar la licencia de occ-ai/Qwen3.5-9B-Unloop en su repositorio de Hugging Face.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad y la coherencia; no son recomendables para produccion.
- Requiere llama.cpp b12343 o superior; versiones anteriores pueden fallar al cargar los tensores (`blk.0.ssm_beta.weight`).
- El bloque MTP esta pensado para decodificacion especulativa en llama.cpp; su comportamiento en otros runtimes no esta documentado.
- El modelo puede alucinar, especialmente en tareas factuales y con cuantizaciones agresivas; no hay datos publicados sobre tasas de alucinacion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion previa a un despliegue en produccion.
- El uso de vision requiere cargar el mmproj correspondiente; sin el, las capacidades multimodales no estan disponibles.
- La model card no documenta el proceso de entrenamiento ni los datos del modelo base, lo que dificulta auditar su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF
- Modelo base: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop
- Plantilla de chat corregida: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Dataset de calibracion: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- Script de cuantizacion: https://github.com/nerun/imatrix-gguf-quantizer
