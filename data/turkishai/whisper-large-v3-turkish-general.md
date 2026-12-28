# turkishai/whisper-large-v3-turkish-general

## Resumen

Whisper large v3 Turkish General (M1) es un ajuste fino del modelo de reconocimiento automático del habla `openai/whisper-large-v3` especializado en turco general, desarrollado por el equipo TurkMedSTT y republicado por la organización turkishai en Hugging Face. Resuelve el problema de la transcripción precisa de habla turca cotidiana, donde el modelo base de OpenAI presenta una tasa de error notablemente superior.

La adaptación se realizó mediante LoRA sobre aproximadamente 140 horas de habla turca equilibrada procedente de Common Voice, ISSAI y OpenSLR, con los adaptadores fusionados posteriormente en los pesos del modelo base. El resultado es un checkpoint completo en formato `transformers` con licencia Apache 2.0 y orientado a la investigación en ASR en turco.

Su relevancia radica en que forma parte de un diseño experimental controlado (ablación M0/M1/M2) que permite medir de forma aislada el efecto de añadir datos médicos sintéticos al ajuste en turco, además de ofrecer una mejora medible frente al modelo base en condiciones de habla real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3`, un transformer encoder-decoder diseñado para reconocimiento automático del habla, y lo adapta mediante LoRA con los módulos objetivo `q_proj` y `v_proj`, rango `r=64`, `alpha=128` y dropout `0.05`, con una tasa de aprendizaje de `1e-4` durante 1 época. Los adaptadores se fusionaron en el modelo base, por lo que el repositorio contiene el checkpoint completo más los ficheros del procesador.

Los datos de entrenamiento consisten en aproximadamente 140 horas de conversación turca general y equilibrada procedente de Common Voice, ISSAI y OpenSLR. La receta de preparación de datos (fuentes, licencias, reglas de limpieza, recuentos y reproducción) está publicada en el repositorio de GitHub del proyecto. No se reporta entrenamiento con RLHF ni DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla en turco (transcripción de audio a texto).
- Optimizado para habla turca cotidiana y no médica.
- Inferencia en la librería `transformers` con la pipeline `automatic-speech-recognition`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se reportan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.
- El entrenamiento no cubre diálogo multilingüe ni traducción más allá de lo que el modelo base pueda aportar.

## Casos de uso

- Transcripción de conversaciones cotidianas en turco: el ajuste sobre habla general reduce el WER de 0.1213 del modelo base a 0.0792 en 320 clips reales, lo que lo hace adecuado para transcribir entrevistas, llamadas o audios de usuarios en turco.
- Generación de subtítulos para contenido en turco: con la API de `transformers` se puede procesar audio fragmentado y emitir transcripciones listas para subtitulado, aprovechando el CER bajo (0.0226) en la preservación de caracteres turcos.
- Investigación en ASR: el modelo forma parte de una ablación controlada (M0/M1/M2) y comparte base con el modelo médico M2, por lo que sirve como línea base reproducible para estudiar el efecto de datos especializados.
- Evaluación de calidad de datos de habla: al estar entrenado con Common Voice, ISSAI y OpenSLR, puede utilizarse para localizar patrones de error sistemáticos (por ejemplo, la pérdida de la negación verbal) en los propios datos de entrenamiento.
- Integración en pipelines de descubrimiento de contenido: transcripción masiva de audio turco para indexación y búsqueda, dado que el modelo se carga con `transformers` y es compatible con endpoints.
- Sistemas de accesibilidad: generación de texto en directo o diferido para contenido hablado en turco destinado a personas con discapacidad auditiva, siempre que se valide la latencia en el despliegue elegido.
- Análisis de llamadas o grabaciones en atención al cliente: transcripción de audio en turco para extracción posterior de información, con la precaución de que no existe una métrica específica para dominios ruidosos frente a los 320 clips de evaluación.
- Evaluación comparativa en benchmarking de ASR turco: puede servir como referencia frente al dataset público `turkmedstt/turkish-asr-benchmark`, que cubre 20 modelos y 1.060 clips en turco.

## Benchmarks y rendimiento

Resultados declarados por el autor en 320 clips reales de turco no médico (media macro por clip):

| Modelo | WER | CER |
|---|---:|---:|
| M0 `openai/whisper-large-v3` | 0.1213 | 0.0546 |
| M1 (este modelo, general turco) | 0.0792 | 0.0226 |
| M2 (general + médico) | 0.0795 | 0.0228 |

Las métricas declaradas en el model-index están marcadas como `verified: false`. Los resultados no garantizan el mismo rendimiento en todas las condiciones de grabación: el micrófono, el acento, la velocidad del habla y el ruido de fondo pueden modificar la distribución de errores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3.1 GB, pero el recuento de parámetros no se ha podido verificar y no debe inferirse.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face. No se confirma soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Entrenamiento adicional | WER (turco general) | CER | Licencia |
|---|---|---|---|---|---|
| M0 `openai/whisper-large-v3` | — | Ninguno | 0.1213 | 0.0546 | Apache 2.0 (según la familia Whisper) |
| M1 (este modelo) | whisper-large-v3 | ~140 h turco general (LoRA) | 0.0792 | 0.0226 | Apache 2.0 |
| M2 `turkmedstt/whisper-large-v3-turkish-medical` | whisper-large-v3 | Turco general + médico sintético | 0.0795 | 0.0228 | no disponible |

La comparativa se limita a los miembros de la misma familia de ablación; no se dispone de datos de otros modelos de ASR turco en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- La evaluación se realiza sobre 320 clips reales no médicos; el rendimiento en ruido, acentos fuertes, velocidad alta o dominio médico no está garantizado.
- Se señala expresamente un fallo conocido: la pérdida de la partícula de negación verbal en algunos ejemplos de la familia de datos de entrenamiento (por ejemplo, transcribir «kapattım» donde se dijo «kapatmadım»), lo que puede invertir el sentido de una frase.
- El modelo está entrenado solo para turco; el multilingüismo del modelo base no se garantiza tras el ajuste.
- No se reportan sesgos específicos ni tasas de alucinación medidas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el modelo en el dominio concreto antes de producción.
- Este repositorio es una copia con los pesos originales de `turkmedstt/whisper-large-v3-turkish-general`; para citas debe usarse la versión original.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/whisper-large-v3-turkish-general
- Modelo original: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general
- Revisión de referencia: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general/tree/ec03ccfcedc0cc1c553b47a607086f2bd7a386b2
- Modelo médico M2: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-medical
- Modelo base: openai/whisper-large-v3 (en Hugging Face)
- Dataset de benchmark: https://huggingface.co/datasets/turkmedstt/turkish-asr-benchmark
- Dataset relacionado: https://huggingface.co/datasets/ysdede/commonvoice_17_tr_fixed
- Receta de datos: https://github.com/muhammedkumcu/turkmedstt/blob/main/docs/DATA_PIPELINE.md
- Tarjeta de prueba: https://turkishai-blog.static.hf.space/kartlar/whisper-large-v3-turkish-general.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Otros modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
