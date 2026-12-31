# Xylolabs/granite-vision-5.0-4b-MLX-4bit

## Resumen

Granite Vision 5.0 4B MLX 4-bit es una cuantizacion en 4 bits para el framework MLX de Apple del modelo IBM Granite Vision 5.0 4B, un modelo de vision-lenguaje (VLM) compacto orientado a la comprension de documentos visuales. Lo publica Xylolabs, que mantiene el repositorio y las guias de ejecucion, y deriva del modelo base `ibm-granite/granite-vision-5.0-4b` bajo licencia Apache-2.0.

El modelo resuelve la extraccion de datos estructurados a partir de elementos visuales complejos: graficos convertidos a CSV o resumenes, tablas complejas volcadas a HTML u OTSL, campos de formularios y facturas guiados por un esquema JSON, y descripcion de imagenes y diagramas. Esta disenado para complementar convertidores como Docling: el convertidor interpreta la pagina y el VLM enriquece el resultado extrayendo y resumiendo los elementos visuales.

La relevancia de esta variante concreta es de despliegue: reduce el peso a 3,5 GB manteniendo el codificador de vision y los proyectores en BF16, lo que permite ejecutar un VLM de 4B en hardware Apple Silicon con `mlx-vlm`, con una perdida medida frente a BF16 (KL medio de 0,037 en WikiText-2 y 90,84 % de coincidencia top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM); misma arquitectura que Granite Vision 4.1 4B, con codificador de vision, proyectores y modelo de lenguaje tipo transformer |
| Parametros totales | 4B nominales segun el nombre del modelo; recuento exacto no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en el modelo de lenguaje con embeddings y cabeza de salida en 8 bits; codificador de vision y proyectores en BF16 (existen variantes 6-bit y 8-bit en el mismo repositorio de autor) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`), tamano de repositorio 3,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Granite Vision 4.1 4B, reutilizada sin cambios en Granite Vision 5.0 4B segun la model card, con compatibilidad de prompts con la serie anterior salvo por la retirada de la salida de tablas en JSON (`<tables_json>`), sustituida por HTML (`<tables_html>`) y OTSL (`<tables_otsl>`). Esta cuantizacion concreta mantiene el codificador de vision y los proyectores en BF16 y cuantiza a 4 bits el modelo de lenguaje, con embeddings y cabeza de salida en 8 bits.

En la serie 5.0 de IBM se indica una etapa nueva de post-entrenamiento con GRPO y recompensas especificas por tarea, junto con datos de entrenamiento reelaborados, que mejoran la precision en extraccion de graficos y pares clave-valor. Se anaden como novedades la extraccion de graficos multipanel y el soporte multilingue de graficos en 12 idiomas y de tablas en chino y japones. El numero de tokens de entrenamiento, la composicion del dataset y el detalle de las fases de ajuste (RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Extraccion de datos de graficos: conversion a CSV mediante `<chart2csv>`, generacion de resumenes con `<chart2summary>` y generacion de codigo Python que recrea el grafico. Funciona con figuras multipanel extrayendo datos por panel y resumiendo el conjunto.
- Conversion de tablas complejas recortadas, incluidas celdas combinadas y maquetaciones complejas, a HTML u OTSL.
- Extraccion de pares clave-valor y campos de formularios, facturas y recibos guiados por un esquema JSON.
- Descripcion y resumen de imagenes, diagramas y fotografias, con soporte de preguntas simples sobre imagenes de documentos.
- Extraccion de elementos de interfaz de usuario desde capturas de pantalla de aplicaciones web y de escritorio: caja delimitadora, clase y texto.
- Soporte multilingue: graficos en 12 idiomas y tablas en chino y japones.
- Entrada de imagen y texto con salida de texto (`image-text-to-text`), en modo conversacional.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de informes financieros: el modelo recibe graficos de barras o lineas y los convierte a CSV con `<chart2csv>`, de modo que los datos quedan disponibles para analisis posterior sin transcripcion manual.
- Generacion de resumenes ejecutivos de figuras: con `<chart2summary>`, se obtiene un texto breve que describe tendencias y valores de un grafico, util en pipelines de informes automaticos.
- Recreacion reproducible de graficos: la generacion de codigo Python que reconstruye el grafico permite auditar visualizaciones o rehacerlas con los estilos propios de la organizacion.
- Extraccion de tablas de PDF escaneados: las tablas recortadas con celdas combinadas se vuelcan a HTML u OTSL, formatos que se integran directamente en pipelines de extraccion y en motores de busqueda documental.
- Procesamiento de facturas y recibos: a partir de un esquema JSON, el modelo devuelve los campos definidos (importes, fechas, emisor) y alimenta sistemas de contabilidad o ERP.
- Enriquecimiento de pipelines Docling: Docling parsea la pagina y el VLM extrae y resume los elementos visuales que el convertidor no interpreta, con compatibilidad de prompts respecto a Granite Vision 4.1 4B.
- Automatizacion de pruebas de interfaz: extraer caja delimitadora, clase y texto de capturas de aplicaciones web o de escritorio permite construir localizadores y validar estados de interfaz.
- Atencion al cliente con documentos adjuntos: al soportar 12 idiomas y preguntas simples sobre imagenes de documentos, el modelo puede responder consultas sobre una captura o una figura enviada por el usuario.
- Despliegue local en macOS: al ser pesos MLX de 3,5 GB, se puede ejecutar en un portatil Apple Silicon para prototipar tareas de extraccion documental sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente al modelo en BF16 (divergencia KL media y coincidencia top-1 del modelo de lenguaje en WikiText-2, chat y texto reservado):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,50 GB | 0,036985 | 90,84 % | 0,037632 | 93,30 % | 0,033137 | 90,52 % |
| Xylolabs MLX 6-bit | 4,29 GB | 0,005763 | 96,63 % | 0,004199 | 97,52 % | 0,003533 | 97,01 % |
| Xylolabs MLX 8-bit | 5,08 GB | 0,002268 | 97,83 % | 0,001563 | 98,55 % | 0,001554 | 97,90 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, DocVQA u otros) en la informacion disponible. La comparativa de precision en extraccion de graficos, tablas y pares clave-valor frente a la version 4.1 se menciona de forma cualitativa en la model card del modelo base, sin cifras.

## Requisitos de hardware

- Peso del repositorio: 3,5 GB, por lo que el modelo cabe holgadamente en memoria unificada de equipos Apple Silicon; la VRAM efectiva depende del runtime, de la resolucion de la imagen de entrada y de la longitud del contexto generado, y no esta cuantificada en la informacion disponible.
- Hardware objetivo: Apple Silicon con MLX (series M1 a M4 y equivalentes). No es un formato pensado para GPU NVIDIA; para CUDA habria que usar los pesos originales de `ibm-granite/granite-vision-5.0-4b` o convertirlos.
- Cabe en GPU de consumo: si, en el ecosistema Apple; en GPU NVIDIA consumer no aplica este formato concreto.
- Opciones de despliegue: `mlx-vlm` (>=0.8.6) mediante `python -m mlx_vlm.generate`; vLLM, llama.cpp, Ollama y TGI no estan soportados para este repositorio segun la informacion disponible.
- Latencia y throughput: no disponible. El autor recomienda `--max-tokens 512 --temperature 0` en el ejemplo de inicio rapido, sin publicar medidas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-vision-5.0-4b-MLX-4bit | 4B nominales | no disponible | MLX, safetensors, 3,50 GB | Apache-2.0 | Cuantizacion 4-bit; 90,84 % top-1 frente a BF16 en WikiText-2 |
| Xylolabs granite-vision-5.0-4b-MLX-8bit | 4B nominales | no disponible | MLX, safetensors, 5,08 GB | Apache-2.0 | Variante de mayor fidelidad: 97,83 % top-1 en WikiText-2 |
| ibm-granite/granite-vision-5.0-4b | 4B nominales | no disponible | safetensors BF16 | Apache-2.0 | Modelo base sin cuantizar; referencia de fidelidad |
| ibm-granite/granite-docling-v2-2b | 2B | no disponible | safetensors | Apache-2.0 | Modelo complementario para conversion de paginas completas (texto, maquetacion, orden de lectura, formulas y tablas), no sustituto |
| ibm-granite/granite-embedding-748m-vision-r2 | 748M | no disponible | safetensors | no disponible en la informacion proporcionada | Modelo de embedding para busqueda de documentos en texto e imagenes |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 90,84 % de coincidencia top-1 frente a BF16 en WikiText-2 y KL media de 0,037. Para tareas sensibles a la precision conviene evaluar la variante 6-bit u 8-bit del mismo autor.
- No se ha publicado evaluacion de las tareas de extraccion (graficos, tablas, KVP) sobre esta cuantizacion concreta; las metricas publicadas son de fidelidad de texto.
- Riesgo de alucinacion en la extraccion de valores de graficos y tablas: el modelo puede completar cifras o celdas no presentes. Se recomienda validacion programatica de la salida CSV, HTML u OTSL.
- La salida JSON de tablas (`<tables_json>`) se ha eliminado respecto a Granite Vision 4.1 4B; los pipelines existentes que dependan de ese formato deben migrar a HTML u OTSL.
- Cobertura de idiomas desigual: los graficos cubren 12 idiomas, pero las tablas solo anaden chino y japones al ingles; el resto de idiomas no esta garantizado en tablas.
- El formato MLX limita el despliegue a hardware Apple; no es directamente portable a servidores con GPU NVIDIA.
- Licencia Apache-2.0: permite uso comercial, con las obligaciones de aviso y atribucion habituales; revisar el fichero NOTICE incluido en el repositorio.
- El recuento exacto de parametros no esta verificado segun la informacion del repositorio; el tamano de 4B procede del nombre del modelo.

## Enlaces

- Repositorio Hugging Face de la cuantizacion 4-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-vision-5.0-4b-mlx-4bit/
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de codigo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Docling: https://github.com/docling-project/docling
- Referencias arXiv en las etiquetas del repositorio, sin titulo disponible: 1911.10683, 2603.11243, 2502.09927, 2603.27064, 2402.03300, 2203.12555, 2406.04334
