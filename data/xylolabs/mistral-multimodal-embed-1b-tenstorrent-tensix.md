# Xylolabs/Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix

## Resumen

Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix es una distribucion cuantizada del modelo de embeddings multimodales mistralai/Mistral-Multimodal-Embed-1B, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent con arquitectura Tensix. El modelo base resuelve el problema de obtener representaciones vectoriales densas a partir de entradas de texto e imagen, lo que permite construir sistemas de recuperacion, busqueda semantica y clasificacion sobre contenido mixto.

Esta variante no introduce un modelo nuevo: es un conjunto de pesos en safetensors BF16 cuyas matrices lineales cuantizadas se alinean de forma bit-exacta con la rejilla de bloque flotante de TT-NN (`ttnn.bfloat8_b`), de modo que el runtime de Tenstorrent las empaqueta sin perdida adicional por cuantizacion. El resultado empaquetado ocupa 1,557 GB y conserva una similitud coseno de 0,999829 en texto y 0,999822 en imagen respecto al modelo BF16 original.

La relevancia actual es de nicho pero concreta: permite desplegar un encoder multimodal de 1B parametros en hardware Tenstorrent (tt-metal/ttnn) manteniendo practicamente identicas las representaciones del modelo de referencia. La licencia Apache 2.0 facilita su uso comercial. No se dispone de informacion publicada sobre idiomas soportados ni sobre benchmarks de tareas aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de embeddings (base: Mistral-Multimodal-Embed-1B); pesos cuantizados en block-floating-point para Tensix |
| Parametros totales | 1B (heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (block-floating-point, bloque 16) en capas lineales de texto, vision y temporales; `bf16` en embeddings, convoluciones, normalizaciones y sesgos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales alineadas a la rejilla `ttnn.bfloat8_b`); tamano empaquetado 1,557 GB; repo 2,5 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder multimodal de 1B parametros orientado a feature-extraction: produce embeddings de texto e imagen en un espacio compartido, con capas lineales separadas para cada modalidad y componentes temporales. Esta publicacion no entrena ni ajusta el modelo; aplica una cuantizacion post-entrenamiento de tipo block-floating-point (GPTQ sobre rejilla BFP) que fuerza cada matriz lineal cuantizada a caer exactamente sobre los valores representables por `ttnn.bfloat8_b`, con busqueda de exponente por bloque de 16 elementos. El resto de tensores (embeddings, convoluciones, normalizaciones y sesgos) se mantiene en BF16.

La innovacion tecnica reside en la alineacion bit-exacta con el formato nativo de TT-NN: al cargar los pesos, el runtime de Tenstorrent no necesita recuantizar, evitando la perdida acumulada habitual. La verificacion se realiza mediante similitud coseno frente al modelo BF16 (`bfdaf7bd`), con valores de 0,999829 (texto) y 0,999822 (imagen). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica, recuperacion y clustering.
- Generacion de embeddings de imagen en el mismo espacio vectorial que el texto (multimodal).
- Componentes temporales para secuencias (utilidad en video o series de frames, segun el modelo base).
- Extraccion de caracteristicas para pipelines de feature-extraction (`pipeline_tag: feature-extraction`).
- Ejecucion sobre aceleradores Tenstorrent mediante TT-NN (`ttnn.bfloat8_b`) y las herramientas tensix-bfp-gptq y tensix-runner.
- Soporte de tool calling / function calling: no disponible (es un modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): vision integrada via embeddings; audio no disponible.

## Casos de uso

- Busqueda semantica multimodal: indexar un corpus de imagenes y textos con embeddings del modelo y recuperar por similitud coseno; la cuantizacion BFP8 mantiene las representaciones practicamente identicas al BF16, por lo que los indices construidos con el modelo original siguen siendo validos.
- Recuperacion aumentada (RAG) sobre documentos con figuras: generar embeddings de fragmentos de texto y de imagenes incrustadas para un mismo indice vectorial, aprovechando el espacio compartido texto-imagen.
- Clasificacion zero-shot de imagenes: comparar el embedding de una imagen con embeddings de etiquetas textuales para asignar categorias sin entrenamiento adicional.
- Deduplicacion y clustering de contenido mixto: agrupar imagenes y textos similares en grandes colecciones mediante similitud de embeddings.
- Moderacion de contenido visual: calcular embeddings de imagenes entrantes y compararlos contra un conjunto de referencia de contenido no deseado.
- Despliegue en hardware Tenstorrent: servir el encoder en aceleradores Tensix con TT-NN, reduciendo el coste energetico frente a GPU y evitando recuantizacion en carga gracias a la alineacion bit-exacta.
- Sistemas de recomendacion visual: representar items e imagenes de catalogo como vectores para recuperacion por vecino mas cercano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas aguas abajo en la informacion disponible. Los unicos datos de rendimiento publicados son las metricas de fidelidad de cuantizacion frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Similitud coseno texto vs BF16 | 0,999829 |
| Similitud coseno imagen vs BF16 | 0,999822 |
| Tamano empaquetado | 1,557 GB |
| Formato de capas lineales | `ttnn.bfloat8_b` (bloque 16, bit-exacto) |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix (TT-NN / tt-metal); no es una distribucion pensada para GPU convencional.
- VRAM equivalente: no aplica; el consumo depende de la memoria del dispositivo Tensix. El repo ocupa 2,5 GB y los pesos empaquetados 1,557 GB.
- GPU recomendadas: no disponible (el modelo esta formateado para Tensix; en GPU habria que usar el modelo base BF16 o recuantizar).
- Compatibilidad con GPU de consumo: no disponible para esta variante; el modelo base de 1B en BF16 requeriria del orden de 2-3 GB, pero esta publicacion no esta preparada para ese entorno.
- Opciones de despliegue: TT-NN con `ttnn.bfloat8_b`, tensix-bfp-gptq y tensix-runner; carga tambien con `transformers` segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix (este) | 1B | no disponible | safetensors BFP8 para Tensix | Apache 2.0 | Hugging Face (Xylolabs) |
| mistralai/Mistral-Multimodal-Embed-1B (base) | 1B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (Mistral AI) |
| Alternativas de embeddings multimodales de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no admite generacion de texto, tool calling ni razonamiento multi-paso.
- Dependencia de hardware: los pesos estan alineados a la rejilla `ttnn.bfloat8_b`; su uso fuera de TT-NN puede requerir conversion y no ofrece la ventaja de empaquetado sin perdida.
- La cuantizacion BFP8 introduce una desviacion minima pero no nula (similitud coseno ~0,9998); en aplicaciones con umbrales muy estrictos conviene validar contra el modelo BF16.
- Idiomas soportados no documentados: riesgo de cobertura desigual en lenguas distintas del ingles.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos del modelo base; al ser un encoder, el riesgo de alucinacion se traslada a los sistemas de recuperacion que lo usan (falsos positivos por similitud).
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar la model card de mistralai/Mistral-Multimodal-Embed-1B.
- Repositorio con 0 descargas y 0 likes: ecosistema y soporte comunitario practicamente inexistentes; validar en produccion antes de adoptarlo.
- Longitud de contexto no documentada: limita la planificacion de pipelines con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
