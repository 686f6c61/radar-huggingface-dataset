# tanphongsudo/qwen35-2b-vlm-ocr-exp13a-frac-0p50-1364858ca4

## Resumen

El modelo `qwen35-2b-vlm-ocr-exp13a-frac-0p50-1364858ca4` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario tanphongsudo, construido sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un ajuste fino orientado a la extracción estructurada de documentos en vietnamita, con capacidades de visión y OCR, y está diseñado para dos tareas concretas: extracción guiada por esquema (generación de JSON a partir de un esquema predefinido) y inducción de esquema (inferencia del esquema a partir del documento). El pipeline declarado es image-text-to-text, lo que indica que el modelo procesa imágenes de documentos y genera texto estructurado.

El adaptador se publica como pesos LoRA en formato safetensors con la librería PEFT, con un tamaño de repositorio de 0,1 GB, lo que es coherente con un adaptador de bajo rango sobre un modelo de 2B parámetros. El modelo base está fijado a una revisión concreta (`15852e8c16360a2fea060d615a32b45270f8a8fc`), lo que aporta reproducibilidad al despliegue. La licencia no está declarada en la información disponible.

La relevancia de este modelo reside en su especialización: en lugar de un VLM genérico, se ofrece un adaptador ligero para una tarea de extracción documental muy concreta en un idioma de bajos recursos como el vietnamita, lo que puede resultar útil para pipelines de digitalización de documentos, facturas o formularios en ese idioma. El nombre del repositorio incluye referencias a un experimento (`exp13a`) y a una fracción (`frac-0p50`), lo que sugiere una configuración experimental concreta, aunque no se detalla su significado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen3.5-2B, un modelo multimodal de 2B parámetros de la familia Qwen3.5. Al ser un adaptador PEFT, no se redistribuyen los pesos completos del modelo base, sino únicamente las matrices de bajo rango entrenadas, lo que explica el reducido tamaño del repositorio (0,1 GB). El pipeline image-text-to-text confirma que el modelo base acepta entradas de imagen y texto y produce texto, capacidad necesaria para tareas de OCR y extracción documental.

La model card indica que el ajuste fino se orienta a dos tareas de extracción estructurada en vietnamita: extracción guiada por esquema (Part 1 Schema-Guided JSON) e inducción de esquema (Part 2 Schema Induction). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del propio ajuste LoRA. La revisión del modelo base está fijada explícitamente, lo que facilita la reproducibilidad del adaptador.

## Capacidades

- Extracción estructurada de documentos en vietnamita: generación de JSON a partir de un esquema predefinido (schema-guided extraction).
- Inducción de esquema: inferencia del esquema subyacente a partir de un documento, sin esquema previo.
- Procesamiento de imágenes de documentos (OCR implícito) gracias al pipeline image-text-to-text del modelo base.
- Generación de texto conversacional, heredada del modelo base Qwen3.5-2B.
- Capacidades multilingües limitadas a vietnamita e inglés según los tags del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos en vietnamita: el adaptador puede recibir la imagen de una factura y generar un JSON estructurado con los campos definidos por el esquema, lo que facilita la integración en sistemas de contabilidad y ERP.
- Extracción de datos de formularios administrativos: dado un esquema de campos (nombre, fecha, número de identificación), el modelo extrae los valores correspondientes de la imagen del formulario, reduciendo la introducción manual de datos.
- Inducción de esquema para documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede inferir la estructura del documento (Part 2 Schema Induction) y proponer un JSON con los campos detectados, útil en pipelines de exploración de corpus documentales.
- Procesamiento por lotes de archivos escaneados: al ser un adaptador ligero sobre un modelo de 2B, puede desplegarse en infraestructura modesta para procesar grandes volúmenes de documentos vietnamitas de forma automatizada.
- Enriquecimiento de bases de datos documentales: extracción de metadatos estructurados de contratos o pólizas en vietnamita para poblar índices de búsqueda o sistemas de gestión documental.
- Prototipado rápido de pipelines de OCR estructurado: al ser un adaptador PEFT de 0,1 GB, permite experimentar con extracción documental sin necesidad de entrenar un modelo completo, cargándolo sobre el base Qwen3.5-2B con la librería PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 2B parámetros, los requisitos vendrán determinados por el modelo base y la cuantización empleada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del modelo base Qwen3.5-2B y de la cuantización aplicada.
- Opciones de despliegue: la librería declarada es PEFT, por lo que el adaptador se cargaría sobre el modelo base mediante PEFT. Otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un adaptador LoRA especializado en extracción documental en vietnamita, y no se han publicado datos de rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-2b-vlm-ocr-exp13a-frac-0p50-1364858ca4 | LoRA sobre base de 2B | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o revisar el repositorio antes de usarlo en producción.
- El modelo está especializado en vietnamita e inglés; su rendimiento en otros idiomas no está garantizado.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen3.5-2B en la revisión fijada (`15852e8c16360a2fea060d615a32b45270f8a8fc`) para funcionar correctamente; usar otra revisión puede degradar el rendimiento.
- Riesgo de alucinación inherente a los modelos generativos: en extracción documental puede inventar campos o valores no presentes en la imagen, por lo que se recomienda validación posterior.
- No se han publicado benchmarks ni métricas de evaluación, lo que impide conocer su precisión real en las tareas declaradas.
- El nombre del repositorio sugiere una configuración experimental (`exp13a`, `frac-0p50`), sin documentación sobre su significado ni sobre el proceso de entrenamiento.
- Sin datos sobre sesgos conocidos, límites de contexto o comportamiento en documentos de baja calidad o con ruido.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp13a-frac-0p50-1364858ca4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
