# Xylolabs/granite-docling-v2-2b-MLX-8bit

## Resumen

Granite Docling V2 2B es un modelo de vision-lenguaje de IBM (equipo Docling) que convierte la imagen de una pagina en **DocLang**, un lenguaje de marcado que registra el tipo, la posicion y el orden de lectura de cada elemento junto con su contenido. De una sola generacion se obtienen titulos, parrafos, listas, tablas con celdas combinadas y cabeceras, formulas en LaTeX, codigo, imagenes con su pie y el texto impreso dentro de ellas, ademas de cabeceras y pies de pagina. El resultado puede exportarse a Markdown, HTML o JSON con `docling-core`.

La ficha que nos ocupa, `Xylolabs/granite-docling-v2-2b-MLX-8bit`, es una cuantizacion de 8 bits en formato MLX del modelo base `ibm-granite/granite-docling-v2-2b`, con el codificador visual y los conectores mantenidos en BF16. Los pesos ocupan 2,78 GB (el repositorio completo, 2,8 GB) y se distribuyen bajo licencia Apache-2.0. Su relevancia radica en que permite ejecutar un parser de documentos de alta precision en hardware Apple Silicon mediante `mlx-vlm`, manteniendo un 97,28 % de acuerdo top-1 con el modelo BF16 de referencia y una divergencia KL media de 0,006883.

Segun la model card del original, el modelo alcanza un 95,8 % de contenido (1 − NED) en 20.502 paginas de diez benchmarks, y procesa unas 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de vision-lenguaje conversacional; licencia y base indican familia Granite, sin detalle arquitectonico en la informacion disponible) |
| Parametros totales | 2B (segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en MLX (codificador visual y conectores en BF16); la familia Xylolabs ofrece tambien 4 bits (1,91 GB) y 6 bits (2,35 GB) |
| Idiomas soportados | No disponibles en la ficha; la model card del modelo base menciona mejora notable en chino, japones, coreano, hindi, ruso y arabe, ademas de paginas mixtas chino-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`; repo de 2,8 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones ni datos de entrenamiento, como numero de tokens o uso de RLHF/DPO). Si se documenta que es un modelo de vision-lenguaje compacto con codificador visual y conectores, que estos ultimos se conservan en BF16 en esta cuantizacion mientras los pesos del modelo de lenguaje se cuantizan a 8 bits.

La innovacion tecnica clave es el uso de **DocLang** como formato de salida estructurada: cada elemento incluye tipo y caja delimitadora, las tablas conservan la estructura completa de celdas y las formulas, subindices y superindices se marcan dentro del texto. El modelo admite prompts selectivos (por ejemplo, pedir solo tablas o solo formulas) y el prompt de descripcion detallada para imagenes, de modo que el modelo no decodifica elementos no solicitados. El original soporta decodificacion especulativa MTP para acelerar la inferencia.

## Capacidades

- Generacion de texto estructurado en DocLang a partir de imagenes de paginas, con exportacion a Markdown, HTML y JSON mediante `docling-core`.
- Reconocimiento de diseños y orden de lectura: titulos, parrafos, listas, cabeceras y pies de pagina con cajas delimitadoras.
- Extraccion de tablas con celdas combinadas y de cabecera.
- Reconocimiento de formulas LaTeX y marcado de matematicas en linea, subindices y superindices.
- Lectura de imagenes: tipo, pie y texto impreso dentro de la imagen; descripcion adicional con el prompt de detalle detallado.
- Reconocimiento de escritura manuscrita (notas y formularios), aunque con menor precision que el texto impreso segun la model card.
- Prompts selectivos para decodificar solo tablas, solo formulas o texto con cajas.
- Capacidades multilingues mejoradas respecto a Granite-Docling 258M en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas chino-ingles.
- Soporte de entrada imagen-texto a texto con interfaz conversacional (`pipeline_tag: image-text-to-text`).
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos corporativos: el modelo convierte cada pagina escaneada en DocLang y permite exportar a Markdown o JSON para indexar contratos, informes y actas; es adecuado por su tratamiento conjunto de tablas, formulas y orden de lectura.
- Extraccion de tablas financieras: el prompt selectivo de tablas evita decodificar el resto del contenido y preserva celdas combinadas y cabeceras, lo que reduce el coste frente a un pipeline de OCR mas modelo de texto.
- Conversion de articulos cientificos a Markdown: reconoce formulas LaTeX, subindices, figuras con pies y referencias, facilitando la ingesta en un corpus de investigacion.
- Procesamiento local en Mac con Apple Silicon: esta variante MLX de 8 bits (2,78 GB) se ejecuta con `mlx-vlm` sin GPU NVIDIA, adecuada para prototipos, pruebas de concepto y entornos de escritorio con requisitos de privacidad.
- Gestion de formularios manuscritos: la mejora en lectura de notas y formularios frente a Granite-Docling 258M permite extraer campos rellenados a mano, aunque requerira revision humana en campos criticos.
- Alto rendimiento en servidores: con vLLM en una H100 el modelo original procesa unas 10 paginas por segundo (7 sin decodificacion especulativa), suficiente para lotes grandes de digitalizacion.
- Analisis de documentos multilingues: paginas mixtas chino-ingles y documentos en arabe, hindi, ruso o coreano son un caso donde la model card del original reporta mejoras claras frente a la generacion anterior.

## Benchmarks y rendimiento

La cuantizacion MLX 8-bit se evaluo frente al modelo BF16 en WikiText-2, en chat con la plantilla de chat de granite y en texto reservado; el prompt DocLang de pagina se ejecuto en una NVIDIA H200. La medicion de divergencia se hizo en una NVIDIA DGX Spark (GB10), PyTorch 2.14.0+cu130 y transformers 5.27.0. Se comparan las tres cuantizaciones de Xylolabs:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (menos de 4,5 bpw) | 1,91 GB | 0,333407 | 0,327831 | 0,274151 | 0,311796 | 71,94 % | 70/70 |
| MLX 6-bit | 2,35 GB | 0,029347 | 0,067993 | 0,067129 | 0,054823 | 90,68 % | 70/70 |
| **MLX 8-bit** | 2,78 GB | 0,011059 | 0,008086 | 0,001505 | 0,006883 | 97,28 % | 70/70 |

El modelo base original reporta en su model card un 95,8 % de contenido (1 − NED) agrupado sobre 20.502 paginas de diez benchmarks, frente a un 23,3 % de distancia de edicion de Granite-Docling 258M que baja al 4,2 %. Para la cuantizacion 8-bit en concreto no se han publicado resultados en esos benchmarks de documentos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del repositorio ocupan 2,8 GB; con estados intermedios y cache, se recomienda al menos 4 GB de memoria unificada o VRAM.
- GPU recomendadas: el modelo original se evaluo en NVIDIA H100 (unas 10 paginas por segundo con vLLM y decodificacion especulativa MTP, unas 7 sin ella), NVIDIA H200 (prompt DocLang) y NVIDIA DGX Spark (GB10); esta variante MLX esta pensada para Apple Silicon.
- Compatibilidad con GPU de consumo: cabe en GPU de consumo por tamano, pero esta build utiliza MLX, por lo que en la practica requiere hardware Apple Silicon; para GPUs NVIDIA o AMD habria que usar el modelo base en otros formatos.
- Opciones de despliegue: `mlx-vlm` (requiere soporte `granite_docling`), Transformers, vLLM; para el modelo base tambien se mencionan formatos y ejecucion general en el ecosistema Docling.
- Latencia y rendimiento: no se publican cifras de latencia ni throughput para la build MLX 8-bit; en el cambio de fecha 2026-12-22 la model card indica que se volvieron a puntuar 80 fragmentos de WikiText-2 (antes 40) y texto de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-docling-v2-2b MLX 8-bit (esta ficha) | 2B | No disponible | KL media 0,006883 y 97,28 % top-1 frente a BF16 | Apache-2.0 | Hugging Face, libreria mlx |
| Xylolabs granite-docling-v2-2b MLX 6-bit | 2B | No disponible | KL media 0,054823 y 90,68 % top-1 | Apache-2.0 | Hugging Face, libreria mlx |
| Xylolabs granite-docling-v2-2b MLX 4-bit | 2B | No disponible | KL media 0,311796 y 71,94 % top-1 | Apache-2.0 | Hugging Face, libreria mlx |
| ibm-granite/granite-docling-v2-2b (BF16) | 2B | No disponible | Referencia sin cuantizar; 95,8 % de contenido 1 − NED en 20.502 paginas | Apache-2.0 | Hugging Face |
| Granite Docling V2 500M | 500M | No disponible | 94,0 % de contenido y unas 18,5 paginas por segundo en H100 | No disponible en la informacion proporcionada | Hugging Face (modelo hermano) |
| Granite Docling 258M | 258M | No disponible | 23,3 % de distancia de edicion (frente al 4,2 % del 2B) | No disponible en la informacion proporcionada | Hugging Face |

La model card del original menciona como sistemas comparados a dots.mocr, MinerU 2.5 Pro, Chandra y Nemotron 3.5 Parse, sin resultados numericos completos en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion en paginas de baja calidad o con elementos poco legibles; el formato estructurado reduce ambiguedad, pero no la elimina.
- La lectura de texto manuscrito es menos precisa que la de texto impreso, segun la model card del original.
- La cuantizacion a 8 bits introduce divergencia respecto a BF16 (KL media 0,006883), pequena pero no nula; en aplicaciones sensibles conviene validar la salida.
- Los pesos cuantizados son especificos de MLX, por lo que no se ejecutan directamente en vLLM ni en otras pilas sin reconvertir al modelo base.
- La informacion no especifica la longitud de contexto ni los idiomas soportados en la ficha; la cobertura multilingue documentada proviene de la model card del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el fichero NOTICE del repositorio para conocer la revision de origen y las modificaciones aplicadas.
- El recuento de parametros del ID no esta verificado e incluye "2b" en el nombre, sin detalle del reparto entre codificador visual y modelo de lenguaje.
- Las mediciones de precision de la model card se realizaron en hardware NVIDIA (DGX Spark GB10 y H200); no se aportan cifras equivalentes sobre Apple Silicon.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b (revision `1188de9c73d1944d15bbd03ea8691fffe9d1ac09`)
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Modelo hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Modelos previos: https://huggingface.co/docling-project/SmolDocling-256M-preview y https://huggingface.co/ibm-granite/granite-docling-258M
- `docling-core`: https://github.com/docling-project/docling-core
- Referencia adicional citada en los tags: https://arxiv.org/abs/2305.03393
