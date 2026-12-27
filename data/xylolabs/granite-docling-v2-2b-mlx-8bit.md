# Xylolabs/granite-docling-v2-2b-MLX-8bit

## Resumen

Granite Docling V2 2B MLX 8-bit es una cuantizacion en 8 bits, en formato MLX, del modelo vision-lenguaje ibm-granite/granite-docling-v2-2b, publicada por Xylolabs el 20 de diciembre de 2026. El modelo original lo desarrolla el equipo Docling de IBM y convierte la imagen de una pagina en DocLang, un lenguaje de marcado que anota cada elemento con su tipo, posicion y orden de lectura junto con su contenido. Los pesos cuantizados ocupan 2,78 GB y el codificador visual y los conectores se mantienen en BF16.

El modelo resuelve el problema de la conversion fiel de documentos a formatos estructurados: una sola generacion devuelve encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas en LaTeX, codigo, imagenes con sus leyendas y el texto impreso en ellas, y cabeceras y pies de pagina, exportable a Markdown, HTML o JSON mediante docling-core. Es relevante porque, segun la model card, alcanza un 95,8 % de exactitud de contenido (1 − NED agrupado sobre 20 502 paginas de diez benchmarks), por delante de sistemas de mas del doble de tamano, y ejecuta en MLX, lo que permite inferencia local en hardware de Apple.

La cuantizacion reducida a 8 bits con 2,78 GB de pesos facilita el despliegue en equipos con memoria limitada, con una perdida medida frente a BF16 muy reducida (KL medio de 0,006883 y 97,28 % de acuerdo top-1). La arquitectura es de tipo vision-lenguaje para image-text-to-text; el numero de parametros a partir del nombre del identificador es de 2 billion, aunque el recuento no esta verificado en la ficha original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje (image-text-to-text) basada en granite_docling, con codificador visual y conectores en BF16 |
| Parametros totales | 2 billion segun el identificador del modelo; recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (los pesos se cuantizan; codificador visual y conectores en BF16) |
| Idiomas soportados | no disponibles en la ficha; la model card menciona mejoras en chino, japones, coreano, hindi, ruso y arabe, y paginas mixtas chino-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 2,8 GB (pesos declarados de 2,78 GB) |
| Libreria | mlx |
| Modelo base | ibm-granite/granite-docling-v2-2b (revision 1188de9c73d1944d15bbd03ea8691fffe9d1ac09) |
| Pipeline | image-text-to-text |
| Descargas / likes | 111 / 0 |

## Arquitectura y entrenamiento

El modelo base Granite Docling V2 2B es un modelo vision-lenguaje compacto que sigue a SmolDocling y Granite-Docling 258M. La cuantizacion de Xylolabs mantiene el codificador visual y los conectores en BF16 y cuantiza a 8 bits la parte de lenguaje en formato MLX, con un tamano de pesos de 2,78 GB. No se dispone de detalles del entrenamiento en la informacion proporcionada: numero de tokens, composicion del dataset, uso de RLHF o DPO y datos concretos de arquitectura interna no se indican en la model card. La ficha cita el informe tecnico arXiv:2611.37727 y el articulo arXiv:2305.03393.

La innovacion principal del modelo es la generacion de DocLang, que integra estructura y contenido en una unica salida: cada elemento lleva su tipo, su caja delimitadora y su orden de lectura. Segun la model card, el modelo acepta prompts selectivos para generar solo lo necesario (tablas, formulas o texto con cajas) y decodifica unicamente esa parte. El modelo base admite decodificacion especulativa MTP en vLLM, lo que permite, segun la model card, unas 10 paginas por segundo en una H100 frente a unas 7 sin ella. La cuantizacion MLX 8-bit se evaluo frente a BF16 en NVIDIA DGX Spark (GB10) con PyTorch 2.14.0+cu130 y transformers 5.27.0; el prompt de pagina DocLang se ejecuto en una NVIDIA H200.

## Capacidades

- Extraccion de estructura de documentos a partir de imagenes de pagina: encabezados, parrafos, listas, tablas, formulas en LaTeX, codigo, imagenes y cabeceras/pies de pagina en DocLang.
- Tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera.
- Formulas matematicas, matematicas en linea y superindices/subindices marcados dentro del texto.
- Descripcion de imagenes: tipo, leyenda y texto impreso en cada imagen; el prompt [<detailed>] anade una descripcion.
- Prompts selectivos para producir solo tablas, solo formulas o solo texto con cajas delimitadoras.
- Capacidad multilingue mejorada frente a Granite-Docling 258M en chino, japones, coreano, hindi, ruso y arabe, y paginas mixtas chino-ingles.
- Lectura de texto manuscrito y formularios, con mejor rendimiento que Granite-Docling 258M.
- Conversacional en el pipeline image-text-to-text, con plantilla de chat granite.
- No se documenta tool calling, function calling, agentes ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos documentales: convertir lotes de paginas escaneadas en Markdown, HTML o JSON mediante docling-core, conservando posiciones y orden de lectura, con la ventaja de ejecutarse en local con MLX sobre hardware Apple.
- Extraccion de datos de facturas y formularios: obtener tablas y campos estructurados de documentos escaneados, incluido manuscrito, con la informacion de celdas combinadas y cabeceras que el modelo conserva.
- Publicacion de documentacion tecnica: transformar paginas con formulas LaTeX y bloques de codigo en contenido estructurado para wikis o documentacion web, usando DocLang y su exportacion a HTML o Markdown.
- Procesamiento de articulos cientificos: extraer titulos, secciones, formulas y tablas de paginas de articulos academicos manteniendo el orden de lectura y las cajas delimitadoras.
- Preservacion de archivos multilingues: procesar colecciones que mezclan ingles con chino, japones, coreano, hindi, ruso o arabe, aprovechando las mejoras documentadas en esos idiomas.
- Indexacion para RAG: convertir documentos escaneados en texto estructurado con metadatos de posicion y tipo de elemento, de modo que un sistema de busqueda o de recuperacion pueda citar secciones y tablas concretas.
- Analisis de informes financieros: extraer tablas con cabeceras y celdas combinadas de estados financieros y exportarlos a JSON para su posterior carga en bases de datos.

## Benchmarks y rendimiento

La model card del modelo base recoge un 95,8 % de exactitud de contenido (1 − NED agrupado) sobre 20 502 paginas de diez benchmarks, y una distancia de edicion del 4,2 % frente al 23,3 % de Granite-Docling 258M. Tambien indica unas 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP, y unas 7 sin ella, con la edicion Flash en torno a 12 paginas por segundo y la variante de 500M en el 94,0 % a unas 18,5 paginas por segundo.

La evaluacion de la cuantizacion de Xylolabs frente a BF16 es la siguiente:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | DocLang tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,91 GB | 0,333407 | 0,327831 | 0,274151 | 0,311796 | 71,94 % | 70/70 |
| Xylolabs MLX 6-bit | 2,35 GB | 0,029347 | 0,067993 | 0,067129 | 0,054823 | 90,68 % | 70/70 |
| Xylolabs MLX 8-bit | 2,78 GB | 0,011059 | 0,008086 | 0,001505 | 0,006883 | 97,28 % | 70/70 |

No hay en la informacion proporcionada otros resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; los pesos ocupan 2,78 GB en 8 bits y el codificador visual y los conectores se mantienen en BF16, por lo que la memoria total excede el tamano de los pesos.
- GPU recomendadas: el modelo cuantizado esta pensado para MLX, es decir, para silicio de Apple; el modelo base se ejecuta en H100 y H200 (rendimiento medido en la model card) y la evaluacion de la cuantizacion se hizo en NVIDIA DGX Spark (GB10). GPU NVIDIA concretas como A100 o RTX 4090 no se mencionan.
- Si cabe en GPU de consumo: el tamano de pesos de 2,78 GB es compatible con equipos de memoria modesta en el ecosistema Apple; no hay confirmacion para GPU de consumo NVIDIA en la informacion disponible.
- Opciones de despliegue: MLX con mlx-vlm (comando python -m mlx_vlm.generate con --image y prompt <doclang>); el modelo base soporta Transformers, vLLM y MLX.
- Latencia y throughput: no disponibles para esta cuantizacion MLX; para el modelo base en H100 con vLLM, la model card indica unas 10 paginas por segundo con decodificacion especulativa MTP y unas 7 sin ella.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-docling-v2-2b MLX 8-bit | 2B (identificador, no verificado) | no disponible | Mean KL 0,006883, Top-1 97,28 % frente a BF16 | Apache-2.0 | MLX safetensors, 2,78 GB, en Hugging Face |
| Xylolabs granite-docling-v2-2b MLX 6-bit | 2B (identificador, no verificado) | no disponible | Mean KL 0,054823, Top-1 90,68 % | Apache-2.0 | MLX safetensors, 2,35 GB |
| Xylolabs granite-docling-v2-2b MLX 4-bit | 2B (identificador, no verificado) | no disponible | Mean KL 0,311796, Top-1 71,94 % | Apache-2.0 | MLX safetensors, 1,91 GB |
| ibm-granite/granite-docling-v2-2b (BF16) | 2B (identificador, no verificado) | no disponible | referenciado como BF16 de referencia | Apache-2.0 | Transformers, vLLM, MLX |
| Granite-Docling 258M | no disponible | no disponible | 1 − NED del 23,3 % de distancia de edicion (frente al 4,2 % de V2 2B) | no disponible | disponible en Hugging Face |
| Granite Docling V2 500M | no disponible | no disponible | 94,0 % a unas 18,5 paginas por segundo | no disponible | disponible en Hugging Face |

## Limitaciones y advertencias

- Los datos de licencia (Apache-2.0) coinciden con el modelo base; la model card remite a los ficheros LICENSE y NOTICE para la revision de origen y las modificaciones.
- El modelo cuantizado puede degradar la exactitud frente a BF16; la propia model card muestra que la perdida crece significativamente en 6 bits y 4 bits, por lo que la variante de 8 bits es la mas fiel al original.
- La lectura de texto manuscrito es mejor que en Granite-Docling 258M, pero la model card advierte de que el texto impreso sigue siendo mas preciso.
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir del identificador del modelo.
- No se documentan sesgos conocidos ni riesgo de alucinacion en la informacion proporcionada; al tratarse de un modelo de extraccion de documentos, los errores de transcripcion y de estructura son posibles y no se cuantifican en la ficha.
- La longitud de contexto y la lista de idiomas soportados no estan publicadas en la ficha; la model card del modelo base solo menciona mejoras en varios idiomas.
- La cuantizacion esta orientada a MLX; su uso en otros runtimes, como vLLM o Transformers, no se garantiza en la informacion disponible.
- Para el uso con mlx-vlm se requiere una version de mlx-vlm con soporte de granite_docling.

## Enlaces

- Hugging Face (cuantizacion MLX 8-bit): https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Revision del modelo base citada: https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1188de9c73d1944d15bbd03ea8691fffe9d1ac09
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Segundo articulo citado: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Modelo hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
