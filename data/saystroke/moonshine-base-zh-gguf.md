# Saystroke/moonshine-base-zh-gguf

## Resumen

Moonshine Base Chinese es una redistribución en formato GGUF del modelo de reconocimiento automático del habla (ASR) `moonshine-base-zh`, desarrollado originalmente por Moonshine AI y publicado en el Hub bajo el namespace `UsefulSensors`. La versión que nos ocupa ha sido convertida a GGUF y redistribuida sin modificaciones por el usuario Saystroke para su uso en la aplicación de transcripción local transcribe.cpp / Saystroke. El modelo está especializado exclusivamente en chino mandarín (`zh`) y su tarea es transcribir audio a texto.

Con 61.513.920 parámetros (aproximadamente 62 millones), el modelo es muy ligero y está pensado para inferencia local en CPU o GPU de consumo. La cuantización publicada es Q8_0, con un tamaño en disco de unos 77,5 MB, lo que permite ejecutarlo en prácticamente cualquier dispositivo. Su relevancia radica en ofrecer una alternativa abierta y de bajo coste computacional para transcripción en chino, aunque su licencia (Moonshine Community License) restringe el uso comercial sin registro previo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer para reconocimiento automático del habla (ASR), según el modelo base Moonshine |
| Parámetros totales | 61.513.920 (≈ 62 M) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (GGUF) |
| Idiomas soportados | chino (zh) |
| Licencia | moonshine-community-license (uso no comercial; requiere registro para uso comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base `moonshine-base-zh` forma parte de la familia Moonshine de modelos de reconocimiento del habla diseñados para transcripción eficiente en dispositivos locales. La información disponible en el Hub confirma que se trata de un modelo de 62 millones de parámetros orientado a ASR y especializado en chino. No se dispone de detalles sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de encoder/decoder), el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La versión GGUF redistribuida por Saystroke es una conversión directa del modelo publicado por Handy (`handy-computer/moonshine-base-zh-gguf`), que a su vez convierte el modelo original de UsefulSensors. La cuantización aplicada es Q8_0 (8 bits), lo que reduce el tamaño en disco a unos 77,5 MB sin una pérdida significativa de precisión frente al modelo en coma flotante original. El runtime declarado es transcribe.cpp.

## Capacidades

- Transcripción de audio a texto en chino mandarín (pipeline `automatic-speech-recognition`).
- Reconocimiento del habla optimizado para ejecución local en dispositivos de consumo.
- Inferencia vía el runtime transcribe.cpp y la aplicación Saystroke.
- No se ha documentado soporte para tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modos de "pensamiento" (etiquetas think).
- Capacidad multilingüe limitada: el modelo solo declara soporte para `zh`; no cubre otros idiomas.

## Casos de uso

- **Transcripción de reuniones y llamadas en chino**: el modelo puede convertir grabaciones de voz en chino a texto en local, sin enviar datos a servidores externos, lo que es adecuado para entornos con requisitos de privacidad.
- **Subtitulado de vídeo en chino**: dado su tamaño reducido (77,5 MB en disco), puede integrarse en pipelines de postproducción para generar subtítulos automáticos de contenido en mandarín con coste computacional mínimo.
- **Notas de voz en aplicaciones móviles o de escritorio**: su ligereza (62 M de parámetros, cuantización Q8_0) permite ejecutarlo en dispositivos de consumo, por ejemplo en apps de toma de notas que transcriben dictados en chino.
- **Accesibilidad para personas con discapacidad auditiva**: transcripción en tiempo casi real de conversaciones en chino en dispositivos locales para generar texto visible.
- **Procesamiento de archivos de audio en lote**: la baja huella de memoria permite procesar grandes volúmenes de grabaciones cortas en chino en CPU, integrándose en scripts o servicios de transcripción por lotes.
- **Integración en herramientas de desarrollo con transcribe.cpp**: al estar en formato GGUF y usar el runtime transcribe.cpp, puede incrustarse en aplicaciones de escritorio o CLI escritas en C/C++ que requieran transcripción local sin dependencias pesadas.

## Benchmarks y rendimiento

| Evaluación | Tasa de error de caracteres (CER) |
|---|---:|
| FLEURS · zh | 17,79% |

Los datos proceden de mediciones del autor de la conversión GGUF original (Handy) y no han sido reproducidos de forma independiente por Saystroke. CER más bajo indica mejor rendimiento.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo ocupa unos 77,5 MB en disco en Q8_0; el consumo de memoria adicional para el motor transcribe.cpp y los búferes de audio es reducido, por lo que cabe holgadamente en cualquier GPU de consumo.
- **GPU recomendadas**: no se especifican; por su tamaño, el modelo puede ejecutarse en CPU y en GPUs de gama baja (por ejemplo, GTX 1050, RTX 3050) sin problemas.
- **Adecuación a GPU de consumo**: sí, en cualquier GPU de consumo actual; el cuello de botella será el motor de inferencia, no el modelo.
- **Opciones de despliegue**: transcribe.cpp (runtime declarado); la aplicación Saystroke como cliente; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-base-zh-gguf (este modelo) | 62 M | no disponible | CER zh FLEURS 17,79% (medición no reproducida por Saystroke) | moonshine-community-license (no comercial sin registro) | GGUF en Hugging Face |
| moonshine-ai/moonshine-base-zh (original) | 62 M | no disponible | no disponible en esta ficha | moonshine-community-license | Hugging Face |
| handy-computer/moonshine-base-zh-gguf | 62 M | no disponible | CER zh FLEURS 17,79% (fuente de la medición) | moonshine-community-license | GGUF en Hugging Face |

No se dispone de datos de otros modelos ASR comparables (por ejemplo, Whisper) en la información proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- **Idioma único**: el modelo solo está especializado en chino (`zh`); no se debe asumir soporte para otros idiomas.
- **Licencia**: la uso se rige por la Moonshine Community License; el uso comercial no está permitido sin cumplir los requisitos de registro y elegibilidad. La licencia del modelo es independiente de la licencia MIT de la aplicación Saystroke.
- **Sin pruebas independientes**: Saystroke declara explícitamente que no ha reproducido los resultados del benchmark; la CER de 17,79% en FLEURS zh proviene del autor de la conversión GGUF original (Handy).
- **Riesgo de alucinación**: no hay datos específicos en la información disponible sobre tasa de alucinación o errores en condiciones de ruido; tratándose de un modelo ASR pequeño, se recomienda validar la salida en producción.
- **Sesgos**: no se dispone de información sobre sesgos o cobertura de acentos o variantes dialectales del chino.
- **Detalles de arquitectura y entrenamiento escasos**: no se ha publicado información sobre longitud de contexto, datos de entrenamiento ni técnicas de ajuste.
- **Uso en producción**: al depender de transcribe.cpp y de una licencia no comercial, es necesario revisar la elegibilidad comercial y las dependencias antes de desplegar el modelo en producción.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Saystroke/moonshine-base-zh-gguf
- Modelo base original: https://huggingface.co/UsefulSensors/moonshine-base-zh
- Conversión GGUF original (Handy): https://huggingface.co/handy-computer/moonshine-base-zh-gguf
- Modelo original de Moonshine: https://huggingface.co/moonshine-ai/moonshine-base-zh
- Catálogo de modelos de habla de Saystroke: https://huggingface.co/Saystroke/speech-models
- Licencia: https://huggingface.co/Saystroke/moonshine-base-zh-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-base-zh-gguf/blob/main/NOTICE
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-base-zh-gguf/resolve/main/moonshine-base-zh-Q8_0.gguf?download=true
