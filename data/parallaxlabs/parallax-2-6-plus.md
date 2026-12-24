# parallaxlabs/parallax-2.6-plus

## Resumen
parallax-2.6-plus es un modelo multimodal de tipo imagen-texto-a-texto publicado por parallaxlabs el 18 de diciembre de 2026 en Hugging Face. Segun las etiquetas de la model card, deriva mediante ajuste fino del modelo tvall43/Qwen3.6-14B-A3B-FableVibes, lo que sugiere una base tipo Qwen de 14B de parametros totales con 3B activos y arquitectura MoE, aunque el autor no detalla la arquitectura final.

La model card publicada es practicamente vacia: solo contiene metadatos basicos y la nota "Coming soon!", por lo que no hay informacion sobre datos de entrenamiento, contexto, cuantizaciones ni benchmarks. El modelo esta marcado con la etiqueta gateddeltanet y vision, y su licencia declarada es Apache 2.0. Se trata de un lanzamiento muy reciente y practicamente sin traccion (0 descargas y 0 likes en el momento de la consulta), por lo que su evaluacion tecnica queda pendiente de que el autor publique documentacion completa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas: gateddeltanet, vision) |
| Parametros totales | No disponible (el modelo base indica 14B en su nombre) |
| Parametros activos | No disponible (el modelo base indica A3B, es decir, 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun metadatos; la model card esta vacia) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento
No hay informacion publicada sobre la arquitectura final del modelo. Las etiquetas del repositorio incluyen gateddeltanet (termino asociado a capas recurrentes de tipo Gated DeltaNet, usadas habitualmente en arquitecturas hibridas de atencion y estado recurrente) y vision, junto con el pipeline image-text-to-text, lo que indica un modelo con aceptacion de imagenes y texto como entrada. La base declarada es tvall43/Qwen3.6-14B-A3B-FableVibes, lo que sugiere una herencia de un modelo Qwen 3.6 de 14B con 3B activos (MoE); sin embargo, no se confirma en la documentacion que la arquitectura MoE se mantenga tras el ajuste fino.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO u otras tecnicas de alineamiento, ni sobre innovaciones tecnicas especificas. La model card no incluye ningun detalle adicional mas alla de los metadatos.

## Capacidades
- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Capacidad de vision segun las etiquetas del repositorio.
- Idiomas: ingles segun los metadatos del modelo; no se declara soporte multilingue.
- Razonamiento, codigo, matematicas: no disponibles, no confirmados por el autor.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no se menciona en la model card.
- Capacidades de audio: no disponible.

## Casos de uso
Dado que la model card no documenta capacidades detalladas, los casos que se enumeran a continuacion son aplicaciones plausibles para un modelo imagen-texto-a-texto de tipo VLM; deben validarse con evaluacion propia antes de llevarlos a produccion.

- Descripcion automatica de imagenes en catalogos de e-commerce: el pipeline image-text-to-text permite generar captions y descripciones a partir de fotos de producto, integrarse en pipelines de gestion de inventario y mantener coherencia textual con el catalogo.
- Moderacion de contenido visual con texto asociado: el modelo puede analizar publicaciones que combinan imagen y texto y emitir etiquetas o justificaciones textuales, siempre que se valide su precision con un conjunto de evaluacion propio.
- Extraccion de informacion de documentos escaneados (facturas, formularios): combinando imagen y texto de contexto, puede producir respuestas estructuradas; encaja en flujos de digitalizacion si se acompania de validacion humana.
- Asistentes de accesibilidad: generacion de descripciones alternativas para imagenes en plataformas web o aplicaciones, con la ventaja de trabajar en un unico modelo multimodal.
- Analisis de capturas de pantalla en soporte tecnico: el modelo puede recibir una captura y una pregunta del usuario para diagnosticar errores basicos, encajando en sistemas de triaje de tickets.
- Prototipado de agentes visuales: al derivar de una base MoE con 3B activos (segun el nombre del modelo base), puede ser candidato para despliegues economicos en tareas de lectura de imagen mas texto, sujeto a medicion real de calidad y latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el nombre del modelo base (14B totales, 3B activos), cabria esperar requisitos en torno a 28-30 GB en FP16/BF16, 14-16 GB en cuantizacion de 8 bits y 8-10 GB en cuantizacion de 4 bits, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. En funcion de la estimacion anterior, GPUs tipo A100 40 GB, H100 80 GB o L40S para precision completa; RTX 4090 (24 GB) para cuantizacion de 8 bits.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantizacion de 4-8 bits, y posiblemente en GPUs de 12-16 GB con cuantizacion agresiva, sujeto a verificacion.
- Opciones de despliegue: no documentadas. Al ser un modelo con componente de vision, las opciones tipicas serian vLLM (si el soporte de la arquitectura esta disponible), TGI o llama.cpp/Ollama para cuantizaciones GGUF, pero el autor no confirma ninguna.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. El autor no ha publicado datos de rendimiento que permitan una comparacion rigurosa con modelos de la misma categoria. Como referencias estructurales: el propio modelo base tvall43/Qwen3.6-14B-A3B-FableVibes (del que deriva por ajuste fino) y, por la nomenclatura, la familia Qwen 3.6 de 14B con 3B activos; no se dispone de datos verificados de ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias
- Model card practicamente vacia ("Coming soon!"): no hay informacion sobre datos de entrenamiento, contexto, sesgos ni evaluacion.
- Riesgo de alucinacion desconocido y no medido.
- Nivel de soporte multilingue incierto: solo se declara ingles en los metadatos.
- El modelo deriva de un ajuste fino de terceros sobre una base tipo Qwen; la calidad y las garantias de la base pueden no haberse preservado.
- Licencia Apache 2.0 declarada, que permite uso comercial y modificacion con atribucion, pero la ausencia de documentacion impide verificar condiciones adicionales de los datos de entrenamiento.
- Lanzamiento reciente con 0 descargas y 0 likes: sin adopcion ni validacion externa conocida.
- Requiere verificacion propia de capacidades de vision, tool calling y estabilidad en produccion antes de adoptarlo.

## Enlaces
- Hugging Face: https://huggingface.co/parallaxlabs/parallax-2.6-plus
- Modelo base: https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes
