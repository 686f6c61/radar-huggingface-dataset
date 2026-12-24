# TEDI-AI/GLM-LORA

## Resumen
GLM-LORA es un adaptador LoRA (PEFT) publicado por TEDI-AI sobre el modelo multimodal ATH-MaaS/OvisOCR3, orientado a una tarea muy concreta: convertir imagenes de testigos de sondeo (borehole-log) en JSON estructurado. El autor etiqueta el repositorio con las claves `lora`, `ocr` y `borehole-log`, y documenta que cada entrenamiento se agrupa en una carpeta por fecha, con su propio README de puntuaciones y uso.

El repositorio tiene un tamano de 280,2 GB, una cifra muy superior a la esperable en un adaptador LoRA al uso, lo que sugiere que incluye pesos completos o checkpoints adicionales ademas del adaptador. No declara pipeline, idiomas soportados ni datos de rendimiento en la informacion disponible.

Su relevancia es acotada pero especifica: demuestra el ajuste fino de un OCR multimodal con LoRA para un dominio tecnico (registros geologicos de sondeos) y con salida JSON, un patron reutilizable para digitalizacion documental sectorial. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base multimodal ATH-MaaS/OvisOCR3; arquitectura del base no disponible |
| Parametros totales | No disponible (el adaptador LoRA no declara rango ni numero de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | No disponibles (la model card esta redactada en vietnamita y menciona fechas "ngay VN") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de libreria PEFT) |

## Arquitectura y entrenamiento
El artefacto publicado es un adaptador LoRA sobre `ATH-MaaS/OvisOCR3`, un modelo base de OCR multimodal. La libreria declarada es `peft` y los tags incluyen `lora`, `ocr` y `borehole-log`, lo que indica un ajuste fino supervisado para la transcripcion de tablas y figuras de registros de sondeo a JSON.

La model card indica que cada ejecucion de entrenamiento se almacena en un directorio fechado (`2026-12-19_ovis_1812_2400/`), donde se incluyen las puntuaciones y las instrucciones de uso. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, el rango del adaptador, la tasa de aprendizaje ni tecnicas de decodificacion. No se ha especificado si el adaptador se aplica solo a la torre de vision, a la de lenguaje o a ambas.

## Capacidades
- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos tecnicos, en particular testigos de sondeo (borehole-log).
- Conversion de contenido visual tabular a salida estructurada en JSON.
- Ajuste de dominio mediante LoRA sobre un modelo multimodal base (OvisOCR3), por lo que hereda las capacidades del base en la medida en que el adaptador no las degrade; dichas capacidades no estan documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: salida orientada a esquema JSON para registros de perforacion; modo thinking no disponible.

## Casos de uso
- Digitalizacion de archivos de sondeos: procesar imagenes de borehole-log historicos y convertirlos en JSON para su carga en bases de datos geologicas, evitando transcripcion manual de tablas de litologia y profundidades.
- Integracion en pipelines ETL de mineria y geotecnia: el adaptador se aplica sobre el OCR base y su salida JSON se valida contra un esquema antes de insertarse en un almacen de datos.
- Control de calidad de registros perforados: comparar el JSON extraido con registros de campo para detectar discrepancias en cotas, espesores o descripciones litologicas.
- Extraccion de metadatos para catalogacion: obtener cabeceras, identificadores de pozo y fechas de sondeo en formato estructurado para indexar repositorios documentales.
- Prototipado de ajuste LoRA en dominio tecnico: servir de referencia reproducible (carpetas fechadas con puntuaciones) para equipos que quieran replicar el flujo sobre otros tipos de documento.
- Asistencia a geologos en campo: desplegar el adaptador junto al modelo base en una estacion local para convertir fotografias de testigos en JSON revisable, siempre con validacion humana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las puntuaciones estan en el README de la carpeta `2026-12-19_ovis_1812_2400/`, pero esos valores no forman parte de la informacion proporcionada.

## Requisitos de hardware
- VRAM para inferencia: no disponible. Depende del modelo base `ATH-MaaS/OvisOCR3`, cuyos parametros y contexto no estan documentados aqui; el tamano del repositorio (280,2 GB) no es un indicador fiable de los requisitos del adaptador.
- GPU recomendadas: no disponible. Al tratarse de un adaptador LoRA sobre un modelo multimodal, se requiere cargar el base completo; para el ajuste o la inferencia con el base multimodal suelen emplearse GPU con 24 GB o mas (RTX 4090, A100 40/80 GB, H100), pero no hay confirmacion en la informacion disponible.
- Cabe en GPU de consumo: no confirmable sin conocer el tamano del modelo base.
- Opciones de despliegue: PEFT (carga del adaptador con `peft`), y los backends que soporten OvisOCR3; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible. El formato safetensors descarta un uso directo con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. No se han proporcionado datos de modelos comparables con la misma tarea (OCR de borehole-log a JSON) ni metricas de rendimiento del adaptador o del modelo base que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- El adaptador esta entrenado para un dominio muy concreto (borehole-log a JSON); su rendimiento fuera de ese tipo de documento no esta documentado.
- Sesgos conocidos: no disponibles. No se describe la composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no cuantificado. En tareas de OCR con salida JSON existe riesgo de valores inventados o mal alineados en tablas; se recomienda validacion por esquema y revision humana.
- Idiomas: no declarados. La model card esta en vietnamita y hace referencia a fechas de Vietnam; no hay garantia de soporte de espanol u otros idiomas.
- La licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base `ATH-MaaS/OvisOCR3`, que no se proporciona en la informacion disponible y debe verificarse antes de produccion.
- El tamano del repositorio (280,2 GB) es elevado para un LoRA; conviene revisar que directorios y checkpoints se descargan antes de desplegar.
- No se documentan requisitos de hardware, contexto maximo ni latencias, por lo que no es posible un dimensionado de produccion fiable con los datos disponibles.
- Descargas y likes a cero en el momento de la consulta: el repositorio es reciente y sin validacion externa documentada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/TEDI-AI/GLM-LORA
- README de la ejecucion de entrenamiento citado en la model card: https://huggingface.co/TEDI-AI/GLM-LORA/blob/main/2026-12-19_ovis_1812_2400/README.md
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
