# paulccg/Qwen4-35B-A3B-mmproj-GGUF

## Resumen

`paulccg/Qwen4-35B-A3B-mmproj-GGUF` es un repositorio comunitario que contiene unicamente el proyector de vision (mmproj) del modelo multimodal Qwen4-35B-A3B, convertido a GGUF con cuantizacion Q8_0 para su uso en llama.cpp. No es un modelo completo: incluye el codificador de vision y el proyector, y requiere el GGUF de texto correspondiente de Qwen4-35B-A3B para generar respuestas.

La aportacion tecnica principal es una conversion que reduce el tamano del fichero a 469,09 MiB frente a los 585,74 MiB del Q8_0 de ggml-org y los 861,00 MiB del BF16 de Unsloth. Para lograrlo, el autor amplia las capas feed-forward de 4.304 a 4.352 canales, anadiendo 48 canales con pesos, sesgos y columnas inicializados a cero, de modo que las 110 matrices lineales puedan cuantizarse en Q8_0 sin dejar 27 matrices en F16. El modelo de lenguaje no se modifica y no hubo entrenamiento adicional.

Es relevante para desarrolladores que ejecutan modelos multimodales en local con llama.cpp y quieren reducir el consumo de memoria del codificador de vision sin cambiar el modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de vision y proyector (mmproj) para Qwen4-35B-A3B; transformador multimodal |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el fichero Q8_0 ocupa 469,09 MiB) |
| Parametros activos | No disponible (el modelo base es Qwen4-35B-A3B, presumiblemente MoE, pero no se detalla en la informacion) |
| Longitud de contexto | No disponible (depende del modelo de texto; el ejemplo usa 128 tokens de generacion) |
| Tipos de cuantizacion | Q8_0 (110 matrices lineales); el repo incluye tambien referencias a BF16 y Q8_0 de terceros |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mmproj-Qwen4-35B-A3B-Q8_0.gguf) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el proyector multimodal (mmproj) del modelo Qwen4-35B-A3B: el codificador de vision y la proyeccion que transforma las caracteristicas de imagen en vectores de 2.048 valores compatibles con el modelo de lenguaje. El modelo base es Qwen/Qwen4-35B-A3B, y esta conversion parte del BF16 GGUF de Unsloth.

La innovacion tecnica es la ampliacion de 48 canales en las capas feed-forward del codificador de vision: las matrices originales tienen filas de 4.304 valores, que no encajan en los grupos de 32 de Q8_0 y obligaban a mantener 27 matrices en F16 (255,34 MiB). Al ampliar a 4.352 canales (multiplo de 32 y de 256), todas las matrices pueden cuantizarse en Q8_0. Los canales nuevos se inicializan a cero y no contribuyen a la salida antes de la cuantizacion. No hubo entrenamiento adicional; el modelo de lenguaje permanece sin cambios.

## Capacidades

- Extraccion de caracteristicas de imagen (pipeline declarado: image-feature-extraction).
- Entrada de imagen en llama.cpp combinada con el GGUF de texto de Qwen4-35B-A3B para generar respuestas multimodales.
- Procesamiento de imagenes con hasta 2.116 tokens de imagen por defecto en llama.cpp b13638 con Flash Attention.
- Reproduccion byte a byte de los 454 tokens proyectados de imagen respecto al control BF16 con los 48 canales extra (verificado con tres muestras de scikit-image).
- Soporte de ejecucion en CPU con `--no-mmproj-offload` para entornos con poca VRAM.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Descripcion de imagenes en local: combinando este mmproj con el GGUF de texto de Qwen4-35B-A3B en llama.cpp, se puede pasar una imagen con `--image` y generar una descripcion en texto, reduciendo el consumo de memoria del codificador de vision respecto a las versiones BF16 o Q8_0 estandar.
- Analisis de documentos escaneados: el codificador procesa paginas escaneadas (72 tokens en la prueba del autor) y permite extraer descripciones o responder preguntas sobre el contenido; conviene validar la fidelidad en texto pequeno por la caida de similitud coseno observada (0,72285 en el token mas bajo).
- Clasificacion o filtrado de imagenes por caracteristicas: el pipeline de image-feature-extraction permite obtener vectores de 2.048 valores para busqueda por similitud o clustering de imagenes.
- Despliegue en equipos con VRAM limitada: con `--no-mmproj-offload` el codificador corre en CPU (717,16 MiB de buffers planificados en CPU con Flash Attention) y libera VRAM para el modelo de lenguaje.
- Integracion en pipelines de CI/CD o herramientas de linea de comandos: el uso con `llama-cli` y verificacion de checksum SHA256 permite automatizar pruebas de vision en entornos reproducibles.
- Prototipado de asistentes multimodales locales: sirve como componente de vision para experimentar con Qwen4-35B-A3B en estaciones de trabajo sin GPU de gran memoria, aceptando la perdida de precision de la cuantizacion Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de similitud coseno de los vectores de imagen frente al codificador BF16 de Unsloth:

| Imagen | Tokens | Coseno medio, Q8 ggml-org | Coseno medio, este Q8 | Coseno minimo, este Q8 |
|---|---:|---:|---:|---:|
| Pagina escaneada | 72 | 0,99593 | 0,99535 | 0,72285 |
| Gato | 126 | 0,99955 | 0,99946 | 0,98350 |
| Camara | 256 | 0,99882 | 0,99883 | 0,92144 |

El autor advierte que la prueba se ejecuto en CPU Linux x86-64 con la cabecera y vocabulario del modelo de texto, sin llegar a la generacion de texto, y que no establece precision de OCR, calidad de respuestas, rendimiento en video, velocidad ni compatibilidad con GPU.

## Requisitos de hardware

- Tamano del fichero mmproj Q8_0: 469,09 MiB (descarga); buffers planificados en CPU: 717,16 MiB con el limite por defecto de 2.116 tokens de imagen, Flash Attention activado y llama.cpp b13638.
- Comparativa de memoria: BF16 de Unsloth ocupa 861,00 MiB (1.109,08 MiB de buffers CPU); Q8_0 de ggml-org ocupa 585,74 MiB (833,82 MiB de buffers CPU).
- Requiere ademas memoria para el modelo de lenguaje Qwen4-35B-A3B y su contexto; el autor no detalla VRAM del modelo de texto.
- Opcion para poca VRAM: `--no-mmproj-offload` para ejecutar el codificador en CPU.
- Despliegue: llama.cpp (build b13638 o reciente) con `llama-cli` y el parametro `--mmproj`; tambien descarga con la CLI de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Fichero mmproj | Tamano | Buffers CPU planificados | Notas |
|---|---:|---:|---|
| Unsloth BF16 | 861,00 MiB | 1.109,08 MiB | Maxima fidelidad, mayor consumo |
| ggml-org Q8_0 | 585,74 MiB | 833,82 MiB | 27 matrices en F16 |
| Este Q8_0 (paulccg) | 469,09 MiB | 717,16 MiB | 110 matrices en Q8_0 con 48 canales extra |

No se dispone de comparativa con proyectores de otros modelos multimodales (por ejemplo, de familias distintas) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el GGUF de texto de Qwen4-35B-A3B no puede generar respuestas.
- La cuantizacion Q8_0 introduce diferencias en los vectores de imagen; el coseno minimo en la pagina escaneada fue 0,72285, por lo que se recomienda validar con ejemplos propios en tareas de texto pequeno o coordenadas precisas.
- Las pruebas del autor no cubren OCR, calidad de respuestas, video, velocidad ni GPU; no hay garantia de rendimiento en esos escenarios.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al depender del modelo de texto, hereda sus limitaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La conversion anade 48 canales con pesos a cero; es un cambio estructural del codificador de vision, aunque el autor verifica reproduccion byte a byte en BF16 antes de cuantizar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversion comunitaria sin validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF
- Descarga directa del GGUF: https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-Q8_0.gguf
- Calculadora de memoria Which GGUF?: https://huggingface.co/spaces/paulccg/which-gguf
- Codigo de conversion: https://github.com/paul-cch/which-gguf/tree/main/tools/vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BF16 GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Q8_0 de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Mediciones por imagen: https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF/resolve/main/benchmark.csv
- Aviso de cambios y atribucion: https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF/blob/main/NOTICE
- Licencia: https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Muestras de scikit-image: https://scikit-image.org/docs/stable/api/skimage.data.html
