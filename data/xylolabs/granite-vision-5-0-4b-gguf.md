# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo de lenguaje y vision (VLM) compacto desarrollado por IBM para comprension visual de documentos. Esta orientado a la extraccion de datos de graficos (conversion a CSV, resumenes o codigo Python que recrea la figura), conversion de tablas complejas a HTML u OTSL, extraccion de campos definidos por esquema JSON en facturas, recibos y formularios, y descripcion de imagenes, diagramas y figuras. Se disena como complemento de convertidores de documentos como Docling: el convertidor analiza la pagina y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos.

La version 5.0 introduce mayor precision en extraccion de graficos y pares clave-valor, soporte nuevo para graficos de multiples paneles, compatibilidad multilingue en graficos (12 idiomas) y tablas (chino y japones), y una etapa de post-entrenamiento con GRPO y recompensas especificas de tarea. Comparte arquitectura con Granite Vision 4.1 4B y se publica junto a Granite Docling v2 (2B y 500M) y Granite Embedding Vision.

Esta ficha corresponde a la cuantizacion GGUF de `ibm-granite/granite-vision-5.0-4b` publicada por Xylolabs para llama.cpp, con proyector visual cuantizado (Q8_0) y en BF16. El repo acumula 17.307 descargas y ocupa 32,7 GB en total, con variantes desde 0,845 GB (IQ1_S) hasta 3,620 GB (Q8_0). La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con proyector visual; arquitectura equivalente a Granite Vision 4.1 4B |
| Parametros totales | 3.402.836.480 (~3,4 B) segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en los datos proporcionados; la model card indica que Q8_0 cabe en GPU de 12 GB con contexto de 32K |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector visual en Q8_0 y BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (graficos en 12 idiomas; tablas tambien en chino y japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors en `ibm-granite/granite-vision-5.0-4b` |

## Arquitectura y entrenamiento

Arquitectura transformer multimodal de 3,4 mil millones de parametros con proyector visual intermedio. En esta distribucion GGUF el proyector visual se ofrece cuantizado en Q8_0 y en BF16, mientras que el backbone se cuantiza con tecnicas de cuantizacion de importancias (imatrix), lo que permite variantes muy agresivas (IQ1_S, 0,845 GB) con degradacion controlada.

La model card del modelo base indica que la version 5.0 incorpora una etapa de post-entrenamiento con GRPO y recompensas especificas de tarea, sobre datos de entrenamiento reformulados. Esto se traduce en mayor precision en extraccion de graficos y pares clave-valor y en resultados equivalentes o ligeramente mejores en tablas recortadas respecto a 4.1. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO fuera del GRPO mencionado. Los tags del Hub incluyen referencias arXiv (1911.10683, 2603.11243, 2502.09927, 2603.27064, 2402.03300, 2203.12555, 2406.04334), sin detalle sobre cual corresponde a cada componente.

## Capacidades

- Generacion de texto y comprension de imagenes en un unico modelo (pipeline image-text-to-text).
- Extraccion de datos de graficos: salida en CSV, resumen textual o codigo Python que recrea la figura; soporte de graficos con multiples paneles (extrae datos por panel y resume la figura completa).
- Conversion de tablas complejas recortadas (celdas combinadas, layouts complejos) a HTML u OTSL.
- Extraccion de formularios y pares clave-valor a partir de un esquema JSON en facturas, recibos y documentos.
- Descripcion y resumen de fotografias, diagramas y figuras; respuesta a preguntas simples sobre imagenes de documentos.
- Extraccion de elementos de interfaz (bounding box, clase y texto) en capturas de pantalla de aplicaciones web y de escritorio.
- Soporte multilingue en texto (12 idiomas) y en extraccion de graficos (12 idiomas); tablas tambien en chino y japones.
- Compatible con llama.cpp mediante `llama-mtmd-cli`, con modo conversacional y etiquetas `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de tablas financieras a HTML u OTSL: procesar tablas recortadas de informes anuales con celdas combinadas y convertirlas a estructura legible por parsers, evitando reconstruir manualmente el layout.
- Digitalizacion de facturas y recibos: definir un esquema JSON con los campos deseados (importe, fecha, proveedor, base imponible) y obtener la extraccion estructurada directamente del modelo, reduciendo el codigo de post-procesado.
- Conversion de graficos a CSV para analitica: a partir de un grafico de barras o lineas en un PDF, obtener la serie de datos y sumarla a un pipeline de BI sin transcripcion manual.
- Generacion de codigo Python que recrea un grafico: util para documentar figuras en notebooks o informes reproducibles a partir de imagenes sin acceso al codigo original.
- Enriquecimiento de pipelines Docling: usar Granite Docling v2 para la conversion completa de la pagina y Granite Vision 5.0 para extraer y resumir los graficos, diagramas y formularios incrustados en el documento.
- Descripcion automatica de diagramas tecnicos y figuras: integracion en un repositorio de documentacion que genere alt-text y resumenes de imagenes en 12 idiomas.
- Extraccion de elementos de interfaz en capturas: generar bounding boxes y clases de componentes para pruebas de accesibilidad, QA visual o datasets de entrenamiento de modelos de UI.
- Procesamiento de graficos multilingues: extraer datos de figuras con etiquetas en aleman, frances, japones o chino dentro de un pipeline global sin cambiar de modelo.
- Analisis de figuras multipanel: sumarizar un paper con varias subfiguras (paneles A, B, C) y obtener tanto los datos por panel como un resumen global.
- Uso en estaciones de trabajo con GPU modesta: con Q4_K_M (2,100 GB) o Q8_0 (3,620 GB) se puede ejecutar en una RTX 3060 de 12 GB con llama.cpp para tareas de extraccion documental offline.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2, chat y texto reservado (held-out). No son benchmarks de tarea (MMLU, DocVQA, etc.) sino medidas de cuanto se acerca cada GGUF al modelo original.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 0,845 GB | 2,331119 | 35,990% | 2,477947 | 34,157% | 2,871092 | 18,598% |
| IQ1_M | 0,909 GB | 1,500977 | 47,010% | 1,729803 | 45,892% | 2,044152 | 30,490% |
| IQ2_XXS | 1,015 GB | 0,829048 | 59,324% | 1,012644 | 59,029% | 1,276512 | 44,088% |
| IQ2_XS | 1,109 GB | 0,618310 | 64,681% | 0,665895 | 67,441% | 0,911610 | 53,618% |
| IQ2_S | 1,156 GB | 0,544183 | 66,446% | 0,543669 | 70,598% | 0,735549 | 57,500% |
| IQ2_M | 1,241 GB | 0,374280 | 71,480% | 0,403844 | 75,284% | 0,498203 | 65,000% |
| Q2_K | 1,371 GB | 0,272738 | 75,980% | 0,312677 | 79,824% | 0,440010 | 68,088% |
| IQ3_XXS | 1,387 GB | 0,240899 | 76,627% | 0,214402 | 81,882% | 0,279949 | 73,765% |
| IQ3_S | 1,574 GB | 0,128033 | 82,912% | 0,112661 | 87,118% | 0,161127 | 80,078% |
| IQ3_M | 1,623 GB | 0,126289 | 83,147% | 0,103438 | 87,627% | 0,145486 | 80,775% |
| Q3_K_M | 1,726 GB | 0,111102 | 83,975% | 0,097082 | 88,627% | 0,133012 | 81,510% |
| IQ4_XS | 1,895 GB | 0,040492 | 90,441% | 0,033502 | 92,775% | 0,046115 | 89,775% |
| IQ4_NL | 1,991 GB | 0,040388 | 90,706% | 0,032306 | 92,922% | 0,044777 | 89,539% |
| Q4_K_S | 1,998 GB | 0,036030 | 90,760% | 0,029389 | 93,471% | 0,037883 | 89,990% |
| Q4_K_M | 2,100 GB | 0,031483 | 91,676% | 0,024903 | 93,931% | 0,031373 | 90,843% |
| Q5_K_M | 2,437 GB | 0,010159 | 95,225% | 0,008486 | 96,588% | 0,010164 | 94,333% |
| Q6_K | 2,796 GB | 0,006735 | 96,064% | 0,005162 | 97,363% | 0,005487 | 96,098% |
| Q8_0 | 3,620 GB | 0,002621 | 97,882% | 0,001736 | 98,245% | 0,001809 | 97,824% |

No se han publicado resultados de benchmarks en la informacion disponible sobre tareas de la model card del modelo base (DocVQA, ChartQA, etc.) desde esta ficha.

## Requisitos de hardware

- VRAM orientativa para inferencia (solo pesos): ~0,85 GB con IQ1_S; ~1,2 GB con IQ2_M; ~1,7 GB con Q3_K_M; ~2,1 GB con Q4_K_M; ~2,8 GB con Q6_K; ~3,6 GB con Q8_0. Hay que anadir el proyector visual (Q8_0 o BF16) y la memoria de contexto y buffers de imagen.
- La model card de esta distribucion afirma que `Q8_0` (3,620 GB) cabe en una GPU de 12 GB con contexto de 32K.
- GPU recomendadas: operativo en cualquier GPU consumer con >=4 GB para cuantizaciones agresivas (GTX 1650 4 GB, RTX 3050 6 GB, RTX 3060 12 GB); para Q8_0 y contexto amplio, RTX 3060 12 GB o superior. En datacenter: A100, H100, L40S sin problema, aunque el modelo es pequeno y no requiere este hardware.
- Cabe en consumer GPU: si, en toda la familia RTX 30/40 con >=6 GB (y en algunas >=4 GB con IQ2/IQ3); en Apple Silicon con Metal via llama.cpp tambien.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, requiere build b12531 o superior), Ollama y cualquier runtime compatible con GGUF; vLLM/TGI no estan documentados en esta distribucion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Vision 5.0 4B (GGUF Xylolabs) | ~3,4 B | no disponible (soporta 32K segun la card) | Comprension visual de documentos, graficos, tablas, formularios | Apache-2.0 | Hugging Face (`Xylolabs/granite-vision-5.0-4b-GGUF`) |
| Granite Vision 4.1 4B | ~3,4 B | no disponible | Version previa, misma arquitectura | Apache-2.0 | Hugging Face (`ibm-granite/granite-vision-4.1-4b`) |
| Granite Docling v2 2B / 500M | 2 B / 500 M | no disponible | Conversion completa de paginas de documento (texto, layout, formulas) | Apache-2.0 | Hugging Face (`ibm-granite/granite-docling-v2-2b`, `...-500m`) |
| Granite Embedding Vision 748M | 748 M | no disponible | Busqueda multimodal texto-imagen | Apache-2.0 | Hugging Face (`ibm-granite/granite-embedding-748m-vision-r2`) |

Los tres modelos complementarios de IBM cubren funciones distintas (conversion de pagina, embedding) y no son alternativas directas para la tarea de extraccion de datos visuales. No hay en la informacion proporcionada modelos de terceros comparables en la misma categoria y tamano.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks especificos de tarea en la informacion disponible; la evaluacion se limita a la fidelidad de cuantizacion.
- Las cuantizaciones muy agresivas (IQ1_S, IQ1_M, IQ2_XXS) muestran acuerdos top-1 de 35,99%, 47,01% y 59,324% en WikiText-2, lo que indica perdida importante de fidelidad: para tareas de extraccion de datos precisos no son recomendables.
- El modelo esta optimizado para comprension visual de documentos; su uso como VLM generalista (descripcion de escenas complejas, razonamiento visual abierto) no esta respaldado por la model card.
- La extraccion de formularios depende de un esquema JSON bien definido: esquemas incompletos o ambiguos pueden producir omisiones o alucinaciones de campos.
- El soporte multilingue se detalla para 12 idiomas en texto y graficos y solo chino y japones adicionalmente para tablas; otros idiomas pueden degradar.
- La cuantizacion GGUF de terceros (Xylolabs) no esta avalada por IBM; conviene validar con datos propios frente al BF16 base.
- Licencia Apache-2.0: sin restricciones de uso comercial conocidas, pero se debe mantener la atribucion y el aviso de licencia.
- Riesgo de alucinacion en la lectura de graficos con solapamientos, leyendas borrosas o graficos en resolucion baja: la model card no reporta tasas de error por calidad de imagen.
- Requiere llama.cpp build b12531 o superior para el flujo multimodal (`llama-mtmd-cli`); versiones anteriores pueden fallar al cargar el proyector.
- El proyector visual debe seleccionarse explicitamente (Q8_0 o BF16); usar solo el archivo del backbone sin proyector no es funcional para tareas de imagen.

## Enlaces

- Modelo GGUF: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Guia de uso (Model Zoo): https://modelzoo.xylolabs.com/m/granite-vision-5.0-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Docling: https://github.com/docling-project/docling
- Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Referencias arXiv citadas en el Hub: 1911.10683, 2603.11243, 2502.09927, 2603.27064, 2402.03300, 2203.12555, 2406.04334
