# Xylolabs/granite-docling-v2-2b-MLX-6bit

## Resumen

Granite Docling V2 2B es un modelo compacto de vision-lenguaje (VLM) desarrollado por el equipo Docling de IBM para la conversion de imagenes de paginas en DocLang, un lenguaje de marcado que registra el tipo, la posicion y el orden de lectura de cada elemento junto con su contenido. En una unica generacion devuelve titulos, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas en LaTeX, codigo, imagenes con pie y texto impreso, y cabeceras y pies de pagina. La salida puede exportarse a Markdown, HTML o JSON mediante `docling-core`.

Esta ficha documenta la variante cuantizada a 6 bits en formato MLX publicada por Xylolabs, derivada de `ibm-granite/granite-docling-v2-2b` (revision `1188de9c73d1`). El encoder de vision y los conectores permanecen en BF16, mientras que los pesos del decodificador se cuantizan a 6 bits, lo que reduce el repositorio a 2,4 GB y permite ejecutar el modelo en Apple Silicon con `mlx-vlm`.

Su relevancia actual radica en que combina una precision destacada en el analisis de documentos (95,8 % de contenido con metrica 1 - NED agrupada sobre 20.502 paginas de diez benchmarks, segun la model card) con un perfil de inferencia ligero: aproximadamente 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP. La variante MLX de 6 bits mantiene el 90,68 % de coincidencia top-1 frente al modelo BF16 original y completa el prompt DocLang de pagina en 70/70 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer) con encoder de vision y conectores en BF16 |
| Parametros totales | 2B (segun identificador del modelo base; no disponible desglose exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en MLX (decodificador); 4 bits y 8 bits en variantes hermanas |
| Idiomas soportados | No disponibles en la ficha; la model card indica soporte multilingue notable en chino, japones, coreano, hindi, ruso y arabe, y paginas mixtas chino-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX / safetensors |

## Arquitectura y entrenamiento

Granite Docling V2 2B es un modelo de vision-lenguaje de 2.000 millones de parametros que sigue a SmolDocling y Granite-Docling 258M. Recibe una imagen de pagina y genera DocLang, un formato de marcado en el que cada elemento incluye su tipo y su bounding box, lo que permite reconstruir la estructura y el orden de lectura del documento. El prompt `[<detailed>]` anade descripciones de las imagenes, y el prompt `<doclang>` solicita la conversion completa de la pagina. Tambien admite prompts selectivos para emitir solo tablas, formulas o texto con cajas.

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card menciona como innovaciones destacables la decodificacion especulativa MTP (que eleva el rendimiento de unas 7 a unas 10 paginas por segundo en una H100 con vLLM) y el diseno de prompts selectivos que evitan decodificar elementos no solicitados. La model card cita dos articulos en arXiv: el informe tecnico del modelo (2611.37727) y una referencia adicional (2305.03393), cuyos contenidos no se detallan en la informacion disponible.

## Capacidades

- Conversion de pagina a DocLang en una sola generacion: titulos, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas LaTeX, codigo, imagenes con pie y texto interior, y cabeceras y pies de pagina.
- Salida con estructura explicita: cada elemento incluye tipo y bounding box, y el orden de lectura queda registrado en la salida.
- Tablas completas con estructura de celdas, incluidas celdas combinadas y de cabecera.
- Matematicas en LaTeX y marcado de matematicas en linea, subindices y superindices dentro del texto.
- Descripcion de imagenes mediante el prompt `[<detailed>]`, ademas de conservar tipo, pie y texto impreso.
- Prompts selectivos para extraer solo tablas, solo formulas o solo texto con cajas.
- Exportacion a Markdown, HTML o JSON con `docling-core`.
- Soporte multilingue, con mejoras notables sobre Granite-Docling 258M en chino, japones, coreano, hindi, ruso, arabe y paginas mixtas chino-ingles.
- Lectura de manuscritos y formularios manuscritos, con precision inferior a la del texto impreso.
- Ejecucion en Hugging Face Transformers, vLLM y MLX.
- Tarea de pipeline: image-text-to-text, con soporte conversacional segun los tags.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles.

## Casos de uso

- Digitalizacion de archivos historicos o administrativos: el modelo convierte cada pagina escaneada en DocLang y permite exportar a Markdown o JSON con `docling-core`, conservando orden de lectura y coordenadas para auditar la transcripcion.
- Extraccion de tablas financieras o tecnicas: gracias a la representacion estructurada de celdas combinadas y de cabecera, se pueden procesar informes anuales y fichas tecnicas y volcar los resultados a hojas de calculo o bases de datos.
- Conversion de articulos cientificos con formulas: el soporte de LaTeX y el marcado de matematicas en linea permiten reconstruir papers y libros tecnicos con formulas subindices y superindices intactos.
- Procesamiento de documentos multilingues: la mejora en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas, hace util el modelo para corpora empresariales que mezclan idiomas en una misma pagina.
- Lectura de formularios y notas manuscritas: aunque el texto impreso sigue siendo mas preciso, el modelo puede extraer contenido de formularios cumplimentados a mano y notas escaneadas.
- Extraccion selectiva en pipelines de ingesta: los prompts selectivos permiten solicitar solo tablas o solo texto con cajas, reduciendo la decodificacion y el coste en flujos automatizados de ingestion documental.
- Despliegue local en Apple Silicon: la cuantizacion MLX de 6 bits (2,35 GB) permite ejecutar el modelo en portatiles y estaciones Mac con `mlx-vlm`, ideal para prototipos o procesamiento de documentos sensibles sin salir del dispositivo.
- Generacion aumentada por recuperacion (RAG) sobre PDF: la salida estructurada en JSON o Markdown con orden de lectura facilita trocear el documento en fragmentos coherentes antes de indexarlos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 original para las tres cuantizaciones MLX propias:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,91 GB | 0,333407 | 0,327831 | 0,274151 | 0,311796 | 71,94 % | 70/70 |
| Xylolabs MLX 6-bit | 2,35 GB | 0,029347 | 0,067993 | 0,067129 | 0,054823 | 90,68 % | 70/70 |
| Xylolabs MLX 8-bit | 2,78 GB | 0,011059 | 0,008086 | 0,001505 | 0,006883 | 97,28 % | 70/70 |

Las mediciones se realizaron frente a BF16 en NVIDIA DGX Spark (GB10; PyTorch 2.14.0+cu130, `transformers 5.27.0`) sobre WikiText-2, chat con la plantilla de chat de Granite y texto reservado; el prompt DocLang de pagina se ejecuto en NVIDIA H200.

La model card del modelo base tambien reporta un 95,8 % de metrica 1 - NED agrupada sobre 20.502 paginas de diez benchmarks, frente al 23,3 % de distancia de edicion de Granite-Docling 258M. No se publican resultados por benchmark individual (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 2,35 GB de pesos en 6 bits, mas el encoder de vision y los conectores en BF16, la cache KV y el estado de ejecucion; no se proporciona una cifra total cerrada.
- La variante de 4 bits ocupa 1,91 GB y la de 8 bits 2,78 GB, utiles para entornos con distinta restriccion de memoria.
- GPU recomendadas: NVIDIA H100 para el rendimiento reportado (aproximadamente 10 paginas por segundo con vLLM y MTP especulativo; unas 7 sin el), NVIDIA GB10 (DGX Spark) para validacion de fidelidad. No se especifican recomendaciones para A100 ni RTX 4090.
- Apple Silicon con memoria unificada: es el entorno objetivo de esta variante MLX; cabe en portatiles y sobremesas Mac con holgura dada la huella de 2,35 GB.
- Opciones de despliegue: `mlx-vlm` (requiere soporte de `granite_docling`), Hugging Face Transformers y vLLM.
- Latencia y throughput: aproximadamente 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP, y unas 7 paginas por segundo sin ella. Para MLX no se publican cifras de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B (base, BF16) | 2B | No disponible | 95,8 % 1 - NED sobre 20.502 paginas | Apache-2.0 | Hugging Face, Transformers, vLLM, MLX |
| Esta variante MLX 6-bit | 2B | No disponible | Top-1 de 90,68 % frente a BF16 | Apache-2.0 | Hugging Face, MLX |
| Xylolabs MLX 8-bit | 2B | No disponible | Top-1 de 97,28 % frente a BF16 (2,78 GB) | Apache-2.0 | Hugging Face, MLX |
| Xylolabs MLX 4-bit | 2B | No disponible | Top-1 de 71,94 % frente a BF16 (1,91 GB) | Apache-2.0 | Hugging Face, MLX |
| Granite-Docling 258M (predecesor) | 258M | No disponible | Distancia de edicion del 23,3 % segun model card | Apache-2.0 | Hugging Face |
| Granite Docling V2 500M (hermano) | 500M | No disponible | No disponible | Apache-2.0 | Hugging Face |

La model card indica que Granite Docling V2 2B supera a todos los sistemas comparados en su evaluacion, incluidos modelos de mas del doble de tamano, aunque no se enumeran en la informacion proporcionada. SmolDocling (256M) se cita como predecesor de la saga.

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce una degradacion medible frente a BF16: la coincidencia top-1 cae al 90,68 % y la divergencia KL media sube a 0,054823, muy por encima del 0,006883 de la variante de 8 bits. Para tareas criticas conviene evaluar la variante de 8 bits.
- La variante de 4 bits presenta una degradacion severa (top-1 del 71,94 %) y solo se recomienda en entornos con fuerte restriccion de memoria.
- El modelo esta especializado en analisis de documentos: no se documentan capacidades generales de razonamiento, matematicas fuera de formulas o generacion de codigo libre, y los tags indican una tarea de image-text-to-text, no un modelo de proposito general.
- La lectura de manuscritos es inferior a la de texto impreso segun la propia model card.
- La longitud de contexto no esta disponible, lo que impide acotar paginas o documentos de gran tamano en una sola pasada.
- No hay informacion sobre sesgos, riesgo de alucinacion, ni evaluacion de robustez en paginas degradadas o con ruido de escaneo.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio deriva de `ibm-granite/granite-docling-v2-2b`; conviene revisar el fichero NOTICE para las modificaciones y la revision de origen.
- El soporte de `mlx-vlm` exige una version que incluya `granite_docling`; versiones anteriores no cargaran el modelo.
- El rendimiento de aproximadamente 10 paginas por segundo se reporta en una H100 con vLLM y decodificacion especulativa MTP; los tiempos en MLX u otras GPU no se especifican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Revision base: https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1188de9c73d1944d15bbd03ea8691fffe9d1ac09
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Referencia arXiv adicional: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
