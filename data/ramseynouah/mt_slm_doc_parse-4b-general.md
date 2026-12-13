# Ramseynouah/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es un modelo de vision-lenguaje especializado en el parseo de documentos, desarrollado por el usuario Ramseynouah y publicado en Hugging Face como una submission para la arena `doc_parse-4b-general` de la plataforma Microtensor. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, del cual hereda tanto la arquitectura del transformer como el codificador visual sin modificaciones. Su proposito es convertir una imagen de pagina en Markdown estructurado, resolviendo tareas de OCR avanzado y extraccion de estructura documental.

El modelo aborda un problema concreto: la conversion fiel de documentos complejos (tablas HTML con celdas combinadas, ecuaciones LaTeX, graficos convertidos a tablas de datos, diagramas de flujo en Mermaid) a representaciones legibles por maquina. Ademas, responde a la etapa de "grounding" del harness de evaluacion, recibiendo una imagen de pagina junto con citas textuales y devolviendo las cajas delimitadoras correspondientes. Es relevante para pipelines de digitalizacion documental que necesitan estructura semantica, no solo texto plano.

Con aproximadamente 4.660 millones de parametros en pesos completos y un repositorio de 37,3 GB, el modelo se distribuye en safetensors en precision bf16. La licencia es "other" bajo el nombre `microtensor-submission`, vinculada a los terminos de Microtensor, lo que condiciona su uso comercial. La longitud de contexto, los idiomas soportados y los detalles de cuantizacion no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), heredada de Qwen/Qwen3.5-4B; torre de vision sin cambios |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (`microtensor-submission`), terminos en microtensor.cloud/terms |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en el commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, manteniendo intactas la arquitectura del modelo de lenguaje y la torre de vision. El ajuste se realizo mediante LoRA con rango 64 y alpha 128 aplicado a todas las proyecciones del modelo de lenguaje, y posteriormente se fusiono en pesos bf16. No se modifico la estructura del transformer ni se anadieron cabezas nuevas, por lo que el modelo conserva las capacidades generales del base y las especializa hacia el parseo documental.

Los datos de entrenamiento provienen del conjunto microtensor-io/doc-parse-4b-general e incluyen paginas renderizadas de los documentos `long_lists`, `dense_forms` y `needle_in_haystack`, graficos de ChartNet y filas de grounding construidas a partir de las cajas de evidencia del propio conjunto. El prompt de entrenamiento es el prompt especialista de la arena: la instruccion de parseo como mensaje de sistema, la imagen de pagina y `Page N` como mensaje de usuario, con el modo de razonamiento (thinking) desactivado. Los scripts de construccion de datos, entrenamiento y fusion estan incluidos en el repositorio bajo `training/scripts/`. No se especifica el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Conversion de imagen de pagina a Markdown estructurado ("one page image in, Markdown out").
- Generacion de tablas HTML con atributos `colspan` y `rowspan`.
- Extraccion de ecuaciones en formato LaTeX.
- Conversion de datos de graficos a tablas Markdown.
- Generacion de diagramas de flujo en sintaxis Mermaid.
- Preservacion de cabeceras, pies de pagina y numeros de pagina como comentarios HTML.
- Grounding: recibe imagen de pagina y citas textuales, y devuelve cajas delimitadoras (boxes).
- Capacidades conversacionales heredadas del modelo base (tag `conversational`).
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues especificas ni modos de audio.

## Casos de uso

- Digitalizacion de facturas y formularios densos: el modelo convierte paginas con estructuras tabulares complejas (celdas combinadas) en tablas HTML, lo que permite extraer campos de forma programatica sin reglas de layout manuales.
- Procesamiento de articulos cientificos: traduce ecuaciones y graficos de resultados a LaTeX y tablas Markdown respectivamente, facilitando la indexacion y busqueda de contenido matematico.
- Extraccion de organigramas y diagramas de flujo: genera Mermaid a partir de imagenes de diagramas, lo que permite versionar y editar la estructura en herramientas compatibles.
- Construccion de pipelines de RAG documental: al producir Markdown con cabeceras y pies preservados como comentarios, mantiene la trazabilidad de la pagina y mejora la calidad de los fragmentos indexados.
- Grounding para verificacion de citas: dado un documento y una cita, devuelve las cajas que localizan la evidencia en la pagina, util para auditoria y resaltado en visores.
- Limpieza de archivos escaneados de archivo: convierte paginas historicas con listas largas y numeracion en Markdown estructurado, preservando los numeros de pagina como metadatos.
- Evaluacion comparativa en la arena doc_parse-4b-general: sirve como referencia para medir el rendimiento de parseo documental frente a otras submissions.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parametros a 2 bytes), mas memoria para el codificador visual, el contexto y los estados de atencion; en la practica se recomienda al menos 16-24 GB.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors bf16. Una cuantizacion a 8 bits reduciria los pesos a unos 4,7 GB y a 4 bits a unos 2,3 GB, aunque no hay datos oficiales de calidad.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en bf16 con contexto amplio; RTX 4090 (24 GB) puede ser suficiente para inferencia en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16; en tarjetas de 8-12 GB seria necesario cuantizar, lo que requiere generar los pesos previamente.
- Opciones de despliegue: vLLM o TGI para servidores con soporte de modelos multimodales; llama.cpp u Ollama solo si se generan pesos GGUF compatibles con la arquitectura Qwen3.5, algo no verificado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | ~4,66 B | no disponible | Parseo documental y grounding | other (microtensor-submission) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B (segun metadatos del base) | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Otros modelos de parseo documental | no disponible | no disponible | OCR y estructura | no disponible | no disponible |

La comparacion principal es con su propio modelo base: el ajuste anade especializacion en parseo y grounding a costa de la licencia Apache 2.0 original, que pasa a ser `microtensor-submission`. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `other` con nombre `microtensor-submission` remite a los terminos de Microtensor; es imprescindible revisarlos antes de cualquier uso comercial, ya que el modelo base era Apache 2.0.
- Sin datos de benchmarks: no hay evidencia publicada de precision en MMLU, HumanEval, GSM8K ni en metricas de parseo documental, por lo que el rendimiento real no esta verificado de forma independiente.
- Especializacion estrecha: el prompt de entrenamiento es el de la arena (instruccion de parseo como sistema, imagen y `Page N` como usuario, thinking desactivado); usarlo con otros formatos de prompt puede degradar los resultados.
- Riesgo de alucinacion en estructuras: en tablas con celdas combinadas, ecuaciones o graficos, el modelo podria inventar filas, valores o atributos no presentes en la imagen.
- Idiomas no declarados: no se especifica que idiomas soporta; el rendimiento en documentos en castellano no esta documentado.
- Contexto no declarado: se desconoce la ventana maxima, lo que complica planificar el procesamiento de paginas de alta resolucion o lotes.
- Sin cuantizaciones oficiales: no hay pesos GGUF ni versiones optimizadas, lo que limita el despliegue en hardware modesto.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay retroalimentacion de la comunidad ni validacion externa.
- Repositorio de 37,3 GB: el espacio en disco y el ancho de banda para descargarlo son considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ramseynouah/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Conjunto de datos de entrenamiento: microtensor-io/doc-parse-4b-general (referenciado en la model card; no se proporciona URL directa)
- Scripts de entrenamiento: carpeta `training/scripts/` dentro del repositorio del modelo
