# netprojects/Granite-Vision-5.0-4B-MLX-8bit

## Resumen

Granite Vision 5.0 4B es un modelo vision-lenguaje desarrollado por IBM, especializado en comprensión de documentos, extracción de tablas y lectura de gráficos. Esta ficha cubre la conversión a formato MLX con cuantización de 8 bits realizada por NetProjects para su ejecución en Apple Silicon, que parte del checkpoint original `ibm-granite/granite-vision-5.0-4b` y conserva su plantilla de chat sin modificaciones.

El modelo resuelve tareas de image-text-to-text orientadas a la extracción estructurada de información: convertir un gráfico en CSV o una tabla en HTML. No es un pipeline completo de análisis de layout documental, sino un especialista en gráficos y tablas, según advierte el propio autor de la conversión. Con 4.254.105.024 parámetros y un peso de 4,92 GB en 8 bits, está pensado para ejecutarse en hardware de Apple con memoria unificada.

La relevancia de esta variante radica en que permite desplegar localmente en Mac un modelo de extracción documental con licencia Apache-2.0, manteniendo una precisión prácticamente idéntica a la del modelo en BF16 según las validaciones publicadas por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Granite Vision; detalles internos no disponibles) |
| Parametros totales | 4.254.105.024 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, cuantizacion afin estandar con group size 64 (no LayerFit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4,92 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base de IBM (composicion del encoder visual, numero de capas, mecanismo de atencion ni estrategia de fusion multimodal). Se trata de un modelo de la familia Granite Vision con pipeline image-text-to-text, disenado especificamente para tareas de document understanding, charts y table extraction segun las etiquetas del repositorio.

Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones tecnicas concretas. La conversion de NetProjects aplica cuantizacion afin estandar de 8 bits con group size 64 sobre el checkpoint original y conserva la plantilla de chat de IBM byte a byte, lo que garantiza la compatibilidad del formato de prompt con el modelo original.

## Capacidades

- Generacion de texto e image-text-to-text a partir de imagenes.
- Extraccion de graficos a CSV mediante la etiqueta `<chart2csv>`.
- Extraccion de tablas a HTML mediante la etiqueta `<tables_html>`.
- Comprension de documentos con enfasis en graficos y tablas financieras.
- Conversacion multi-turno (etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, thinking mode, audio): vision confirmada; thinking mode y audio no disponibles.

## Casos de uso

- Extraccion de series de datos de graficos: se envia una imagen de un grafico y la etiqueta `<chart2csv>` para obtener una representacion CSV de los valores, util para digitalizar informes en PDF o capturas.
- Conversion de tablas a HTML estructurado: con la etiqueta `<tables_html>` sobre una imagen de tabla, el modelo genera marcado HTML que puede insertarse en pipelines de publicacion o bases de datos documentales.
- Analisis de tablas financieras: validado sobre FinTabNetQA con 8/12 respuestas exactas, adecuado para responder preguntas sobre estados financieros en formato imagen.
- Digitalizacion de informes con graficos en Mac: ejecucion local en Apple Silicon con MLX, sin enviar documentos sensibles a servicios en la nube.
- Preprocesado en pipelines de extraccion documental: el modelo actua como primer paso que convierte imagenes en CSV o HTML antes de un postprocesado con reglas o validacion humana.
- Prototipado rapido en entornos de investigacion: la licencia Apache-2.0 y el bajo consumo de memoria (6,75 GB de asignacion maxima en MLX) facilitan experimentos en equipos de sobremesa.
- Verificacion asistida de cifras: dado que el autor recomienda verificar los numeros extraidos antes de usarlos aguas abajo, encaja en flujos con revision humana o validacion cruzada automatica.

## Benchmarks y rendimiento

Los datos disponibles son validaciones locales del autor de la conversion, no los benchmarks oficiales de IBM.

| Prueba | 8 bits MLX | BF16 (referencia) |
|---|---|---|
| ChartNet, 24 graficos retenidos (precision posicional de celdas CSV) | 58,3 % | 58,5 % |
| ChartNet, coincidencias exactas | 5/24 | 5/24 |
| FinTabNetQA, 12 preguntas de tablas financieras | 8/12 exactas | 8/12 exactas |
| Asignacion maxima de memoria MLX (graficos) | 6,75 GB | no disponible |

El autor indica coincidencia exacta de salida con BF16 en los ejemplos de grafico a CSV y tabla a HTML de IBM. Los resultados de ChartNet y FinTabNetQA son metricas locales del autor, no las metricas publicadas por IBM. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM/memoria estimada: el peso del modelo es de 4,92 GB; la asignacion maxima observada en MLX durante la prueba de graficos fue de 6,75 GB (no es un requisito minimo de RAM del sistema).
- Hardware objetivo: Apple Silicon con memoria unificada; el autor no especifica un minimo de RAM del sistema.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable a esta conversion MLX; para esos entornos se debe usar el checkpoint original o los builds GGUF oficiales de IBM.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se detalla el modelo concreto de chip.
- Opciones de despliegue: MLX con `mlx-vlm==0.7.11`, `mlx==0.32.4` y `transformers==5.20.0` (entorno probado por el autor); para GGUF, los builds oficiales de IBM. vLLM, llama.cpp, Ollama y TGI no se mencionan para esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Granite Vision 5.0 4B MLX 8-bit (esta ficha) | 4.254.105.024 | no disponible | safetensors MLX | Apache-2.0 | Precision casi identica a BF16; 6,75 GB de pico en MLX |
| Granite Vision 5.0 4B MLX 6-bit (NetProjects) | no disponible | no disponible | safetensors MLX | Apache-2.0 | Opcion recomendada por el autor como predeterminada; mismos 8/12 en FinTabNetQA |
| Granite Vision 5.0 4B GGUF (IBM oficial) | no disponible | no disponible | GGUF | Apache-2.0 | Builds oficiales para llama.cpp y entornos compatibles |
| Granite Vision 5.0 4B BF16 (IBM original) | 4.254.105.024 (segun checkpoint base) | no disponible | safetensors | Apache-2.0 | Referencia de precision; 58,5 % en ChartNet local |

No se dispone de datos para comparar con modelos de otras familias (por ejemplo, alternativas de vision-lenguaje de tamano similar), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo es un especialista en graficos y tablas, no un pipeline completo de layout documental.
- Recomendacion del autor de verificar cualquier numero extraido antes de usarlo en sistemas aguas abajo; riesgo de error en la extraccion de cifras.
- Precision posicional de celdas CSV del 58,3 % en ChartNet local: solo 5 de 24 graficos se reprodujeron de forma exacta, lo que implica una tasa elevada de inexactitud en la extraccion completa.
- En la prueba de ChartNet, un caso quedo limitado por el maximo de tokens en cada ejecucion, lo que puede afectar a graficos complejos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion para produccion multilingue o con documentos largos.
- La conversion esta pensada para Apple Silicon con la libreria MLX; no es directamente portable a entornos CUDA sin usar otro checkpoint.
- En el entorno probado, el processor no detecto automaticamente la plantilla Jinja externa y hubo que pasarla de forma explicita; conviene replicar ese patron en despliegues propios.
- Licencia Apache-2.0: permite uso comercial, pero requiere mantener la atribucion a IBM Granite (checkpoint, processor, tokenizer y plantilla de chat) y a NetProjects (cuantizacion MLX).
- El autor senala que la variante de 6 bits sigue siendo la opcion predeterminada recomendada; la de 8 bits es la alternativa de mayor precision.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/netprojects/Granite-Vision-5.0-4B-MLX-8bit
- Modelo base original de IBM: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Revision concreta del checkpoint base citada por el autor: https://huggingface.co/ibm-granite/granite-vision-5.0-4b/tree/3f336654d2c97e104c69039dbaa86aad50754069
- Conversion MLX 6-bit de NetProjects: https://huggingface.co/netprojects/Granite-Vision-5.0-4B-MLX-6bit
- Builds GGUF oficiales de IBM: https://huggingface.co/ibm-granite/granite-vision-5.0-4b-GGUF
