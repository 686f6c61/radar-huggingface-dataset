# strangelab/embeddinggemma-2-mmproj-Q5_K_M-GGUF

## Resumen

EmbeddingGemma 2 mmproj Q5_K_M es una cuantizacion GGUF del proyector multimodal del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario strangelab. El artefacto contiene unicamente el proyector imagen/audio en formato Q5_K_M (400,3 MB), pensado para funcionar junto al modelo de texto Q8 oficial (309,9 MB) dentro de llama.cpp. El objetivo es habilitar busqueda local de fotos y grabaciones mediante descripciones en lenguaje natural, reduciendo el espacio en disco un 18 % frente al proyector Q8 oficial (710,1 MB totales frente a 864,7 MB).

La relevancia de esta publicacion es practica: demuestra que es posible ejecutar un pipeline de recuperacion multimodal (texto-imagen y texto-audio) en hardware modesto, con un consumo de disco inferior a 1 GB. El autor incluye una evaluacion propia sobre indices mixtos de fotos y audios usando Flickr8k y Clotho, con resultados que muestran un rendimiento excelente en recuperacion de imagenes y notablemente inferior en audio.

Se trata de un artefacto derivado, no de un modelo entrenado desde cero: hereda la licencia Apache 2.0 del modelo base y su calidad depende enteramente de `google/embeddinggemma-2`. La ficha tecnica del modelo base (parametros, contexto, idiomas) no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) para modelo de embeddings; arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (proyector); el modelo de texto companion es Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del proyector | 400.291.264 bytes (400,3 MB) |
| Tamano instalado total | 710.146.720 bytes (710,1 MB, incluyendo modelo de texto Q8) |
| Modelo base | google/embeddinggemma-2 |
| Pipeline | feature-extraction |
| Version de llama.cpp evaluada | b13171 |

## Arquitectura y entrenamiento

El artefacto es un proyector multimodal cuantizado a Q5_K_M, disenado para acoplarse al modelo de texto Q8 de EmbeddingGemma 2 en llama.cpp. No se dispone de informacion sobre la arquitectura interna del proyector ni del modelo base en la documentacion proporcionada: no se detallan capas, dimensiones de embedding, mecanismo de atencion ni estrategia de fusion multimodal. El autor no describe el proceso de entrenamiento, los datos utilizados ni si hubo fases de alineacion o ajuste fino.

La unica innovacion tecnica documentada es la propia cuantizacion: el proyector Q5_K_M reduce el peso de 554,8 MB (Q8) a 400,3 MB, un ahorro de 154,5 MB, manteniendo metricas de recuperacion practicamente identicas en el benchmark del autor. El artefacto se distribuye como repositorio de 0,4 GB y requiere el modelo de texto Q8 por separado para funcionar.

## Capacidades

- Generacion de embeddings multimodales para recuperacion texto-imagen y texto-audio.
- Recuperacion de imagenes a partir de descripciones en lenguaje natural (image-text-retrieval).
- Recuperacion de grabaciones de audio a partir de descripciones textuales (audio-retrieval).
- Construccion de indices mixtos que combinan fotos y audios en un mismo espacio vectorial.
- Extraccion de caracteristicas (feature-extraction) compatible con llama.cpp.
- Integracion con el ecosistema openclaw segun los tags del repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda de fotos en bibliotecas personales: indexar un directorio de imagenes y recuperarlas mediante descripciones como "perro corriendo en la playa al atardecer", usando el espacio vectorial compartido entre texto e imagen.
- Organizacion de archivos de audio: indexar grabaciones y localizar clips por descripcion ("entrevista con ruido de fondo en una cafeteria"), util para archivos de podcast o notas de voz.
- Indices mixtos foto-audio: construir un unico indice de 192 archivos (96 fotos y 96 audios) y consultar con lenguaje natural, como demuestra el benchmark del autor sobre Flickr8k y Clotho.
- Prototipos de buscador semantico local: desplegar un motor de busqueda multimodal en un portatil sin GPU dedicada, dado el bajo consumo de disco (710 MB) y la compatibilidad con llama.cpp.
- Etiquetado y deduplicacion de archivos multimedia: calcular embeddings de una coleccion y agrupar elementos visual o acusticamente similares para tareas de curaduria.
- Sistemas de recomendacion de contenido: usar similitud coseno entre embeddings de descripciones y archivos para sugerir fotos o audios relacionados.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la perdida de calidad al pasar de Q8 a Q5_K_M en pipelines de recuperacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre indices mixtos de fotos y audios (llama.cpp b13171). Cada consulta usa una caption humana para recuperar su archivo original entre fotos y grabaciones.

| Indice | Consultas | Q8 top-1 | Q5 top-1 | Q8 top-5 | Q5 top-5 |
|---|---:|---:|---:|---:|---:|
| 96 fotos + 96 audios | 480 captions de foto | 462 | 465 | 480 | 480 |
| 96 fotos + 96 audios | 480 captions de audio | 76 | 71 | 198 | 201 |
| 64 fotos + 64 audios | 320 captions de foto | 306 | 303 | 320 | 320 |
| 64 fotos + 64 audios | 320 captions de audio | 47 | 52 | 156 | 155 |

| Metrica de tamano | Q8 oficial | Q5_K_M (este repo) |
|---|---:|---:|
| Proyector | 554.821.056 B | 400.291.264 B |
| Modelo de texto | 309.9 MB | 309.9 MB |
| Total instalado | 864.676.512 B | 710.146.720 B |

Observaciones: en recuperacion de fotos, Q5 iguala o supera ligeramente a Q8 en top-1 (465 frente a 462 en el primer indice) y empata en top-5 (480/480). En audio, el rendimiento es mucho menor en terminos absolutos (top-1 de 71-76 sobre 480) y Q5 y Q8 se alternan la ventaja sin diferencias significativas. El autor senala que las fotos funcionan "mucho mejor que los sonidos". Los resultados no estan verificados de forma independiente.

## Requisitos de hardware

- Disco: 710,1 MB para el conjunto completo (proyector Q5_K_M + modelo de texto Q8); 400,3 MB si solo se cuenta el proyector.
- VRAM/RAM: no se publican cifras de memoria en inferencia; el tamano de los pesos sugiere que cabe holgadamente en cualquier GPU consumer moderna y en CPU.
- GPU: no se especifican modelos recomendados; por volumen de pesos, tarjetas con 2-4 GB de memoria libre deberian ser suficientes, aunque el dato no esta confirmado.
- CPU: viable en inferencia por CPU dado el reducido tamano del conjunto.
- Despliegue: llama.cpp (version b13171 evaluada por el autor); no se documentan integraciones con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Proyector | Total instalado | Recuperacion foto top-1 | Recuperacion audio top-1 | Licencia |
|---|---:|---:|---:|---:|---|
| Este repo (Q5_K_M) | 400,3 MB | 710,1 MB | 465/480 (indice 96+96) | 71/480 (indice 96+96) | Apache 2.0 |
| ggml-org/embeddinggemma-2-GGUF Q8 | 554,8 MB | 864,7 MB | 462/480 (indice 96+96) | 76/480 (indice 96+96) | Apache 2.0 |

No se dispone de informacion sobre otros modelos comparables de embeddings multimodales en la documentacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en recuperacion de audio es bajo en terminos absolutos: solo 71-76 aciertos en top-1 sobre 480 consultas, frente a 462-465 en fotos.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y se ejecutaron sobre indices pequenos (96 o 64 elementos por modalidad).
- El artefacto es solo el proyector: no funciona de forma autonoma y requiere el modelo de texto Q8 de EmbeddingGemma 2 por separado.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion; al ser un modelo de embeddings, el riesgo de alucinacion se traslada a recuperaciones irrelevantes.
- No hay informacion sobre el contexto maximo soportado ni sobre el rendimiento con textos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/embeddinggemma-2`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- La fecha de creacion declarada (2026-12-14) es posterior a la de esta ficha; conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/embeddinggemma-2-mmproj-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- GGUF oficial Q8 de referencia: https://huggingface.co/ggml-org/embeddinggemma-2-GGUF
- Dataset Flickr8k: https://huggingface.co/datasets/jxie/flickr8k
- Dataset Clotho: https://huggingface.co/datasets/AdoptedIrelia/clotho
- llama.cpp: https://github.com/ggml-org/llama.cpp
