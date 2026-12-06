# the-dev-kumar/ccpipe-rewrite-0.8b-lora

## Resumen

ccpipe-rewrite-0.8b-lora es un adaptador LoRA (PEFT) publicado por el usuario the-dev-kumar sobre el modelo base Qwen/Qwen3.5-0.8B. No es un modelo de propósito general, sino un componente especializado del pipeline `ccpipe`, una herramienta de filtrado de datos de preentrenamiento extraídos de Common Crawl. Su función concreta es reescribir documentos web que la etapa de filtrado d1 ha marcado como FIX: elimina restos de plantilla (menús, bloques de cookies, botones de compartir o suscripción, pies de página), repara saltos de línea, espaciado y erratas, y añade encabezados o listas solo cuando el documento original ya tenía esa estructura.

El adaptador se entrenó con 159 ejemplos de páginas web en inglés etiquetadas como FIX, con objetivos generados por un modelo profesor (gemini-4-hydrogen-medium) siguiendo una especificación escrita y filtrados por las comprobaciones internas del propio pipeline (conservación de números, nombres propios, longitud y marcadores). La configuración LoRA es r=16, alpha 32, aplicada a todas las capas lineales, 3 épocas, learning rate 2e-4 y precisión fp16.

Su relevancia es acotada pero clara: automatiza una etapa de limpieza de corpus que de otro modo requeriría heurísticas o revisión manual, manteniendo intactos hechos, cifras, nombres, idioma y tipografía. Está pensado para integrarse dentro de ccpipe, no para uso directo como chatbot ni como modelo de generación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen/Qwen3.5-0.8B); r=16, alpha 32, todas las capas lineales |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 0,8B; el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B, no especificada) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantización dependería del base al desplegar) |
| Idiomas soportados | Inglés únicamente (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales del modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El entrenamiento se realizó durante 3 épocas con learning rate 2e-4 en fp16 sobre 159 ejemplos. Los documentos de origen son páginas web en inglés de Common Crawl etiquetadas como FIX por el filtro d1, con longitudes de 120 a 900 palabras. Los textos objetivo fueron redactados por gemini-4-hydrogen-medium siguiendo los requisitos de `tools/teacher_spec.md` de ccpipe y solo se conservaron si superaban las comprobaciones del pipeline: al menos el 95% de los números preservados, al menos el 90% de los nombres en mayúscula preservados, longitud final entre el 90% y el 120% del original, marcadores intactos y texto efectivamente modificado.

La validación se hizo sobre 40 documentos FIX no vistos con decodificación greedy. El modelo base sin ajustar pasó las comprobaciones en 13 casos (3 de ellos re-puntuados como KEEP por d1); el adaptador pasó en 16 casos (13 re-puntuados como KEEP). La model card advierte que la muestra es pequeña y que la versión v1 del adaptador obtuvo 19 y 17 en los mismos documentos, con comillas rectificadas en sus objetivos. No se documentan innovaciones arquitectónicas adicionales: el valor del adaptador reside en la especialización de la tarea, no en cambios estructurales sobre el base.

## Capacidades

- Reescritura de documentos web: eliminación de boilerplate (menús, cookies, compartir, suscripción, pies de página).
- Reparación de saltos de línea, espaciado y erratas introducidas por la extracción de HTML.
- Inserción de encabezados y listas solo cuando la estructura ya existía en el original.
- Preservación de hechos, números, nombres propios, idioma y tipografía del documento fuente.
- Integración automatizada en el pipeline ccpipe mediante configuración (`rewrite.adapter`).
- Trabajo sobre documentos cortos (120-900 palabras); el pipeline trocea los documentos largos.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Limpieza de corpus de preentrenamiento: integrado como etapa `rewrite` de ccpipe, procesa lotes de páginas de Common Crawl marcadas como FIX y devuelve texto limpio listo para entrenar, reduciendo el ruido de plantillas en el dataset final.
- Construcción de datasets de instrucciones a partir de web: tras la reescritura, los documentos conservan cifras y nombres, lo que permite usarlos como fuente de datos factuales sin introducir corrupciones numéricas.
- Normalización de documentación técnica scrapeada: elimina navegación y bloques de suscripción de páginas de documentación, dejando el contenido sustantivo con su estructura de encabezados original.
- Preparación de datos para ajuste fino de modelos pequeños: al ser un adaptador de 0,8B, puede ejecutarse en hardware modesto y generar corpus limpios para proyectos con presupuesto limitado.
- Investigación sobre calidad de datos: sirve como referencia reproducible para estudiar cuánto mejora un corpus tras eliminar boilerplate, comparando el texto original con el reescrito.
- Auditoría de filtros de datos: al contrastar las salidas del adaptador con las etiquetas d1 (FIX frente a KEEP), se puede evaluar la precisión del filtro de origen y ajustar sus umbrales.

## Benchmarks y rendimiento

| Evaluacion | Modelo base sin ajustar | Adaptador v2 | Adaptador v1 |
|---|---|---|---|
| Documentos que pasan las comprobaciones (40 FIX no vistos, greedy) | 13 | 16 | 19 |
| Documentos re-puntuados como KEEP por d1 | 3 | 13 | 17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación es la comprobación interna del pipeline descrita en la model card, con una muestra de 40 documentos que el propio autor califica de pequeña.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un base de 0,8B, la inferencia en fp16 requiere del orden de 2 GB de VRAM, y en cuantización de 4 bits puede caber en menos de 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el base en fp16; una RTX 3060, RTX 4060 o superior permite procesar lotes con holgura. Para grandes volúmenes de documentos, A100 o H100 aceleran el throughput.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo base.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el base Qwen3.5-0.8B; para servir el base se puede usar vLLM, TGI o llama.cpp tras fusionar el adaptador, aunque la vía prevista es la integración nativa en ccpipe, que descarga el adaptador automáticamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ccpipe-rewrite-0.8b-lora | Adaptador sobre 0,8B | No disponible | Reescritura de documentos web para limpieza de corpus | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de limpieza de texto (categoria generica) | Variable | No disponible | Filtrado y normalizacion de datos | Variable | No disponible |

No se dispone de datos públicos de rendimiento de alternativas directamente comparables en la misma tarea de reescritura de documentos FIX de Common Crawl, por lo que la comparación cuantitativa queda limitada a la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Solo funciona en inglés; no se ha entrenado ni evaluado en otros idiomas.
- Diseñado para documentos cortos (120-900 palabras); los documentos largos deben trocearse en el pipeline.
- Alrededor del 40% de los documentos FIX vuelven sin cambios o son rechazados por las comprobaciones de seguridad, en cuyo caso se usa el texto fuente limpio como respaldo.
- Muestra de validación pequeña (40 documentos), lo que limita la fiabilidad estadística de las cifras de rendimiento.
- Riesgo de que la reescritura altere matices del original pese a las comprobaciones de preservación de números y nombres; conviene auditar muestras antes de usar el corpus en producción.
- No es un modelo conversacional ni un asistente: no soporta tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache-2.0, que permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen3.5-0.8B, también Apache-2.0.
- El repositorio no incluye información sobre sesgos específicos más allá de los inherentes al corpus de Common Crawl en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/the-dev-kumar/ccpipe-rewrite-0.8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio ccpipe: no disponible en la información proporcionada
- Especificación del profesor (`tools/teacher_spec.md`): no disponible como enlace público en la información proporcionada
- Paper o blog del autor: no disponible
