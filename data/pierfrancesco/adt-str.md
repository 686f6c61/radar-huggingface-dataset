# Pierfrancesco/adt-str

## Resumen

ADT_STR es un modelo de transcripción automática de batería (automatic drum transcription, ADT) publicado en Hugging Face por el usuario Pierfrancesco. Su función es convertir una señal de audio musical en una representación simbólica de los eventos de percusión, materializada en un fichero MIDI. Se distribuye como un paquete autocontenido que incluye la clase `ADTTranscriber`, con la que se puede invocar directamente la transcripción sobre ficheros WAV, listas de ficheros o lotes de tensores preprocesados.

El repositorio contiene tres variantes del modelo (`setting-tau-0.4`, `setting-tau-0.6` y `setting-tau-0.8`), cada una con 69.000.824 parámetros según la model card, mientras que el recuento de safetensors del repo completo asciende a 72.279.800 parámetros. La variante por defecto es `setting-tau-0.8`. El sufijo "tau" sugiere un umbral de decisión configurable para la detección de eventos, aunque la model card no documenta su significado exacto.

El modelo se enmarca en el campo de music information retrieval (MIR) y está etiquetado como compatible con endpoints de Hugging Face e integrable en la librería transformers. Es relevante para flujos de producción musical, análisis de audio y generación de partituras de batería, un nicho con pocos modelos abiertos de este tamaño y con esta facilidad de integración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio etiquetado como `adt_model`; no se documenta la topología interna) |
| Parámetros totales | 72.279.800 (repo completo, safetensors); 69.000.824 por variante según la model card |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tarea de audio, independiente del idioma) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Variantes | `setting-tau-0.4`, `setting-tau-0.6`, `setting-tau-0.8` (por defecto) |
| Entrada | audio WAV, listas de rutas o lotes de tensores con `sample_rate` y `lengths` |
| Salida | fichero MIDI y previsualización de audio |
| Frecuencia de muestreo de ejemplo | 24.000 Hz (según el ejemplo de la model card) |
| Tamaño del repo | 0,9 GB |
| Descargas | 291 |
| Likes | 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. El tag `adt_model` y la librería `transformers` indican que se trata de un modelo de audio implementado como módulo de transformers, probablemente con un codificador de espectrograma o de forma de onda seguido de una cabeza de detección de eventos por clase de percusión. No se especifica si emplea atención, convoluciones o una combinación híbrida.

Tampoco se documentan los datos de entrenamiento: no hay información sobre el número de horas de audio, la composición del dataset, el tipo de anotaciones (onset, clase de instrumento, velocity) ni si se aplicaron técnicas de ajuste fino supervisado, destilación o aumentación de datos. Las tres variantes `tau` parecen corresponder a distintos umbrales de decisión sobre el mismo modelo base, dado que comparten el mismo número de parámetros (69.000.824), pero la model card no explica el procedimiento de entrenamiento ni la relación exacta entre variantes.

## Capacidades

- Transcripción automática de batería: convierte audio musical en eventos de percusión representados en MIDI.
- Procesamiento por lotes: acepta una lista de rutas de audio o un tensor por lotes con longitudes válidas, lo que permite transcribir varios temas en una sola llamada.
- Control de umbral de detección: las variantes `tau-0.4`, `tau-0.6` y `tau-0.8` permiten ajustar la sensibilidad del detector de eventos.
- Previsualización de audio: el método `play` genera un WAV de previsualización a partir del MIDI transcrito.
- Integración con transformers y con endpoints de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de música ni modo de razonamiento explícito.

## Casos de uso

- Producción musical asistida: un estudio puede transcribir las pistas de batería de una grabación a MIDI para editarlas, cuantizarlas o sustituir los samples por instrumentos virtuales, usando la variante `tau-0.8` para una detección conservadora de eventos.
- Análisis musicológico y educativo: transcripción de patrones rítmicos para su estudio, comparación entre interpretaciones o generación de partituras de batería a partir de grabaciones.
- Creación de datasets MIR: procesamiento por lotes de grandes colecciones de audio para generar anotaciones MIDI de percusión que alimenten otros modelos o sistemas de recomendación musical.
- Sincronización audio-MIDI en DAWs: integración del modelo en un plugin o script que genere regiones MIDI alineadas con la pista de batería original, facilitando la edición no destructiva.
- Remezcla y sustitución de batería: extracción de la partitura de percusión para reemplazar el sonido original por otra librería de samples manteniendo la interpretación rítmica.
- Investigación en transcripción automática: uso de las tres variantes `tau` como línea base reproducible para comparar umbrales de decisión y estudiar el compromiso entre precisión y recall en detección de eventos.
- Prototipado rápido en endpoints: al ser compatible con endpoints de Hugging Face, permite desplegar un servicio de transcripción sin infraestructura propia para demos o validación con usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 69-72 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,28 GB; en fp16 alrededor de 0,14 GB. El consumo real depende del tamaño de los buffers de audio y del procesamiento por lotes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para el modelo; una RTX 3060, RTX 4060 o superior permite procesar lotes grandes con holgura. Para despliegues de alto throughput, A100 o H100 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para audios de duración moderada.
- Opciones de despliegue: el paquete se carga mediante `ADTTranscriber.from_pretrained`; es compatible con endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. El procesamiento por lotes con tensores preprocesados sugiere que el throughput escala con el tamaño del lote, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADT_STR | 69-72 M | Transcripción de batería a MIDI | no aplica | no disponible | Hugging Face, 291 descargas |
| Modelos ADT académicos (p. ej. ADTOF, omnizart) | no disponible en esta ficha | Transcripción de batería | no aplica | habitualmente código abierto | Repositorios de investigación |
| Modelos de transcripción musical general (p. ej. MT3, YourMT3) | no disponible en esta ficha | Transcripción multi-instrumento | no aplica | variable | Repositorios de investigación |

No se dispone de datos verificados de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de integrarlo en producción.
- No se documentan sesgos conocidos, pero al ser un modelo de transcripción musical, su rendimiento puede degradarse en géneros, grabaciones o configuraciones de batería poco representadas en los datos de entrenamiento.
- Riesgo de alucinación de eventos: pueden aparecer notas espurias o faltar golpes en pasajes con percusión densa, ruido o instrumentos superpuestos.
- No hay información sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de estilos ni la calidad de las anotaciones.
- El modelo está orientado exclusivamente a audio de percusión; no transcribe melodía, armonía ni voz.
- La model card no especifica la topología ni el preprocesado requerido más allá de la frecuencia de muestreo de ejemplo (24.000 Hz), lo que dificulta la reproducibilidad.
- El repo tiene pocas descargas (291) y ningún like, señal de validación comunitaria limitada.
- No se documentan garantías de estabilidad de la API entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pierfrancesco/adt-str
- Repositorio de origen citado en la model card: no disponible (la model card menciona "this repository" sin enlace)
- Paper: no disponible
- Blog o demo: no disponible
