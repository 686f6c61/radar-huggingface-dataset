# snoopsy/microtensor_doc_parse-4b-general

## Resumen

`microtensor_doc_parse-4b-general` es un artefacto de inteligencia documental publicado por el usuario `snoopsy` en Hugging Face bajo el nombre interno "Fermat Document Intelligence Artifact". Se presenta como un sistema hibrido y determinista de analisis de documentos PDF que combina extraccion de texto con un modelo de vision-lenguaje (VLM), extraccion estructurada de datos, citacion con anclaje a filas y columnas, y un mecanismo de escalado por umbrales ("floor-aware escalation"). El identificador sugiere una base de 4.000 millones de parametros orientada a tareas de parsing documental de proposito general.

La relevancia del artefacto reside en su enfoque: no se anuncia como un modelo generativo conversacional, sino como un componente especializado en convertir documentos PDF en datos estructurados y verificables, con trazabilidad de la fuente mediante citas a nivel de celda. Esto lo situa en la categoria de herramientas de document AI para pipelines de extraccion, donde la determinacion (reproducibilidad) y la capacidad de citar la evidencia son requisitos criticos.

No obstante, la informacion publica disponible es extremadamente limitada: cero descargas, cero likes, sin pipeline declarado, sin idiomas especificados y con una model card de apenas dos lineas. La mayor parte de las especificaciones tecnicas que siguen deben marcarse como no disponibles, y las afirmaciones sobre arquitectura o entrenamiento se derivan unicamente de la descripcion funcional del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica base de 4B; se describe como hibrido PDF + VLM) |
| Parametros totales | 4B (inferido del identificador `doc_parse-4b-general`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se listan ficheros safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

La model card describe el artefacto como un sistema hibrido de parsing PDF mas VLM. Esto implica, segun la propia descripcion, la combinacion de extraccion textual determinista del PDF con un modelo de vision-lenguaje que interpreta el contenido visual de las paginas (layout, tablas, elementos graficos). El termino "deterministic" sugiere que el pipeline busca reproducibilidad en la salida, probablemente mediante reglas o componentes no estocasticos combinados con el VLM.

El componente "floor-aware escalation" indica un mecanismo de escalado condicional: cuando la confianza o calidad de la extraccion cae por debajo de un umbral determinado, el sistema deriva el documento a una etapa superior (posiblemente un modelo mayor o un proceso mas costoso). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas mas alla de lo descrito. Tampoco se detalla la arquitectura interna del VLM base ni si emplea atencion lineal, decodificacion especulativa u otras optimizaciones.

## Capacidades

- Parsing de documentos PDF con enfoque hibrido (texto extraido mas interpretacion visual via VLM).
- Extraccion estructurada de datos a partir de documentos, segun la descripcion del autor.
- Citacion con anclaje a filas y columnas ("row/column citation grounding"), lo que permite trazar cada dato extraido hasta su posicion en el documento original.
- Escalado condicional por umbrales ("floor-aware escalation") para derivar casos de baja confianza a una etapa superior.
- Comportamiento determinista declarado, orientado a reproducibilidad en pipelines de produccion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, vision o audio: solo se confirma el componente de vision por la mencion a VLM; el resto no disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes: el sistema puede extraer campos estructurados (importes, fechas, lineas de detalle) de PDFs y adjuntar citas a fila y columna, lo que facilita la validacion humana y la auditoria contable.
- Procesamiento de estados financieros y tablas complejas: la citacion a nivel de celda permite reconstruir tablas y verificar cada cifra contra su posicion original, util en analisis financiero y reporting regulatorio.
- Extraccion de datos de contratos y polizas: el enfoque determinista y la trazabilidad de citas encajan con entornos legales donde se exige reproducibilidad y evidencia de la fuente de cada clausula extraida.
- Pipelines de ingestion documental a gran escala: el mecanismo de escalado por umbrales permite procesar en primera pasada el grueso del volumen y derivar solo los documentos problematicos a una etapa mas costosa, optimizando coste por documento.
- Enriquecimiento de bases de datos internas: conversion de archivos PDF historicos en registros estructurados con referencia a la pagina y celda de origen, lo que simplifica la revision y correccion posterior.
- Verificacion y control de calidad documental: la capacidad de citar filas y columnas sirve para construir flujos de validacion automatica donde cada dato extraido se contrasta con su ubicacion en el documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para una base de 4B en precision FP16, se requeririan del orden de 8-9 GB solo para pesos, mas overhead de contexto y del componente de vision; en cuantizacion de 8 bits rondaria 4-5 GB y en 4 bits unos 2,5-3 GB. Estas cifras son estimaciones genericas y no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, una GPU consumer de gama alta (RTX 3090, RTX 4090) seria suficiente para FP16, y GPUs de datacenter (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU consumer: probablemente si en modelos con 12 GB o mas de VRAM, aunque no confirmado.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables directos con la misma combinacion de parsing PDF hibrido, extraccion estructurada y citacion a nivel de celda dentro de la informacion proporcionada, ni se dispone de datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion publica minima: la model card consta de dos lineas y no documenta arquitectura, entrenamiento, datos ni evaluacion, lo que impide validar las capacidades declaradas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Sin pipeline declarado ni idiomas especificados: se desconoce el soporte real multilingue y el tipo de tarea formal en Hugging Face.
- No se listan ficheros de pesos ni formatos: no esta claro que el repositorio contenga pesos descargables o solo metadatos y documentacion del artefacto.
- Riesgo de alucinacion del componente VLM: aunque el autor declara comportamiento determinista, la parte de vision-lenguaje puede introducir errores en la interpretacion de layouts atipicos; la citacion a fila y columna mitiga pero no elimina este riesgo.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero al ser un artefacto sin documentacion de procedencia de datos, no puede confirmarse la limpieza de los datos de entrenamiento subyacentes.
- Fecha de creacion futura (2026-12-13): el registro presenta una fecha posterior a la actual, lo que sugiere un posible error de metadatos o un artefacto de prueba; conviene verificar la integridad del repositorio antes de usarlo en produccion.
- Ausencia de benchmarks: no hay evidencia cuantitativa de precision en extraccion, por lo que cualquier despliegue en produccion requeriria una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/snoopsy/microtensor_doc_parse-4b-general
