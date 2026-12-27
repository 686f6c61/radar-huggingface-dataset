# Xylolabs/multilingual-e5-large-CoreML

## Resumen

`Xylolabs/multilingual-e5-large-CoreML` es un paquete Core ML en cuantizacion int8 del modelo de embeddings de frases `intfloat/multilingual-e5-large`, publicado por Xylolabs. No es un modelo generativo: su tarea es `feature-extraction` y devuelve vectores densos de 1024 dimensiones a partir de textos de hasta 512 tokens, pensados para busqueda multilingue y similitud semantica.

La particularidad del paquete es el objetivo de ejecucion: compilado para Apple Neural Engine en macOS 15 o posterior sobre Apple silicon. El repositorio ocupa 0,6 GB y el autor indica que el modelo necesita prefijos obligatorios (`query: ` para consultas y `passage: ` para pasajes), heredados del modelo original.

Su relevancia practica es acotada pero clara: permite recuperacion semantica multilingue local en hardware Apple sin GPU dedicada, con latencias de milisegundos por texto. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer bi-direccional, base del modelo original) |
| Parametros totales | no disponible (el paquete int8 ocupa 563 MB segun el autor; el modelo base es de clase large, ~560M segun su nomenclatura, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (paquete Core ML) |
| Idiomas soportados | no disponible en el repo; el modelo base `multilingual-e5-large` es multilingue |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage / compilado), repositorio de 0,6 GB, libreria `coreml` |
| Dimensionalidad del embedding | 1024 |
| Modelo base | intfloat/multilingual-e5-large (revision `3d7cfbdacd47`) |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento: es una conversion a Core ML con cuantizacion int8 del checkpoint `intfloat/multilingual-e5-large`, no un modelo entrenado desde cero. El autor no detalla los datos de entrenamiento, el numero de tokens ni si el modelo base uso RLHF o DPO, ni si la cuantizacion se aplico por calibracion post-entrenamiento o por otro metodo.

La arquitectura subyacente es de tipo encoder XLM-RoBERTa, que produce encodings contextuales por token; el pooling o la normalizacion concretos aplicados para obtener el vector de 1024 dimensiones no estan descritos en la model card, aunque en la familia E5 corresponden al token `[CLS]` con normalizacion L2. El paquete expone un flujo de inferencia fijo (`query: ` / `passage: `) que reproduce el uso previsto del modelo original.

## Capacidades

- Generacion de embeddings de frases de 1024 dimensiones para busqueda densa y similitud semantica.
- Procesamiento de textos de hasta 512 tokens por entrada.
- Recuperacion multilingue: el autor reporta evaluacion en coreano, ingles, japones y chino sobre MIRACL, ademas de Ko-StrategyQA y SciFact.
- Clasificacion y ranking por similitud coseno (el orden de las puntuaciones es lo que importa, segun el autor).
- Ejecucion en Neural Engine, CPU y GPU de Apple silicon, con la Neural Engine como ruta recomendada.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni vision: el pipeline es exclusivamente `feature-extraction`.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Busqueda semantica local en aplicaciones macOS e iOS: indexar documentos del usuario y recuperar pasajes por consulta, ejecutando el encoder en Neural Engine sin salir del dispositivo.
- RAG completamente en local sobre Apple silicon: generar embeddings de chunks de documentacion y consultar con la misma ventana de 512 tokens, sin enviar datos a servicios externos.
- Busqueda empresarial multilingue para corpora en varios idiomas: el modelo llama a un unico encoder para consultas y pasajes, lo que simplifica despliegues con repositorios en chino, japones, coreano o ingles.
- Deduplicacion y clustering de contenido en el cliente: calcular similitud entre textos largos divididos en chunks de 512 tokens y agrupar por distancia coseno.
- Sistemas de recomendacion basados en texto en aplicaciones nativas: generar embeddings de titulos, descripciones y consultas de usuario y ordenar candidatos por similitud.
- Filtrado de contenido y moderacion asistida: comparar textos contra un conjunto de referencia de casos etiquetados, usando la precision nDCG@10 medida por el autor como indicador de calidad de ranking.
- Prototipado rapido en un portatil Apple: 4,8 ms por texto de hasta 64 tokens en Neural Engine permite iterar sobre recoleccion de datos y pruebas de recuperacion sin infraestructura.

## Benchmarks y rendimiento

Metrica del autor: nDCG@10 x 100, con intervalos de confianza al 95 %, paquete int8 ejecutado en la Neural Engine de un Apple M4.

| Conjunto de prueba | Consultas / pasajes | Original FP32 | Paquete int8 | Diferencia |
|---|---:|---:|---:|---:|
| MIRACL Korean | 213 / 43.293 | 66,55 | 66,44 | -0,11 [-0,69; +0,44] |
| MIRACL English | 799 / 178.768 | 53,16 | 53,37 | +0,21 [-0,06; +0,49] |
| MIRACL Japanese | 860 / 185.319 | 70,69 | 70,70 | +0,00 [-0,22; +0,22] |
| MIRACL Chinese | 393 / 81.309 | 56,52 | 56,54 | +0,02 [-0,36; +0,42] |
| Ko-StrategyQA | 592 / 9.251 | 80,35 | 80,48 | +0,13 [-0,03; +0,33] |
| SciFact, English | 300 / 5.183 | 70,42 | 70,27 | -0,15 [-0,72; +0,39] |

El autor advierte que estas cifras de MIRACL se obtuvieron con negativos hard y una coleccion reducida de pasajes, por lo que no son comparables con resultados publicados sobre MIRACL completo.

Latencia por texto en Apple M4:

| Tokens | Hasta 32 | 33-64 | 65-128 | 129-256 | 257-512 |
|---|---:|---:|---:|---:|---:|
| Neural Engine | 4,8 ms | 4,8 ms | 6,7 ms | 19,7 ms | 52,6 ms |
| CPU | 12,3 ms | 18,3 ms | 31,7 ms | 59,5 ms | 120,6 ms |
| GPU | 14,4 ms | 21,4 ms | 37,5 ms | 70,8 ms | 140,1 ms |

## Requisitos de hardware

- Plataforma obligatoria: Apple silicon con macOS 15 o posterior para el uso recomendado en Neural Engine; como alternativa funciona en CPU y GPU del mismo hardware.
- Espacio en disco: 0,6 GB para el repositorio (paquete de 563 MB comprimido/cuantizado).
- No esta disenado para GPU NVIDIA, AMD ni aceleradores CUDA/ROCm; la libreria es `coreml`.
- Inicio en frio: unos 90 segundos la primera vez tras la descarga por la compilacion del paquete; arranques posteriores, unos 2 segundos.
- Throughput aproximado en M4: hasta 208 textos por segundo en textos de hasta 64 tokens; unos 19 textos por segundo en textos de 257-512 tokens.
- Opciones de despliegue: Core ML con `coremltools` y `huggingface_hub`; en Swift, configurando `computeUnits` a `.cpuAndNeuralEngine`. vLLM, llama.cpp, Ollama y TGI no son aplicables a este formato.
- Requisito de memoria: el autor indica mantener las ultimas matrices de entrada de cada ventana mientras el modelo este cargado (como hace `embed.py`), para evitar cierres durante pausas entre llamadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/multilingual-e5-large-CoreML | no disponible (base: large) | 512 tokens | Core ML int8, Apple silicon | MIT | Repo con 0 descargas |
| intfloat/multilingual-e5-large | no disponible en la informacion | 512 tokens | PyTorch (FP32), GPU/CPU | MIT | Modelo original en HF |
| Alternativas de embeddings multilingues (BGE-M3, LaBSE, e5-small) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar el paquete Core ML con su modelo original: misma licencia MIT, mismo contexto de 512 tokens y misma dimensionalidad de 1024, con una diferencia de nDCG@10 dentro de los intervalos de confianza del 95 % en todos los conjuntos evaluados.

## Limitaciones y advertencias

- Uso restringido a Apple silicon: el modelo no es utilizable en servidores Linux con GPU NVIDIA ni en entornos de produccion no Apple.
- Requiere los prefijos `query: ` y `passage: ` en cada texto; omitirlos degrada la calidad de recuperacion segun el autor.
- El autor advierte de que textos no relacionados puntuan alrededor de 0,7; solo debe interpretarse el orden relativo de las puntuaciones, no umbrales absolutos.
- Ventana de 512 tokens: los documentos mas largos deben partirse en chunks, con el coste de perdida de contexto entre fragmentos.
- La ejecucion en Python puede cerrar el proceso si no se conservan los arrays de entrada de la ultima ventana, segun el propio autor.
- Cuantizacion int8: las diferencias frente a FP32 son pequenas en las pruebas publicadas, pero no se han evaluado en dominios ajenos a los seis conjuntos reportados.
- Licencia MIT, sin restriccion declarada para uso comercial.
- Repo recien creado (27 de diciembre de 2026), con 0 descargas y 0 likes: sin uso comunitario documentado ni validacion independiente.
- La model card del autor es la unica fuente tecnica; no hay paper, informacion de entrenamiento ni evaluacion de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/multilingual-e5-large-CoreML
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Script de ejemplo: https://huggingface.co/Xylolabs/multilingual-e5-large-CoreML/blob/main/embed.py
- Benchmarks del autor: https://huggingface.co/Xylolabs/multilingual-e5-large-CoreML/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/multilingual-e5-large-CoreML/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/multilingual-e5-large-CoreML/blob/main/NOTICE
- Organizacion del autor en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
