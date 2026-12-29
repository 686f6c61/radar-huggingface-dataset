# SajjadMajdi/facet-files-search

## Resumen

facet-files-search es un repositorio de Hugging Face publicado por SajjadMajdi que contiene el modelo de busqueda de fotos en dispositivo (on-device) de la aplicacion Facet Files. No es un modelo de nueva creacion, sino una adaptacion de EmbeddingGemma 2 de Google: conserva unicamente las ramas de imagen y texto, cuantiza los pesos a 4 bits (con algunas capas pequenas en 8 bits), recorta el vocabulario al necesario para ingles y persa y empaqueta el resultado en un formato de archivo propio que consumen `gemma.facet.00` y `gemma.facet.01`. El modelo resuelve la recuperacion semantica de fotos mediante consultas en texto (en ingles y persa) dentro de una aplicacion movil.

El artefacto combinado ocupa 176.654.848 bytes (aproximadamente 168 MiB) y el repositorio completo pesa 0,2 GB. La inferencia no la realiza un runtime generico, sino un motor C pequeno integrado en la aplicacion Android (modulo `jni` con `sense.c`, `sense.h` y `sense_sdot.c`), por lo que el modelo no se puede cargar directamente con vLLM, llama.cpp u Ollama. Es relevante en 2026 como ejemplo de destilacion y cuantizacion de un modelo de embeddings multimodal para busqueda local de fotos sin nube, con licencia Apache 2.0 para los pesos y una aplicacion cliente GPL-3.0.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 2026-12-26 y actualizado el mismo dia. La documentacion es escasa: la model card no detalla dimensiones de embedding, resolucion de imagen, ni metricas de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de google/embeddinggemma-2 (modelo de embeddings multimodal imagen-texto); solo se conservan las ramas de imagen y texto |
| Parametros totales | No disponible (tamano de pesos empaquetado: 176.654.848 bytes, 168 MiB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en la mayoria de pesos, 8 bits en algunas capas pequenas; formato de archivo propio (`gemma.facet.00` / `gemma.facet.01`) |
| Idiomas soportados | Ingles y persa (vocabulario recortado a lo necesario para ambos) |
| Licencia | Apache 2.0 (pesos); la aplicacion y su motor C son GPL-3.0 |
| Formato de pesos | Formato binario propio de Facet Files, dividido en dos partes (`gemma.facet.00` y `gemma.facet.01`) |

Datos adicionales: SHA-256 de los archivos unidos `58b66ee0e75e73c2b3ba56d774d4b82cffc8b74e500a6a9c356b5b3b738098ea`. Modelo base declarado: `google/embeddinggemma-2`. Pipeline no disponible. Tamano del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El modelo parte de EmbeddingGemma 2 de Google, un modelo de embeddings que produce representaciones vectoriales compartidas para texto e imagen. La adaptacion de SajjadMajdi elimina las componentes del modelo base no necesarias para busqueda de fotos, conservando unicamente las ramas de imagen y palabra, y recorta la lista de vocabulario para limitarla a los tokens requeridos en ingles y persa. Los pesos se cuantizan a 4 bits (con un subconjunto pequeno de capas en 8 bits) y se serializan en un formato propio de dos partes que la aplicacion descarga cuando el usuario activa la busqueda.

No se han publicado detalles del proceso de entrenamiento o ajuste posterior: la model card no indica tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni tecnicas de alineacion, que ademas no encajan con el caso de un modelo exclusivamente de embeddings. El pipeline de conversion esta disponible en el script `sense_model.py` del repositorio de Facet Files, y la inferencia se realiza en el telefono mediante un motor C propio (GPL-3.0) con funciones de producto escalar optimizadas (`sense_sdot.c`).

## Capacidades

- Generacion de embeddings de imagen: convierte fotos en vectores para busqueda semantica.
- Generacion de embeddings de texto: codifica consultas en ingles y persa en el mismo espacio vectorial.
- Similitud vectorial: el motor C integrado calcula la similitud entre consulta y fotos mediante producto escalar.
- Busqueda local de fotos: funciona completamente en el dispositivo, sin llamadas de red para la inferencia.
- Multilingue limitado: ingles y persa.
- No soporta generacion de texto, razonamiento, tool calling, agentes, codigo, vision generativa ni modos de pensamiento: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda de fotos por descripcion en ingles o persa en la app Facet Files: el usuario escribe "playa al atardecer" o la version en persa, el motor genera el embedding de la consulta y lo compara con los vectores de las fotos indexadas. Es el caso de uso principal y el unico documentado por el autor.
- Indice de fotos en el dispositivo sin conexion: al activar la busqueda, la app descarga `gemma.facet.00` y `gemma.facet.01`, el motor `jni` genera los embeddings de la galeria y las fotos quedan buscables aunque no haya cobertura.
- Indexacion incremental de album: al anadir fotos nuevas, solo se calcula el embedding de la imagen nueva y se anade al indice existente, sin reindexar toda la galeria.
- Clasificacion y agrupacion de fotos por similitud coseno: usar los vectores generados para agrupar fotos visualmente cercanas (por ejemplo, agrupar fotos de un mismo viaje) ordenandolas por similitud.
- Filtro de busqueda en apps de galeria o gestores de archivos: integrar los pesos y el motor C en una app Android nueva (GPL-3.0) para ofrecer un campo de busqueda semantica de imagenes.
- Busqueda cross-modal en aplicaciones bilingues persa-ingles: usuarios que alternan consultas en persa y en ingles sobre el mismo corpus de fotos, gracias al espacio vectorial compartido.
- Prototipado de recuperacion de imagenes en dispositivos con poca memoria: 168 MiB de pesos cuantizados permiten desplegar un sistema de recuperacion multimodal en moviles de gama media frente a los cientos de MB de EmbeddingGemma 2 completo.

Los casos 4 a 7 son extrapolaciones tecnicas del tipo de modelo; la model card solo documenta explicitamente la busqueda de fotos en Facet Files.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (recall@k, mAP), ni tamanos de embedding, ni comparativas con EmbeddingGemma 2 sin cuantizar.

## Requisitos de hardware

- VRAM: no aplica en inferencia movable clasica; el modelo se ejecuta en CPU del telefono con el motor C integrado. Los pesos ocupan 168 MiB en almacenamiento y en memoria al cargarse.
- GPU de escritorio: no hay datos de ejecucion en GPU; no existe un runtime documentado para A100, H100, RTX 4090 ni similares.
- Dispositivo objetivo: telefono compatible con la app Facet Files (Android, motor JNI); no se especifica RAM minima. 168 MiB de pesos cuantizados a 4-8 bits permiten cargarlos en moviles de gama media, aunque no se publican cifras de memoria pico.
- Opciones de despliegue: ninguna generica (vLLM, llama.cpp, Ollama, TGI no son compatibles con el formato propio). El motor C `sense.c` / `sense.h` / `sense_sdot.c` integrado en el modulo JNI de Facet Files es la unica via documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Multimodal | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| facet-files-search (este) | 168 MiB cuantizados a 4-8 bits | No disponible | Texto e imagen (embeddings) | Ingles y persa | Apache 2.0 (pesos); app GPL-3.0 | Hugging Face + repo GitHub Facet Files |
| google/embeddinggemma-2 | No disponible en la informacion | No disponible | Texto e imagen (embeddings) | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos de embeddings imagen-texto | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es con su modelo base, EmbeddingGemma 2: este repositorio reduce el peso a 168 MiB, recorta el vocabulario a ingles y persa, descarta ramas no usadas y necesita un motor C propio. No se dispone de datos para comparar motores de embeddings alternativos como CLIP o SigLIP sin inventar cifras.

## Limitaciones y advertencias

- Formato propietario: los archivos `gemma.facet.00` y `gemma.facet.01` no son safetensors ni GGUF; aunque figuren en Hugging Face, no se pueden cargar con los runtimes habituales.
- Fragmentacion: el modelo esta dividido en dos partes que deben concatenarse en orden para obtener el archivo de 176.654.848 bytes; el SHA-256 documentado permite verificar la union.
- Idiomas restringidos: el vocabulario recortado solo cubre ingles y persa; las consultas en otros idiomas, incluido el castellano, no estan soportadas.
- Sin soporte multilingue ni generativo: es un modelo de embeddings, no responde preguntas ni genera texto.
- Sesgos y alucinacion: no se ha publicado informacion sobre sesgos de recuperacion (por ejemplo, sesgo de genero o etnia en la recuperacion de imagenes) ni curvas de fallo de recuperacion.
- Cuantizacion agresiva: la cuantizacion a 4 bits (y algunas capas a 8) puede degradar la precision de los embeddings frente al modelo base; no hay datos publicados que cuantifiquen esa perdida.
- Licencias: los pesos son Apache 2.0, pero el motor C y la aplicacion Facet Files son GPL-3.0; integrar el motor en un producto propio implica obligaciones GPL-3.0.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, publicacion reciente (2026-12-26), sin resultados de benchmarks ni documentacion de API de embeddings.
- No se documentan requisitos minimos de hardware ni versiones de Android soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SajjadMajdi/facet-files-search
- Modelo base EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Repositorio Facet Files: https://github.com/Sajjad-Majdi/Facet-Files
- Rama de modelos con los mismos archivos: https://github.com/Sajjad-Majdi/Facet-Files/tree/models
- Motor C (JNI): https://github.com/Sajjad-Majdi/Facet-Files/tree/main/gallery/src/main/jni
- Script de conversion: https://github.com/Sajjad-Majdi/Facet-Files/blob/main/gallery/tools/sense_model.py
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
