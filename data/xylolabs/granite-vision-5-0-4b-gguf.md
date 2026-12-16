# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo de vision-lenguaje (VLM) compacto desarrollado por IBM dentro de la familia Granite, disenado especificamente para comprension de documentos visuales: extraccion de datos de graficos, conversion de tablas complejas a formatos estructurados, captura de campos en formularios y facturas, y descripcion de imagenes y figuras. El modelo combina un backbone de texto Granite 4.1 de 3B con un codificador visual SigLIP2-SO400M (patch 16, resolucion 384), lo que da un total de aproximadamente 3.400 millones de parametros.

La ficha corresponde a la cuantizacion GGUF publicada por Xylolabs, que permite ejecutar el modelo con llama.cpp en hardware de consumo. La relevancia de esta version radica en que ofrece un rango amplio de cuantizaciones (desde IQ1_S de 0,845 GB hasta Q8_0 de 3,620 GB) con metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 original, lo que facilita elegir el equilibrio entre precision y huella de memoria. El proyector de vision se distribuye por separado en BF16 o Q8_0 (1,914 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de texto Granite 4.1 3B + codificador visual SigLIP2-SO400M patch16-384) |
| Parametros totales | 3.402.836.480 (~3,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyector en BF16 y Q8_0 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (segun la model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF |

## Arquitectura y entrenamiento

El modelo es un VLM de arquitectura transformer que empareja un modelo de lenguaje Granite 4.1 3B con un codificador visual SigLIP2-SO400M de patch 16 y resolucion 384. La model card del modelo base indica que se trata de un finetune sobre esos dos componentes, orientado a tareas de comprension documental: graficos, tablas, formularios, facturas y extraccion de pares clave-valor. El dataset citado en la model card es `ibm-granite/ChartNet`.

La cuantizacion de Xylolabs emplea imatrix (segun los tags del repositorio) y publica metricas de fidelidad frente a BF16 en WikiText-2, chat y texto held-out. El proyector de vision se mantiene en BF16 o Q8_0 para preservar la calidad multimodal, mientras que el modelo de texto se cuantiza. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Comprension de documentos visuales: extraccion de datos de graficos, tablas, formularios y facturas.
- Conversion de tablas complejas a formatos estructurados.
- Captura de campos clave-valor (KVP) en documentos.
- Descripcion de imagenes, figuras y diagramas.
- Generacion de texto conversacional (pipeline image-text-to-text).
- Soporte multilingue en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Integracion con llama.cpp mediante `llama-mtmd-cli` y el proyector mmproj.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y formularios: el modelo extrae campos clave-valor de documentos escaneados, aprovechando su entrenamiento especifico en KVP y su ventana de 32K tokens para procesar documentos largos.
- Conversion de tablas a CSV o JSON: en pipelines de ingestion de datos, el modelo transforma tablas complejas de PDF o imagenes en estructuras legibles por maquina.
- Analisis de graficos en informes: extraccion de series de datos y tendencias de graficos de barras o lineas para alimentar cuadros de mando.
- Procesamiento documental en local: al ejecutarse con llama.cpp en GPUs de consumo (por ejemplo, Q4_K_M de 2,1 GB en una RTX 4090), permite desplegar comprension documental sin enviar datos a la nube.
- Asistencia en revision de contratos o expedientes: descripcion y extraccion de clausulas y campos de documentos multi-pagina con contexto de 32K.
- Accesibilidad y catalogacion de imagenes: generacion de descripciones automaticas de figuras y diagramas en repositorios o publicaciones.
- Integracion en pipelines CI/CD de validacion documental: el modelo puede verificar que los campos extraidos de plantillas coinciden con esquemas esperados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a BF16) en WikiText-2, chat y texto held-out. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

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

Segun la model card, Q8_0 es identico tensor a tensor al Q8_0 de ibm-granite. Las cuantizaciones por debajo de 4,5 bits por peso estan marcadas como "for memory-limited use" y con estado "pending" en la tabla de ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0,85 GB (IQ1_S) hasta ~3,6 GB (Q8_0) para el modelo de texto, mas ~1,9 GB del proyector mmproj en BF16 o Q8_0. En total, entre ~2,7 GB y ~5,5 GB segun configuracion.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); DGX Spark (128 GB unificada); Mac Studio M5 Max (128 GB unificada); GPU unica de 141 GB; B200 (192 GB); Mac Studio M5 Ultra (256 GB y 512 GB unificadas); B300 (288 GB HBM3e).
- Cabe en GPU de consumo: si, en RTX 3090/4090 y superiores con Q8_0; en GPUs con 8-12 GB con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp (requiere build b12531 o superior) mediante `llama-mtmd-cli`; compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La model card menciona la existencia de "rivals" en el fichero BENCHMARKS.md, pero no se incluyen sus valores en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite Vision 5.0 4B (GGUF, Xylolabs) | ~3,4B | 32K | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta orientado a comprension documental; su rendimiento en tareas generales de vision o razonamiento visual fuera de ese dominio no esta documentado.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_NL, IQ3_*, IQ2_*, IQ1_*) estan marcadas como "pending" y destinadas a entornos con memoria limitada; la perdida de fidelidad es notable (por ejemplo, Q2_K baja al 68,088% de acuerdo top-1 en held-out).
- El proyector de vision se distribuye por separado; es necesario descargar `mmproj-model-bf16.gguf` o `mmproj-model-Q8_0.gguf` para la inferencia multimodal.
- Requiere llama.cpp build b12531 o superior; versiones anteriores pueden no soportar el formato.
- Riesgo de alucinacion en extraccion de campos de documentos de baja calidad o con tablas muy densas; se recomienda validacion posterior en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se deben respetar las condiciones de atribucion.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Los idiomas soportados provienen de la model card del modelo base; no se detalla el nivel de calidad por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF/blob/main/LICENSE
