# snoopsy/microtensor_doc_parse-4b-general-dec

## Resumen

`microtensor_doc_parse-4b-general-dec` es un artefacto publicado por el usuario snoopsy en Hugging Face, asociado al proyecto Microtensor y orientado a la extraccion estructurada de documentos. Segun la model card, se trata de un artefacto de "Document Intelligence" denominado Fermat, que combina parsing hibrido y determinista de PDF con un modelo de vision-lenguaje (VLM), extraccion estructurada y grounding de citas por filas y columnas, con un mecanismo de escalado basado en umbrales ("floor-aware escalation").

El nombre del repositorio sugiere una variante de 4.000 millones de parametros del modelo base `doc_parse-4b-general`, con el sufijo `-dec` que probablemente indica una version determinista o de decodificacion restringida. La licencia declarada es Apache 2.0. La informacion publicada es muy escasa: no se detallan arquitectura, contexto, idiomas ni resultados de benchmarks, y el repositorio registra una unica descarga y cero likes en el momento de la consulta.

Su relevancia actual es limitada pero el nicho es interesante: los pipelines de parsing documental con VLM y citas verificables (grounding) son una linea activa de trabajo para automatizar extraccion de datos en entornos con requisitos de trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM segun la model card; detalles no publicados) |
| Parametros totales | 4B (inferido del nombre `doc_parse-4b-general`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card describe el artefacto como un sistema hibrido de parsing de PDF y VLM con extraccion estructurada, citas por fila y columna y escalado condicionado por umbrales. No se especifica la arquitectura interna del modelo (transformer denso, MoE, hibrido con SSM, etc.), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion declarada es el enfoque de "floor-aware escalation": el pipeline combinaria metodos deterministas de parsing de PDF con el VLM, escalando al modelo cuando la confianza o calidad del parsing determinista cae por debajo de un umbral. El sufijo `-dec` del nombre sugiere una variante determinista, aunque no se documenta en la model card.

## Capacidades

- Parsing de documentos PDF en modo hibrido (determinista + VLM).
- Extraccion estructurada de informacion a partir de documentos.
- Grounding de citas a nivel de fila y columna, lo que permite verificar de donde procede cada dato extraido.
- Escalado condicionado por umbrales de calidad ("floor-aware escalation").
- Capacidades de vision implicitamente asumidas por la referencia a VLM, aunque no se detallan.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo combinaria parsing determinista de PDF con VLM para extraer campos estructurados (importes, fechas, lineas de detalle) y devolver citas por fila y columna que permitan auditar cada valor extraido.
- Procesamiento de estados financieros y tablas contables: el grounding por fila y columna es especialmente util en tablas densas, donde el usuario necesita saber exactamente que celda origino cada cifra.
- Digitalizacion de contratos con trazabilidad: la extraccion estructurada con citas permite reconstruir clausulas y referenciar su ubicacion exacta en el documento original, algo relevante en entornos legales o de compliance.
- Pipelines de ingestion documental en empresas: el escalado por umbrales permitiria usar parsing determinista barato para documentos limpios y reservar el VLM para PDFs complejos (escaneados, maquetacion irregular), reduciendo coste computacional.
- Verificacion de documentos en procesos de KYC: extraccion de campos de identificacion con citas verificables para revision humana posterior.
- Automatizacion de back-office en seguros o banca: extraccion de datos de polizas y siniestros con evidencia de origen por celda, facilitando la auditoria del pipeline.
- Generacion de datasets estructurados a partir de corpus PDF: el grounding por fila y columna facilita la creacion de pares documento-dato verificables para entrenamiento o evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 4B parametros, la inferencia en FP16 requeriria aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB, pero estos valores son estimaciones genericas y no estan confirmados para este artefacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; por tamano nominal de 4B seria plausible en GPUs consumer de 8 GB o mas en cuantizacion, pero no hay datos publicados.
- Opciones de despliegue: no disponible (no se documentan formatos de pesos ni integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion publicada no permite identificar modelos comparables con datos suficientes para una comparativa rigurosa. Como referencia de categoria, existirian otros VLM de ~4B orientados a documentos (por ejemplo, variantes de Qwen2-VL o modelos de parsing documental de la familia Donut/Nougat), pero no se dispone de datos de este artefacto para comparar parametros, contexto, rendimiento ni disponibilidad.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta arquitectura, datos de entrenamiento, contexto, idiomas ni evaluacion, lo que impide valorar su calidad de forma objetiva.
- El repositorio registra una unica descarga y cero likes, lo que sugiere un artefacto muy poco validado por la comunidad.
- No hay evidencia publicada de benchmarks ni de evaluaciones independientes.
- Riesgo de alucinacion: no evaluado; en tareas de extraccion estructurada con VLM el riesgo existe y no hay datos que lo cuantifiquen.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion, pero conviene verificar que los pesos y el pipeline asociado se distribuyan bajo esa misma licencia.
- El mecanismo de escalado por umbrales ("floor-aware escalation") no esta documentado en detalle, por lo que su comportamiento en produccion es dificil de predecir.
- No se especifica el formato de pesos ni los requisitos de despliegue, lo que anade incertidumbre para integracion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/snoopsy/microtensor_doc_parse-4b-general-dec
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
