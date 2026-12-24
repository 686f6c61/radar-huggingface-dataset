# Xylolabs/granite-docling-v2-2b-MLX-6bit

## Resumen

Granite Docling V2 2B es un modelo de visión-lenguaje compacto de IBM (equipo Docling) que convierte la imagen de una página en DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido. En una sola generación produce encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas en LaTeX, código, imágenes con sus pies y el texto impreso dentro de ellas, además de cabeceras y pies de página. El resultado se puede exportar a Markdown, HTML o JSON mediante `docling-core`.

Sucede a SmolDocling y Granite-Docling 258M, y mejora de forma sustancial la fidelidad de la extracción: según la documentación del proyecto, alcanza un 95,8 % de precisión de contenido (1 − NED agregado sobre 20.502 páginas de diez benchmarks), frente a un 23,3 % de distancia de edición en Granite-Docling 258M, que baja hasta el 4,2 %.

La ficha que nos ocupa es la cuantización de 6 bits en formato MLX publicada por Xylolabs, pensada para ejecutar el modelo en Apple Silicon. Mantiene el codificador visual y los conectores en BF16 y reduce los pesos a unos 2,35 GB, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (image-text-to-text), base `granite_docling`; codificador visual y conectores en BF16 |
| Parametros totales | No disponible (el repositorio indica recuento de parametros sin verificar; el modelo base se denomina 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en MLX (variantes 4-bit y 8-bit publicadas por el mismo autor) |
| Idiomas soportados | No disponibles en la ficha; la documentacion del modelo base cita un soporte multilingue mucho mayor que Granite-Docling 258M, en especial chino, japones, coreano, hindi, ruso y arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX quantized), tamano del repo 2,4 GB |
| Libreria | mlx, mlx-vlm |
| Pipeline | image-text-to-text |
| Tamano de pesos (6 bits) | 2,35 GB |

## Arquitectura y entrenamiento

Granite Docling V2 2B es un modelo de visión-lenguaje que combina un codificador visual con un modelo de lenguaje generativo y emite directamente una representacion estructurada de la pagina en DocLang. Cada elemento de la salida incluye su tipo y su caja envolvente (bounding box), las tablas conservan la estructura completa de celdas y el modelo marca subindices, superindices y matematicas en linea dentro del texto. Existe un prompt especifico (`[<detailed>]`) para anadir descripciones a las imagenes.

La documentacion del proyecto menciona decodificacion especulativa MTP para acelerar la inferencia: alrededor de 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP, y unas 7 sin ella. No se han publicado en la informacion disponible datos concretos sobre el numero de tokens de entrenamiento, la composicion del conjunto de datos ni el uso de RLHF o DPO.

La cuantizacion MLX de 6 bits reduce los pesos del modelo base a 2,35 GB manteniendo el codificador visual y los conectores en BF16. El autor publica metricas de divergencia KL frente a BF16 (medidas en NVIDIA DGX Spark/GB10 y H200) que se recogen en la seccion de benchmarks.

## Capacidades

- Conversion de paginas a DocLang con tipos de elemento, posiciones, cajas envolventes y orden de lectura.
- Extraccion de encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas en LaTeX, codigo y cabeceras y pies de pagina.
- Descripcion de imagenes: tipo, pie de imagen y texto impreso en su interior; el prompt `[<detailed>]` anade descripcion detallada.
- Generacion selectiva: se puede pedir solo tablas, solo formulas o texto con cajas, y el modelo no decodifica nada mas.
- Exportacion de la salida a Markdown, HTML o JSON con `docling-core`.
- Soporte multilingue reforzado frente a Granite-Docling 258M, especialmente en chino, japones, coreano, hindi, ruso, arabe y paginas mixtas chino-ingles.
- Reconocimiento de texto manuscrito, mejorado respecto al 258M aunque menos preciso que el texto impreso.
- Ejecucion en Hugging Face Transformers, vLLM y MLX.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivo: cada pagina escaneada se convierte en DocLang y se exporta a Markdown o JSON para indexar buscadores documentales; el modelo procesa unas 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa.
- Extraccion de tablas financieras o tecnicas: el modelo conserva celdas combinadas y de cabecera, de modo que los informes anuales o fichas tecnicas se pueden volcar a JSON estructurado sin postprocesado de tablas.
- Conversion de articulos cientificos: formulas LaTeX, subindices y superindices se marcan en linea, lo que permite migrar PDF academicos a Markdown con matematicas intactas.
- Pipeline de RAG documental: pedir solo el texto con cajas o solo las tablas reduce la latencia y el coste, y las cajas permiten enlazar cada fragmento con su posicion en la pagina original.
- Procesado de formularios y notas manuscritas: el modelo lee texto impreso y manuscrito, util en documentos administrativos digitalizados donde la precision de impreso sigue siendo superior.
- Ejecucion local en Apple Silicon: la variante MLX 6-bit ocupa 2,35 GB y se ejecuta con `mlx-vlm` en un Mac, lo que permite extraer paginas sin enviar documentos a un servicio externo.
- Catalogacion de material editorial: el prompt `[<detailed>]` describe cada imagen y su pie, lo que sirve para generar metadatos de ilustraciones en libros o revistas.

## Benchmarks y rendimiento

No se han publicado en la ficha del autor resultados de MMLU, HumanEval o GSM8K; el autor publica, en cambio, divergencia KL frente a BF16 y coincidencia Top-1, ademas de la metrica de DocLang generada:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,91 GB | 0,333407 | 0,327831 | 0,274151 | 0,311796 | 71,94 % | 70/70 |
| Xylolabs MLX 6-bit | 2,35 GB | 0,029347 | 0,067993 | 0,067129 | 0,054823 | 90,68 % | 70/70 |
| Xylolabs MLX 8-bit | 2,78 GB | 0,011059 | 0,008086 | 0,001505 | 0,006883 | 97,28 % | 70/70 |

Estas cifras se midieron contra BF16 en NVIDIA DGX Spark (GB10; PyTorch 2.14.0+cu130, transformers 5.27.0) sobre WikiText-2 (80 fragmentos), texto de chat en la plantilla de Granite y texto reservado; el prompt de pagina DocLang se ejecuto en NVIDIA H200. El autor indica que el 2026-12-22 se recalcularon las filas con 80 fragmentos de WikiText-2 en lugar de 40.

Del modelo base, la documentacion del proyecto cita un 95,8 % de contenido (1 − NED agregado sobre 20.502 paginas de diez benchmarks) y unas 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP (unas 7 sin ella).

## Requisitos de hardware

- VRAM/peso para la variante MLX 6-bit: 2,35 GB de pesos, con codificador visual y conectores en BF16; el repositorio completo ocupa 2,4 GB.
- La variante 8-bit ocupa 2,78 GB y la 4-bit 1,91 GB, por lo que las tres caben con holgura en GPU de consumo (RTX 4090, RTX 3090, Apple Silicon con memoria unificada).
- Entorno de referencia del autor: NVIDIA DGX Spark (GB10) para la medicion de KL y NVIDIA H200 para el prompt DocLang.
- Opciones de despliegue: `mlx-vlm` en Apple Silicon (variante MLX); Hugging Face Transformers y vLLM para el modelo base en NVIDIA.
- Rendimiento del modelo base: unas 10 paginas/s en una H100 con vLLM y decodificacion especulativa MTP, y unas 7 paginas/s sin ella; no se ha publicado el rendimiento de la variante MLX 6-bit.
- Ejecucion local: `python -m mlx_vlm.generate --model Xylolabs/granite-docling-v2-2b-MLX-6bit --image page.png --prompt "<doclang>" --max-tokens 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B (modelo base) | No disponible (denominado 2B) | No disponible | 95,8 % contenido (1 − NED) sobre 20.502 paginas | Apache-2.0 | Hugging Face, Transformers, vLLM, MLX |
| Granite-Docling 258M | 258M | No disponible | 23,3 % de distancia de edicion en el benchmark citado | No disponible | Hugging Face |
| SmolDocling-256M-preview | 256M | No disponible | Predecesor de la familia; sin cifras en la informacion disponible | No disponible | Hugging Face |
| Granite Docling V2 500M | 500M | No disponible | 94,0 % a unas 18,5 paginas/s en H100; edicion Flash a unas 24 paginas/s | No disponible | Hugging Face |
| Xylolabs MLX 6-bit (esta ficha) | No disponible | No disponible | 90,68 % Top-1 frente a BF16; 0,054823 de KL media | Apache-2.0 | Hugging Face, mlx-vlm |

El modelo base se presenta, segun la documentacion del proyecto, como el sistema mas preciso frente a alternativas como dots.mocr, MinerU 2.5 Pro, Chandra y Nemotron 3.5 Parse para la tarea de analisis de documentos; no se dispone de resultados detallados de esas comparaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce una divergencia medible frente a BF16: 0,054823 de KL media y 90,68 % de acuerdo Top-1, frente al 0,006883 y 97,28 % de la variante de 8 bits. Para tareas con tolerancia baja al error conviene evaluar la de 8 bits.
- La variante 4-bit del mismo autor baja a un 71,94 % de Top-1 y una KL media de 0,311796, por lo que no es equivalente al modelo original para extraccion precisa.
- El reconocimiento de texto manuscrito mejora respecto a Granite-Docling 258M, pero el texto impreso sigue siendo mas preciso.
- La generacion es autoregresiva y puede alucinar contenido en paginas de baja calidad, con degradados, sellos o escaneos deficientes; no hay datos publicados de tasa de alucinacion en la informacion disponible.
- La licencia Apache-2.0 del modelo base y de esta cuantizacion permite uso comercial; debe conservarse el aviso de licencia y consultar `NOTICE` para la revision de origen y las modificaciones.
- El recuento de parametros del repositorio esta marcado como no verificado y no debe usarse para inferir tamano de pesos o VRAM.
- La longitud de contexto no esta publicada; el ejemplo del autor limita a 1024 tokens de generacion por pagina.
- Esta variante esta pensada para MLX y Apple Silicon; para servir en produccion sobre NVIDIA conviene usar el modelo base en Transformers o vLLM.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1188de9c73d1944d15bbd03ea8691fffe9d1ac09
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Referencia adicional: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling (repositorio): https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- BENCHMARKS.md y accuracy-by-size.csv: referenciados desde la model card del repositorio
