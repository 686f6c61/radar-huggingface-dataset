# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo de visión-lenguaje (VLM) compacto desarrollado por IBM Research, especializado en comprensión de documentos visuales. Resuelve tareas como extracción de datos de gráficos, conversión de tablas complejas a formatos estructurados (HTML u OTSL), captura de campos en facturas y formularios mediante esquemas JSON, y descripción de figuras y diagramas. Está diseñado como complemento de convertidores de documentos como Docling: el convertidor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos.

La ficha que nos ocupa es la cuantización GGUF publicada por Xylolabs, que permite ejecutar el modelo con llama.cpp en hardware de consumo. Incluye el proyector de visión en BF16 (mmproj) y ocho niveles de cuantización entre Q2_K y Q8_0, con un rango de tamaño de 1,371 GB a 3,620 GB. El modelo base tiene 3.402.836.480 parámetros y combina el LM de texto Granite 4.1 3B con el codificador visual SigLIP2-so400m-patch16-384.

La relevancia de esta publicación radica en que pone un VLM especializado en documentos al alcance de equipos con una sola GPU de consumo: con 3,6 GB en Q8_0 cabe holgadamente en una RTX 4090 o RTX 3090 y mantiene una ventana de contexto de 32K, lo que permite procesar páginas de documento completas sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: LM de texto Granite 4.1 3B + codificador visual SigLIP2-so400m-patch16-384 |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de vision en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (extraccion de graficos en 12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repo | 19,1 GB (incluye todas las cuantizaciones) |
| Requisito de runtime | llama.cpp build b12531 o superior |

## Arquitectura y entrenamiento

El modelo combina un transformer de texto Granite 4.1 3B con el codificador visual SigLIP2-so400m-patch16-384, unido mediante un proyector de visión que en esta cuantizacion se distribuye en BF16 para preservar la fidelidad de la representacion visual. La model card del modelo base indica que se trata de un finetune sobre Granite 4.1 3B y SigLIP2, orientado especificamente a comprension de documentos visuales. El dataset citado es ibm-granite/ChartNet, centrado en extraccion de datos de graficos.

La publicacion GGUF de Xylolabs no aporta detalles adicionales sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es la cuantizacion con calibracion imatrix (etiqueta imatrix en el repo), que mejora la fidelidad respecto a cuantizaciones estandar, como demuestran las metricas de divergencia KL frente a BF16.

## Capacidades

- Extraccion de datos de graficos: devuelve los datos subyacentes como CSV, genera un resumen o produce codigo Python que recrea el grafico.
- Procesamiento de figuras multipanel: extrae los datos de cada panel y resume la figura completa.
- Conversion de tablas complejas, incluidas celdas combinadas y layouts irregulares, a HTML u OTSL.
- Extraccion de campos definidos por un esquema JSON en facturas, formularios y pares clave-valor.
- Descripcion de imagenes, figuras y diagramas.
- Comprension de documentos visuales en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Entrada image-text-to-text: acepta imagen y prompt de texto de forma conversacional.
- Integracion con Docling como enriquecedor del resultado del convertidor de documentos.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas: el modelo recibe el recorte de la factura y un esquema JSON con los campos requeridos (fecha, importe, CIF, lineas de detalle) y devuelve los valores extraidos, lo que permite automatizar la contabilidad de proveedores sin OCR especializado.
- Extraccion de series de datos de graficos financieros: a partir de una imagen de un grafico de barras o lineas, el modelo genera un CSV con los valores subyacentes o codigo Python con matplotlib que reproduce el grafico, util para informes de analisis.
- Conversion de tablas de informes tecnicos a HTML: los recortes de tablas con celdas combinadas se transforman a HTML u OTSL, lo que facilita su publicacion web o su ingestion en pipelines de datos estructurados.
- Enriquecimiento de pipelines Docling: Docling convierte la pagina completa y Granite Vision procesa los elementos visuales complejos (graficos, tablas, formularios) que el convertidor no resuelve, lo que mejora la calidad del documento final.
- Procesamiento de formularios administrativos: con un esquema JSON por tipo de formulario, el modelo extrae los pares clave-valor de documentos escaneados, lo que reduce la revision manual en tramitacion.
- Descripcion de diagramas tecnicos: el modelo genera descripciones textuales de figuras y diagramas de documentacion tecnica, utiles para accesibilidad o para indexacion semantica.
- Analisis de documentos multilingues: al soportar 12 idiomas, puede procesar graficos y formularios en aleman, frances, japones o arabe dentro de un mismo flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente a BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 1,371 GB | 0,272738 | 75,980% | 0,312677 | 79,824% | 0,440010 | 68,088% |
| Q3_K_M | 1,726 GB | 0,111102 | 83,975% | 0,097082 | 88,627% | 0,133012 | 81,510% |
| IQ4_XS | 1,895 GB | 0,040492 | 90,441% | 0,033502 | 92,775% | 0,046115 | 89,775% |
| Q4_K_S | 1,998 GB | 0,036030 | 90,760% | 0,029389 | 93,471% | 0,037883 | 89,990% |
| Q4_K_M | 2,100 GB | 0,031483 | 91,676% | 0,024903 | 93,931% | 0,031373 | 90,843% |
| Q5_K_M | 2,437 GB | 0,010159 | 95,225% | 0,008486 | 96,588% | 0,010164 | 94,333% |
| Q6_K | 2,796 GB | 0,006735 | 96,064% | 0,005162 | 97,363% | 0,005487 | 96,098% |
| Q8_0 | 3,620 GB | 0,002621 | 97,882% | 0,001736 | 98,245% | 0,001809 | 97,824% |

La model card compara ademas con las cuantizaciones publicadas por ibm-granite: Q8_0 es identico tensor a tensor, mientras que en Q4_K_M esta version obtiene mejor KL (0,031483 frente a 0,084138) y en Q5_K_M tambien mejora (0,010159 frente a 0,025812).

## Requisitos de hardware

- VRAM estimada: entre 2,5 GB (Q2_K + proyector de 1,164 GB) y 4,8 GB (Q8_0 + proyector). El proyector BF16 anade 1,164 GB en todos los casos.
- GPU recomendadas segun la model card: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 5 GB de VRAM libre para Q8_0; las cuantizaciones Q4_K_M (2,1 GB) y Q5_K_M (2,4 GB) dejan margen amplio en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (build b12531 o superior) mediante llama-mtmd-cli o llama-server; el repo incluye la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Vision 5.0 4B (esta ficha, GGUF) | 3,40 B | 32K | Apache-2.0 | GGUF | Cuantizacion con imatrix; Q4_K_M con mejor KL que la version oficial de ibm-granite |
| ibm-granite/granite-vision-5.0-4b (Q4_K_M oficial) | 3,40 B | 32K | Apache-2.0 | GGUF | Referencia de comparacion en la model card; KL 0,084138 frente a 0,031483 de esta version |
| Granite Docling v2 2B | 2 B | no disponible | Apache-2.0 | no disponible | Modelo hermano para conversion de paginas completas (texto, layout, orden de lectura) |
| Granite Embedding Vision 748M r2 | 748 M | no disponible | Apache-2.0 | no disponible | Modelo hermano para busqueda multimodal texto-imagen |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de otros fabricantes; la comparacion disponible se limita a la fidelidad de cuantizacion y a los modelos hermanos de la familia Granite.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado principalmente para documentos, su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion en la extraccion de datos de graficos y tablas: los valores generados deben validarse contra la imagen original en flujos de produccion.
- La cuantizacion Q2_K degrada notablemente la fidelidad (acuerdo top-1 del 68,088% en held-out); para uso en produccion se recomienda Q4_K_M o superior.
- El modelo base esta orientado a comprension de documentos visuales; no se documentan capacidades de tool calling ni de razonamiento multi-paso.
- La longitud de contexto de 32K se cita en la tabla de hardware de la model card, pero no se detalla en la ficha del modelo base.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar los terminos del modelo base y de los componentes (SigLIP2) por si tuvieran condiciones propias.
- Requiere llama.cpp build b12531 o superior; versiones anteriores pueden no cargar el proyector de vision correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Modelo hermano Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Modelo hermano Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Docling: https://github.com/docling-project/docling
- Referencias arXiv citadas en los tags: arxiv:1911.10683, arxiv:2603.11243, arxiv:2502.09927, arxiv:2603.27064, arxiv:2402.03300, arxiv:2203.12555, arxiv:2406.04334
