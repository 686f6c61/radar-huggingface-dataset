# voodooquant/Eval-mlx-community-Inkling-2-Mini-4bit

## Resumen

Inkling-2-Mini-4bit es un checkpoint multimodal de tipo image-text-to-text publicado por Thinking Machines Lab y cuantizado a 4 bits por el equipo de mlx-community para su ejecución en el framework MLX de Apple Silicon. El modelo original Inkling-2-Mini pertenece a la familia Inkling 2, orientada a tareas conversacionales con entrada de imagen y texto, y esta versión concreta aplica cuantización afín INT4 con tamaño de grupo 64 sobre los pesos del publicador.

La ficha que nos ocupa, `voodooquant/Eval-mlx-community-Inkling-2-Mini-4bit`, no es una nueva versión del modelo sino una copia de evaluación que fija los pesos del publicador en el commit `9c0e296060` para una comparación reproducible dentro del registro de experimentos PTQR. Conserva los nombres de fichero y el contenido del checkpoint original, y se distribuye bajo licencia Apache 2.0.

Con 6.896.142.848 parámetros totales y un repositorio de 17,3 GB repartido en cuatro ficheros safetensors, el modelo está pensado para inferencia local en equipos con chip de Apple mediante MLX. Su relevancia actual es doble: por un lado, ofrece una ruta de despliegue multimodal en hardware de consumo; por otro, sirve como artefacto de referencia para metodologías de evaluación de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (detalle interno no disponible) |
| Parametros totales | 6.896.142.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 afín (affine), group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards), libreria MLX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original Inkling-2-Mini: no se especifica si emplea atención estándar, atención lineal, mezcla de expertos ni el esquema exacto de fusión de las modalidades imagen y texto. La etiqueta `inkling2_loop` sugiere algún tipo de componente recurrente o iterativo en el diseño, pero no hay documentación que lo confirme en los datos proporcionados. Lo que sí se conoce es que se trata de un transformer multimodal con pipeline image-text-to-text y que los pesos publicados son una cuantización afín INT4 con tamaño de grupo 64 realizada por mlx-community.

Tampoco se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El checkpoint evaluado es una copia fiel del publicado en el commit `9c0e296060`, por lo que cualquier innovación técnica del modelo original debe consultarse en la model card del publicador. La cuantización INT4 con group size 64 es la única modificación técnica documentada en este artefacto.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes combinada con texto (image-text-to-text), lo que permite responder preguntas sobre contenido visual.
- Ejecución nativa en el framework MLX, optimizada para Apple Silicon.
- Cuantización INT4 que reduce el peso en memoria respecto al checkpoint original en precisión completa.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de metodologías de cuantización: este checkpoint existe precisamente para servir de referencia fija en comparaciones PTQR, de modo que investigadores pueden reproducir mediciones sobre pesos idénticos y aislar el efecto de la técnica evaluada.
- Asistentes conversacionales con entrada de imagen en local: al ejecutarse con MLX en Apple Silicon, permite desplegar un chatbot que describe o responde sobre capturas, fotos o diagramas sin enviar datos a la nube.
- Análisis de documentos escaneados en equipos de sobremesa: la combinación de visión y texto facilita extraer información de facturas, formularios o capturas en flujos internos donde la privacidad es crítica.
- Prototipado rápido en investigación multimodal: al ser una copia de 4 bits con licencia Apache 2.0, es adecuada para experimentar con pipelines image-text-to-text en portátiles Mac antes de escalar a infraestructura mayor.
- Docencia y demostraciones: el tamaño contenido (17,3 GB en disco) y la licencia permisiva permiten usar el modelo en talleres sobre cuantización y despliegue local.
- Validación de pipelines de inferencia MLX: sirve para comprobar compatibilidad de herramientas, versiones del runtime y rendimiento antes de adoptar el modelo en producción.
- Reproducibilidad de experimentos: al fijar el commit del publicador, garantiza que otros equipos obtengan los mismos resultados al repetir una evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los 6.896 millones de parámetros en INT4 con group size 64 ocupan aproximadamente 4-5 GB de pesos, más overhead de activaciones y contexto; se recomienda al menos 8-16 GB de memoria unificada para un uso cómodo.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 y superiores); no es directamente compatible con CUDA sin conversión.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada; en GPUs NVIDIA consumer requeriría conversión a otro formato (por ejemplo GGUF) que no se incluye en este repositorio.
- Opciones de despliegue: MLX y `mlx-lm`/`mlx-vlm` en macOS; para otros entornos habría que reconvertir los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-4bit (esta ficha) | 6,9 B | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| mlx-community/Inkling-2-Mini-4bit (publicador) | 6,9 B | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio es una copia de evaluación, no una versión mantenida del modelo; no debe esperarse soporte ni actualizaciones por parte de voodooquant.
- La cuantización INT4 introduce pérdida de precisión respecto al checkpoint original; el impacto exacto en calidad no está documentado en la información disponible.
- No hay datos sobre sesgos, tasas de alucinación ni comportamiento en idiomas distintos del inglés.
- La longitud de contexto no está especificada, lo que impide planificar cargas de trabajo con ventanas largas.
- El formato MLX limita el uso a Apple Silicon; no es portable directamente a CUDA o ROCm sin conversión.
- Aunque la licencia es Apache 2.0, el publicador original impone una política de uso aceptable que debe respetarse; conviene revisarla antes de un despliegue comercial.
- Al ser un artefacto con cero descargas y cero likes, no hay evidencia comunitaria de su comportamiento en producción.

## Enlaces

- Repositorio evaluado: https://huggingface.co/voodooquant/Eval-mlx-community-Inkling-2-Mini-4bit
- Modelo base en MLX: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Model card del publicador (commit fijado): https://huggingface.co/mlx-community/Inkling-2-Mini-4bit/blob/9c0e2960609ba7cb40daf92c6f7bf8ed56e1dd62/README.md
- Ficheros originales en el commit: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit/tree/9c0e2960609ba7cb40daf92c6f7bf8ed56e1dd62
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
