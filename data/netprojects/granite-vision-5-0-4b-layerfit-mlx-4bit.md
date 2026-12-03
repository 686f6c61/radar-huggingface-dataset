# netprojects/Granite-Vision-5.0-4B-LayerFit-MLX-4bit

## Resumen

Granite Vision 5.0 4B LayerFit MLX 4-bit es una conversión cuantizada del modelo multimodal ibm-granite/granite-vision-5.0-4b de IBM, adaptada para su ejecución nativa en Apple Silicon mediante la librería MLX. La conversión la firma netprojects, un tercero independiente de IBM, y emplea una cuantización mixta denominada LayerFit con un presupuesto de 4 bits en los pesos del modelo de lenguaje, manteniendo la torre de visión y los proyectores multimodales fuera de la cuantización. El resultado es un fichero de pesos de 3,25 GB que permite ejecutar un modelo de 4.254.105.024 parámetros en hardware de consumo de Apple.

El modelo base es un especialista en comprensión de documentos, con énfasis explícito en gráficos y tablas: la model card lo describe como "especialista en gráficos y tablas, no un pipeline completo de maquetación de documentos". Incorpora tareas guiadas por etiquetas especiales como `<chart2csv>` para extraer datos de un gráfico a CSV y `<tables_html>` para convertir una imagen de tabla a HTML. Esta conversión conserva la plantilla de chat de IBM byte a byte y mantiene la licencia Apache-2.0 del checkpoint original.

Su relevancia práctica radica en que ofrece una vía de despliegue local en macOS para un modelo de visión-lenguaje orientado a extracción estructurada, sin necesidad de GPU dedicada. El autor lo posiciona como la opción compacta de su familia de conversiones, recomendando la variante de 6 bits como predeterminada y la de 8 bits como opción de mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + proyector + modelo de lenguaje); tipo exacto de la torre de visión no disponible |
| Parametros totales | 4.254.105.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LayerFit mixed-bit, presupuesto de 4 bits en pesos del modelo de lenguaje; torre de visión y proyectores sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 3,2 GB; fichero de pesos de 3,25 GB |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal: consta de una torre de visión, proyectores que conectan las representaciones visuales con el modelo de lenguaje y un modelo de lenguaje subyacente. La conversión de netprojects aplica cuantización LayerFit de precisión mixta con un presupuesto global de 4 bits sobre los pesos del lenguaje, dejando intactos la torre de visión y los proyectores, lo que preserva la calidad de la codificación visual a costa de un mayor tamaño relativo de esas componentes.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención alternativa. La conversión mantiene la plantilla de chat original de IBM sin modificaciones, lo que facilita la reproducibilidad de los prompts respecto al checkpoint de referencia.

## Capacidades

- Generación de texto e imagen-a-texto conversacional (pipeline image-text-to-text).
- Extracción de datos de gráficos a CSV mediante la etiqueta especial `<chart2csv>`.
- Extracción de tablas a HTML mediante la etiqueta especial `<tables_html>`.
- Comprensión de documentos con foco en gráficos y tablas financieras.
- Procesamiento de imágenes junto con instrucciones de texto en conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Extracción de series de datos de gráficos financieros: el modelo recibe una imagen de gráfico y la etiqueta `<chart2csv>` y devuelve una tabla CSV con los valores posicionales, adecuado para digitalizar informes en PDF o capturas de paneles de control.
- Conversión de tablas escaneadas a HTML estructurado: con `<tables_html>` se obtiene marcado HTML de una tabla fotografiada, útil para migrar documentación en papel a bases de datos o wikis internas.
- Análisis de informes trimestrales en local: al ejecutarse en Apple Silicon sin GPU dedicada, permite procesar documentos confidenciales en el propio portátil del analista sin enviar imágenes a servicios en la nube.
- Automatización de ingesta de datos en hojas de cálculo: integrado en un script de macOS, el modelo puede convertir lotes de capturas de gráficos en CSV que después se validan y cargan en un almacén de datos.
- Asistente de accesibilidad documental: descripción y estructuración de figuras y tablas de artículos científicos para su publicación web con marcado semántico.
- Prototipado rápido de pipelines de visión-lenguaje: al ser una conversión MLX ligera (3,25 GB), sirve para validar prompts y plantillas de chat antes de escalar a la variante de 6 u 8 bits o a los builds GGUF oficiales de IBM.

## Benchmarks y rendimiento

Los datos de validación provienen de las pruebas del propio autor de la conversión en Apple Silicon y no constituyen el benchmark publicado por IBM.

| Prueba | LayerFit MLX 4-bit | 4-bit uniforme | 6-bit MLX | BF16 |
|---|---|---|---|---|
| ChartNet, 24 gráficos retenidos (exactitud posicional de celdas CSV) | 58,9 % | 54,4 % | no disponible | no disponible |
| ChartNet, 24 gráficos retenidos (coincidencias exactas) | 4/24 | 4/24 | no disponible | no disponible |
| FinTabNetQA, 12 preguntas sobre tablas financieras | 9/12 | 8/12 | 8/12 | 8/12 |
| Asignación máxima de MLX en la prueba de gráficos | 5,07 GB | no disponible | 5,79 GB | no disponible |

El autor advierte que la mejora posicional en ChartNet es muy sensible a cambios de maquetación (un solo gráfico explica la mayor parte de la ganancia) y que la muestra de FinTabNetQA es demasiado pequeña para establecer una ventaja general de calidad. La coincidencia exacta con la salida BF16 se verificó en las muestras de ejemplo de IBM de gráfico a CSV y de tabla a HTML.

## Requisitos de hardware

- VRAM / memoria unificada estimada: la asignación máxima medida por MLX en la prueba de gráficos fue de 5,07 GB; el autor aclara que no es un requisito mínimo de RAM del sistema.
- Hardware objetivo: Apple Silicon (MLX); probado con `mlx-vlm==0.7.11`, `mlx==0.32.4` y `transformers==5.20.0`.
- GPU recomendadas: no aplica en el sentido de GPU dedicada; el modelo está pensado para memoria unificada de chips Apple. Para CUDA habría que recurrir a otros formatos (por ejemplo, los GGUF oficiales de IBM).
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí; en GPU NVIDIA de consumo no se documenta soporte para este formato MLX.
- Opciones de despliegue: `mlx-vlm` con el cargador `load` y la función `generate`; alternativas del mismo autor en 6 y 8 bits; builds GGUF oficiales de IBM para llama.cpp u otros runners compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Granite Vision 5.0 4B LayerFit MLX 4-bit (este) | 4.254.105.024 | no disponible | safetensors MLX, 3,25 GB | Apache-2.0 | Opción compacta para Apple Silicon |
| Granite Vision 5.0 4B MLX 6-bit (netprojects) | 4.254.105.024 | no disponible | safetensors MLX | Apache-2.0 | Recomendado como predeterminado por el autor |
| Granite Vision 5.0 4B MLX 8-bit (netprojects) | 4.254.105.024 | no disponible | safetensors MLX | Apache-2.0 | Opción de mayor precisión |
| Granite Vision 5.0 4B GGUF (IBM) | 4.254.105.024 | no disponible | GGUF | Apache-2.0 | Builds oficiales para llama.cpp y similares |

No se dispone de información sobre modelos de otros fabricantes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un especialista en gráficos y tablas, no un pipeline completo de maquetación de documentos; no debe esperarse extracción fiable de estructuras complejas de página.
- El propio autor recomienda verificar cualquier número extraído antes de usarlo en producción.
- La cuantización a 4 bits introduce degradación respecto a BF16; la variante de 6 bits es la recomendada por el autor como predeterminado.
- La validación se basa en muestras pequeñas (24 gráficos y 12 preguntas), por lo que no demuestra una ventaja general de calidad.
- En el entorno probado, el procesador no detectó automáticamente la plantilla Jinja externa, obligando a pasarla de forma explícita; puede requerir ajustes en otros entornos.
- Riesgo de alucinación en cifras y celdas: la exactitud posicional reportada (58,9 %) implica que una fracción relevante de celdas puede ser incorrecta.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de desplegar.
- Licencia Apache-2.0, que permite uso comercial con atribución; deben conservarse los avisos de IBM y de NetProjects.
- La conversión es de un tercero, no oficial de IBM; para soporte de referencia conviene contrastar con el checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Granite-Vision-5.0-4B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/ibm-granite/granite-vision-5.0-4b/tree/3f336654d2c97e104c69039dbaa86aad50754069
- Conversión MLX 6-bit del mismo autor: https://huggingface.co/netprojects/Granite-Vision-5.0-4B-MLX-6bit
- Conversión MLX 8-bit del mismo autor: https://huggingface.co/netprojects/Granite-Vision-5.0-4B-MLX-8bit
- Builds GGUF oficiales de IBM: https://huggingface.co/ibm-granite/granite-vision-5.0-4b-GGUF
