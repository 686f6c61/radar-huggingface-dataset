# Omni-Reason/Omni-Reason-1

## Resumen

Omni-Reason-1 es un modelo generativo de vídeo a vídeo de 13.125 millones de parámetros (13.124.889.728, según los metadatos del Hub) desarrollado por Omni-Reason. Su interfaz es unificada: recibe un vídeo de entrada, una instrucción en lenguaje natural y, opcionalmente, medios de referencia, y devuelve un vídeo como respuesta a la tarea solicitada. El objetivo declarado es cubrir más de 300 tareas de visión por computador (el benchmark Omni-Reason-Bench abarca 340 tipos de tarea) con un único modelo, en lugar de un modelo por tarea.

El modelo se ha entrenado sobre un subconjunto de 170 tareas de Omni-Reason-Data, un conjunto de datos también publicado por el equipo. Se distribuye en formato Diffusers (`OmniReasonPipeline`) con pesos en `safetensors` en precisión bfloat16, con un tamaño de repositorio de 56,1 GB. La etiqueta de pipeline en el Hub es `video-to-video` y la licencia es `other`, con acceso alojado gratuito únicamente para investigación no comercial.

Es relevante ahora porque propone una alternativa a la fragmentación actual de pipelines de visión (detección, segmentación, seguimiento, edición, restauración, etc.) mediante una sola arquitectura generativa con instrucciones, y porque publica de forma abierta pesos, datos, benchmark y código de entrenamiento e inferencia, incluyendo soporte para Trainium2 (Neuron) y CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo generativo de vídeo a vídeo; el Hub indica 13B en el transformer de generación y pipeline `diffusers:OmniReasonPipeline`) |
| Parámetros totales | 13.124.889.728 (aproximadamente 13,125 mil millones); el recuento corresponde solo al transformer de generación, sin codificadores de texto ni componentes auxiliares |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | `other` (licencia personalizada; acceso alojado gratuito solo para investigación no comercial) |
| Formato de pesos | `safetensors` (shards en `transformer/`, bfloat16) y compatible con `diffusers` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de backbone, mecanismo de atención, tokenizador de vídeo o diseño del condicionamiento multimodal). Lo que sí se especifica es que el componente generativo es un transformer de 13.124.889.728 parámetros almacenado en shards bfloat16 dentro de `transformer/`, que se integra en Diffusers mediante el pipeline `OmniReasonPipeline`, y que el modelo consume vídeo, instrucción textual y medios de referencia opcionales para producir un vídeo de salida. Los codificadores de texto y el resto de componentes auxiliares quedan fuera de ese recuento de parámetros.

El entrenamiento se realizó sobre un subconjunto de 170 tareas de Omni-Reason-Data, dentro de un benchmark que abarca 340 tipos de tareas visuales. No se dispone de datos sobre número de tokens o clips, composición del dataset, ni sobre si se aplicaron etapas de RLHF o DPO. El repositorio de GitHub del proyecto incluye código de entrenamiento (`training/`) y guías de ejecución para Trainium2/Neuron y para GPU NVIDIA con CUDA.

## Capacidades

- Generación de vídeo condicionada por instrucción: dado un vídeo de entrada y un prompt, produce un vídeo de respuesta.
- Cobertura de tareas de visión por computador: el modelo se entrenó sobre 170 tareas del conjunto Omni-Reason-Data y el benchmark asociado declara 340 tipos de tarea.
- Condicionamiento con medios de referencia opcionales además del vídeo y la instrucción.
- Interfaz unificada multitarea: una misma entrada (vídeo + instrucción + referencia) sirve para tareas visuales distintas, sin cabeceras específicas por tarea.
- Integración con el ecosistema Diffusers mediante `OmniReasonPipeline`.
- Ejecución en dos backends: Trainium2 mediante Neuron y GPU NVIDIA mediante CUDA, en entornos separados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el Hub no lista idiomas.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Edición de vídeo guiada por instrucciones: el operador sube un clip y describe el cambio deseado; el modelo devuelve el vídeo editado. Es adecuado porque la interfaz vídeo + instrucción + referencia es exactamente la que expone el pipeline.
- Restauración y mejora de material audiovisual: corrección de defectos, ruido o calidad sobre clips existentes, usando el vídeo original como entrada y una instrucción de tarea.
- Anotación visual asistida: generación de representaciones de salida para tareas de visión sobre un clip (el modelo pasa 101 de las 170 tareas principales del benchmark Omni-Reason-Bench), útil en pipelines de etiquetado previo.
- Prototipado de pipelines de visión unificados: sustituir varios modelos especializados por un único punto de entrada con prompt, reduciendo la superficie de integración en fase de investigación.
- Evaluación comparativa de tareas visuales: emplear el checkpoint como referencia sobre Omni-Reason-Bench para medir la cobertura de tareas de un sistema propio.
- Investigación académica en generación de vídeo condicionada: pesos abiertos, código de entrenamiento y guía de ejecución en Trainium2 y CUDA permiten reproducir y afinar el modelo sobre dominios propios.
- Experimentación con hardware no NVIDIA: el soporte de Trainium2/Neuron permite desplegar el modelo en una sola instancia de Trainium2, algo poco habitual en modelos de vídeo de este tamaño.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Omni-Reason-Bench (Main) | 101 de 170 tareas superadas | Una tarea se considera superada con al menos tres muestras explícitas correctas según el criterio del autor |

No se han publicado en la información disponible resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparativas cuantitativas frente a modelos de vídeo de terceros.

## Requisitos de hardware

- Primera ejecución en Trainium: una única chip Trainium2.
- Primera ejecución en CUDA: al menos 48 GB de VRAM y 64 GiB de RAM de host, según los ejemplos oficiales.
- VRAM estimada para inferencia: no disponible de forma oficial; los ejemplos CUDA exigen un mínimo de 48 GB, lo que sitúa al modelo fuera de GPUs de consumo de gama alta con 24 GB en su configuración publicada en bfloat16.
- GPU recomendadas: no disponible; el requisito documentado de 48 GB encaja con GPUs de centro de datos (A100 80 GB, H100 80 GB, L40S 48 GB o superiores).
- ¿Cabe en GPU de consumo?: no en los tamaños habituales de 16-24 GB según el mínimo declarado; no se documentan cuantizaciones que redujeran ese requisito.
- Opciones de despliegue: Diffusers con `OmniReasonPipeline`; guía CUDA para GPU NVIDIA y guía Trainium/Neuron; API y CLI documentadas en la plataforma del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificables en la información proporcionada para comparar Omni-Reason-1 con alternativas concretas de la misma categoría (modelos de vídeo a vídeo de tamaño comparable). Los resultados de búsqueda encontrados corresponden a productos sin relación con este modelo (Omni Analytics y un producto de vídeo denominado Omni de otra compañía) y no aportan cifras comparables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Reason-1 | 13,125 B (transformer de generación) | No disponible | 101/170 tareas en Omni-Reason-Bench | `other` (uso comercial restringido) | Pesos abiertos en Hugging Face; acceso alojado gratuito solo para investigación no comercial |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia es `other`: hay que revisar el texto completo antes de cualquier uso comercial, ya que el acceso alojado gratuito está limitado explícitamente a investigación no comercial.
- Los datos de idiomas no están publicados; se desconoce el soporte multilingüe de las instrucciones.
- No se documenta la longitud de contexto ni la duración máxima de vídeo soportada, dato crítico para planificar cargas en producción.
- El recuento de 13.124.889.728 parámetros cubre solo el transformer de generación; los codificadores de texto y componentes auxiliares añaden memoria y latencia no cuantificadas.
- Riesgo de alucinación visual: al ser un modelo generativo que produce vídeo como respuesta, las salidas pueden presentar detalle inventado o inconsistente respecto del vídeo de entrada; no se documentan métricas de fidelidad.
- La métrica principal del autor exige al menos tres muestras explícitas correctas por tarea, por lo que los 101/170 no equivalen a una precisión por muestra.
- Requisito mínimo declarado de 48 GB de VRAM y 64 GiB de RAM de host para los ejemplos CUDA, lo que restringe el despliegue a infraestructura de centro de datos o a Trainium2.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), por lo que no existe una vía documentada para reducir el consumo de memoria.
- No se han publicado sesgos conocidos ni evaluación de robustez; el modelo llega con fecha de creación 2026-11-25 y actualización 2026-12-30, con 232 descargas y 25 likes, lo que indica una validación comunitaria todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Omni-Reason/Omni-Reason-1
- Sitio web del proyecto: https://omni-reason.com/
- Paper: https://omni-reason.com/paper
- Repositorio GitHub: https://github.com/hokindeng/omni-reason
- Arquitectura del modelo: https://github.com/hokindeng/omni-reason/tree/main/model
- Entrenamiento: https://github.com/hokindeng/omni-reason/tree/main/training
- Guía en Trainium: https://github.com/hokindeng/omni-reason/blob/main/model/trainium.md
- Guía en GPU (CUDA): https://github.com/hokindeng/omni-reason/blob/main/model/cuda.md
- Plataforma: https://platform.omni-reason.com/
- Datos: https://platform.omni-reason.com/data
- Benchmark: https://platform.omni-reason.com/bench
- API y CLI: https://platform.omni-reason.com/api
- Registro en la plataforma: https://platform.omni-reason.com/register
- Créditos de medios: https://huggingface.co/Omni-Reason/Omni-Reason-1/blob/main/media/CREDITS.md
