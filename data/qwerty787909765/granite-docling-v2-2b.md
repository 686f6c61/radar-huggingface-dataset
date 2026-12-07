# QWERTY787909765/granite-docling-v2-2b

## Resumen

Granite Docling V2 2B es un modelo compacto de vision-lenguaje desarrollado por el equipo Docling de IBM, especializado en la conversion de imagenes de paginas de documentos en DocLang, un vocabulario XML que registra el tipo, la posicion y el orden de lectura de cada elemento junto con su contenido. Sucede a SmolDocling y a Granite-Docling 258M, y se apoya en el modelo de lenguaje ibm-granite/granite-4.0-1b mediante fine-tuning. Con 2.683.522.544 parametros totales (segun safetensors) y un repositorio de 5,4 GB, se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de la conversion estructurada de documentos: una sola generacion produce encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas en LaTeX, codigo, imagenes con sus pies y el texto impreso dentro de ellas, ademas de cabeceras y pies de pagina. El resultado es exportable a Markdown, HTML o JSON mediante docling-core. Declara soporte para doce idiomas (ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues).

Su relevancia actual radica en la combinacion de precision y velocidad: segun la model card, alcanza un 95,8% de contenido (1 - NED) agrupado sobre 20.502 paginas de diez benchmarks, con una tasa de aproximadamente 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP, y unas 7 sin ella. Se ejecuta en Transformers, vLLM y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer (fine-tuning de ibm-granite/granite-4.0-1b); detalles internos no disponibles |
| Parametros totales | 2.683.522.544 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de vision-lenguaje compacto obtenido por fine-tuning sobre ibm-granite/granite-4.0-1b, con pipeline image-text-to-text. La salida se estructura en DocLang, un vocabulario XML en el que cada etiqueta y cada coordenada ocupan un unico token, lo que reduce el coste en tokens de la estructura de una pagina frente a HTML. Cada elemento incluye su caja delimitadora como cuatro tokens de localizacion (x0 y0 x1 y1 sobre una rejilla de 512 x 512 desde la esquina superior izquierda), y las tablas emplean tokens de celda OTSL (ched para cabecera, fcel para celda rellena, nl para salto de fila, mas tokens de combinacion).

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona decodificacion especulativa MTP (multi-token prediction) para acelerar la inferencia con vLLM, y la existencia de una edicion Flash con mayor velocidad en las ediciones de Docling en IBM watsonx.

## Capacidades

- Conversion de imagenes de paginas a DocLang con tipos de elemento, cajas delimitadoras y orden de lectura.
- Reconocimiento de tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera (OTSL).
- Reconocimiento de formulas matematicas en LaTeX y de codigo.
- Deteccion y descripcion de imagenes: tipo, pie de foto y texto impreso dentro de ellas; el prompt `[<detailed>]` anade una descripcion.
- Lectura de notas y formularios manuscritos, con menor precision que el texto impreso.
- Generacion selectiva: es posible pedir solo tablas, solo formulas o solo texto con cajas, y el modelo no decodifica el resto.
- Soporte multilingue en doce idiomas, con mejora destacada en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas chino-ingles.
- Exportacion del resultado a Markdown, HTML o JSON mediante docling-core.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Digitalizacion de archivos administrativos: convertir lotes de escaneos en DocLang y exportarlos a JSON para indexarlos en un sistema de gestion documental, aprovechando la preservacion de tipos de elemento y cajas delimitadoras.
- Extraccion de tablas financieras: solicitar unicamente las tablas de estados de cuenta o informes anuales, conservando celdas combinadas y de cabecera, para su carga en hojas de calculo o bases de datos.
- Conversion de articulos cientificos a Markdown: procesar paginas con formulas en LaTeX, figuras con pies y referencias, y generar una version Markdown lista para publicacion o para un repositorio de documentacion.
- Procesamiento de formularios manuscritos: leer formularios rellenados a mano en entornos como atencion al ciudadano, con la advertencia de que el texto impreso sigue siendo mas preciso que el manuscrito.
- Enriquecimiento de corpus multilingues: ingerir documentos en chino, japones, coreano o arabe y paginas mixtas chino-ingles para construir corpus paralelos o indices de busqueda multilingues.
- Pipelines de ingestion a gran escala: desplegar con vLLM y decodificacion especulativa MTP para procesar aproximadamente 10 paginas por segundo en una H100, adecuado para la carga inicial de repositorios documentales extensos.
- Generacion de descripciones de imagenes en documentos tecnicos: usar el prompt detallado para anadir descripciones de figuras y mejorar la accesibilidad o la recuperacion de informacion visual.
- Extraccion selectiva de contenido con coordenadas: pedir solo el texto con cajas para tareas de anotacion, verificacion de layout o comparacion con ground truth en investigacion.

## Benchmarks y rendimiento

La model card reporta los siguientes datos agregados:

| Metrica | Valor |
|---|---|
| Precision de contenido (1 - NED), agrupada sobre 20.502 paginas de diez benchmarks | 95,8% |
| Distancia de edicion con Granite-Docling 258M (referencia comparativa) | 23,3% frente a 4,2% del V2 |
| Rendimiento en una H100 con vLLM y MTP | ~10 paginas/segundo |
| Rendimiento en una H100 con vLLM sin MTP | ~7 paginas/segundo |
| Edicion Flash (IBM watsonx) | ~12 paginas/segundo con la precision del 2B |
| Hermano de 500M | 94,0% de precision a ~18,5 paginas/segundo; edicion Flash ~24 paginas/segundo |

No se han publicado en la informacion disponible resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K u otros), ni comparativas numericas detalladas frente a sistemas como dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2, LightOnOCR 3 o Nemotron 3.5 Parse mas alla de la representacion grafica de precision frente a velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.683.522.544 parametros, en precision de 16 bits los pesos ocupan aproximadamente 5,4 GB, a lo que hay que sumar el codificador visual y la cache KV.
- GPU recomendadas: la model card cita una H100 para las cifras de throughput (~10 paginas/segundo con MTP, ~7 sin MTP).
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM en cuantizacion de 8 bits o inferior, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Transformers, vLLM (con decodificacion especulativa MTP) y MLX.
- Latencia y throughput: aproximadamente 10 paginas por segundo en una H100 con vLLM y MTP; aproximadamente 7 sin MTP. No se proporcionan latencias por pagina individuales ni cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Precision (1 - NED) | Throughput en H100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B | 2.683.522.544 | 95,8% | ~10 pag/s (con MTP) | Apache 2.0 | Hugging Face, Transformers, vLLM, MLX |
| Granite Docling V2 500M | no disponible | 94,0% | ~18,5 pag/s | no disponible | Hugging Face (hermano de 500M) |
| Granite-Docling 258M | 258M | distancia de edicion 23,3% | no disponible | no disponible | Hugging Face |
| SmolDocling-256M-preview | 256M | no disponible | no disponible | no disponible | Hugging Face |
| Nemotron 3.5 Parse | no disponible | inferior en ambos ejes segun la grafica de la model card | no disponible | no disponible | no disponible |
| dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2, LightOnOCR 3 | no disponible | mas lentos o menos precisos segun la model card | no disponible | no disponible | no disponible |

Los datos de comparacion proceden exclusivamente de la model card; no se dispone de cifras independientes ni de desglose por benchmark.

## Limitaciones y advertencias

- El texto manuscrito se reconoce con menor precision que el texto impreso, segun la propia model card.
- La model card no detalla sesgos conocidos; al ser un modelo de conversion de documentos, los sesgos dependerian de los datos de entrenamiento, no disponibles.
- Riesgo de alucinacion en la descripcion de imagenes con el prompt detallado y en la transcripcion de contenido poco legible; no se cuantifica en la informacion disponible.
- La longitud de contexto no esta documentada, lo que limita la planificacion de paginas muy densas o de procesamiento multipagina en una sola pasada.
- El rendimiento en idiomas distintos de los doce declarados no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones de los componentes derivados de ibm-granite/granite-4.0-1b.
- El repositorio pertenece al usuario QWERTY787909765, no a la organizacion ibm-granite; conviene confirmar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- Las cifras de throughput se han medido en una H100 con configuraciones concretas (vLLM, MTP, 2.078 paginas de ParseBench); el rendimiento en otros entornos puede diferir.
- El modelo genera DocLang, un formato especifico que requiere docling-core para su validacion y exportacion; no es un modelo de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/QWERTY787909765/granite-docling-v2-2b
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Docling-core: https://github.com/docling-project/docling-core
- Hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Paper OTSL: https://arxiv.org/abs/2305.03393
- Ediciones IBM watsonx de Docling: https://www.ibm.com/products/docling
