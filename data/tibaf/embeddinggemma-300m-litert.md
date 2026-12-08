# tibaf/embeddinggemma-300m-litert

## Resumen

Este repositorio es un espejo de distribucion de los ficheros LiteRT de la familia EmbeddingGemma, desarrollada por Google DeepMind y convertida a LiteRT por la comunidad Google AI Edge. No se trata de un modelo nuevo ni de un fine-tuning: los ficheros son copias byte a byte de los originales, alojadas por el autor (tibaf) para que la aplicacion Memoyad tenga una fuente de descarga estable y verificable mediante SHA-256. El valor practico del repo es, por tanto, la disponibilidad y la integridad de los artefactos, no una aportacion tecnica sobre los pesos.

Contiene dos artefactos: EmbeddingGemma 2 Text Vision 440M en formato `.litertlm` (un unico fichero que proyecta imagenes y texto a un mismo espacio de 768 dimensiones, ejecutable en CPU y GPU mediante LiteRT-LM) y EmbeddingGemma 300M en formato `.tflite` con cuantizacion de precision mixta y secuencia de 256 tokens, junto a su tokenizador SentencePiece. Ambos estan pensados para inferencia on-device en moviles y dispositivos de borde.

La relevancia actual es la de un modelo de embeddings pequeno y ligero que permite busqueda semantica, RAG y similitud de frases sin salir del dispositivo, con la ventaja de privacidad y latencia que ello implica. Conviene advertir que la model card no documenta parametros, contexto, idiomas ni resultados de benchmarks; los datos de esta ficha proceden de los metadatos del repo y de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings; la model card no describe la arquitectura interna) |
| Parametros totales | 440M en el artefacto text-vision; 300M en el artefacto tflite (segun nomenclatura de los ficheros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el fichero 300M se etiqueta como `seq256`, lo que sugiere secuencia de 256 tokens |
| Tipos de cuantizacion | precision mixta en el artefacto 300M (`mixed-precision.tflite`); no disponible para el 440M |
| Idiomas soportados | no disponible |
| Licencia | EmbeddingGemma 2: Apache 2.0. EmbeddingGemma 300M: Gemma Terms of Use (con Gemma Prohibited Use Policy). El repo agrega ambas como `gemma-terms-and-apache-2.0` |
| Formato de pesos | LiteRT: `.litertlm` (LiteRT-LM) y `.tflite`; tokenizador SentencePiece (`.model`) |
| Dimension del embedding | 768 (espacio compartido texto-imagen en EmbeddingGemma 2 Text Vision 440M) |
| Tamano del repo | 0,6 GB |
| Libreria | litert |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

La model card del espejo no aporta informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo unico documentado es el resultado funcional: EmbeddingGemma 2 Text Vision 440M produce embeddings de 768 dimensiones en un espacio compartido para imagen y texto, y EmbeddingGemma 300M opera con una secuencia de 256 tokens en un grafico TFLite de precision mixta.

La innovacion tecnica relevante no esta en el modelo sino en el empaquetado: la conversion a LiteRT y LiteRT-LM permite ejecutar los embeddings en CPU y GPU de dispositivos moviles. El repositorio incluye builds especificos para chips con NPU en el repositorio de origen (no espejados aqui). El autor declara explicitamente que no se han modificado pesos, grafos ni tokenizador, y publica los SHA-256 de cada fichero para verificar la integridad de la descarga.

## Capacidades

- Generacion de embeddings de texto para similitud de frases y busqueda semantica.
- Embeddings multimodales de imagen y texto en un mismo espacio de 768 dimensiones (solo el artefacto EmbeddingGemma 2 Text Vision 440M).
- Ejecucion on-device en CPU y GPU mediante LiteRT-LM.
- Compatible con el pipeline `sentence-similarity` de Hugging Face.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la model card no lista idiomas).
- Modo thinking, vision o audio: vision unicamente en el artefacto 440M; sin modo thinking ni audio documentados.

## Casos de uso

- Busqueda semantica local en aplicaciones moviles: el artefacto 300M, con 179 MB en disco, permite indexar y consultar documentos en el propio dispositivo sin enviar texto a un servidor, lo que reduce latencia y preserva la privacidad.
- RAG on-device: EmbeddingGemma 2 Text Vision 440M puede vectorizar tanto capturas o fotos como texto de la base de conocimiento, de modo que una app puede recuperar informacion relevante a partir de una imagen tomada por el usuario.
- Deduplicacion y agrupacion de contenido: calculando similitud coseno entre embeddings de titulares, resenas o mensajes se pueden agrupar elementos casi identicos en pipelines de moderacion o analitica.
- Clasificacion zero-shot por prototipos: comparar el embedding de un texto con embeddings de etiquetas predefinidas permite clasificar tickets de soporte o correos sin entrenar un clasificador especifico.
- Recomendacion de contenido: los embeddings de 768 dimensiones sirven para construir indices vectoriales ligeros que alimenten un motor de recomendaciones en apps de lectura o catalogo.
- Verificacion de integridad en despliegues: el repo publica SHA-256 por fichero, de modo que un pipeline de CI puede fijar el commit y comprobar el hash antes de empaquetar el modelo en una build movil.
- Filtrado previo en el borde: usar el modelo pequeno para descartar candidatos irrelevantes antes de invocar un modelo mayor en la nube reduce coste y consumo de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el caso habitual, ya que el objetivo es inferencia en CPU/GPU movil; los ficheros ocupan 179 MB (300M tflite) y 388 MB (440M litertlm) en disco.
- GPU recomendadas: no disponibles; la model card solo indica ejecucion en CPU y GPU mediante LiteRT-LM.
- Cabe en GPU de consumo: si, por tamano (300M y 440M de parametros), aunque la via soportada documentada es LiteRT en dispositivos moviles, no CUDA.
- Opciones de despliegue: LiteRT-LM (repositorio google-ai-edge/LiteRT-LM) y el runtime TFLite; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| EmbeddingGemma 2 Text Vision 440M (este repo) | 440M | no disponible | 768 | Apache 2.0 | LiteRT-LM, CPU/GPU movil |
| EmbeddingGemma 300M (este repo) | 300M | 256 tokens (segun nombre del fichero) | no disponible | Gemma Terms of Use | TFLite, precision mixta |
| Alternativas de embeddings on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no se incluye una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: no esta afiliado ni respaldado por Google, y el autor no garantiza soporte ni actualizaciones mas alla de la sincronizacion con los repositorios de origen.
- No es un modelo generativo: no produce texto, no soporta instrucciones, tool calling ni razonamiento multi-paso; solo genera embeddings.
- La model card no documenta idiomas, sesgos, tasas de alucinacion ni evaluaciones de calidad; cualquier uso en produccion requiere evaluacion propia.
- Licencias distintas por artefacto: el 440M es Apache 2.0, pero el 300M esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con restricciones adicionales para uso comercial que deben revisarse antes de desplegar.
- El artefacto 300M esta limitado a secuencias de 256 tokens, lo que restringe la longitud de los textos a vectorizar en una sola pasada.
- Los builds para NPU de chips moviles especificos no estan espejados; solo esta disponible la build generica CPU/GPU.
- La fecha de creacion del repo (2026-09-27) y la referencia a EmbeddingGemma 2 deben tratarse con cautela; verificar siempre contra los repositorios de origen antes de fijar una version.

## Enlaces

- Repositorio espejo: https://huggingface.co/tibaf/embeddinggemma-300m-litert
- Repositorio de licencias del autor: https://huggingface.co/tibaf/embeddinggemma/blob/main/README.md#licenses
- Origen EmbeddingGemma 2 Text Vision 440M LiteRT: https://huggingface.co/litert-community/embeddinggemma-2-text-vision-440m-litert-lm
- Origen EmbeddingGemma 300M LiteRT: https://huggingface.co/litert-community/embeddinggemma-300m
- Model card de EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia Apache 2.0: https://huggingface.co/tibaf/embeddinggemma/blob/main/LICENSE-APACHE-2.0.txt
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Pagina de licencia citada por el autor: https://ai.google.dev/gemma/docs/gemma_4_license
- Aplicacion Memoyad: https://memoyad.com
