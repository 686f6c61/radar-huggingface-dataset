# turkish-sa-asr/bitig-large-v1.0-ct2

## Resumen

Bitig Large 1.0 (CTranslate2) es la conversión al formato CTranslate2 del modelo de reconocimiento automático de voz Bitig Large 1.0, desarrollado por el colectivo turkish-sa-asr. Se trata de un ajuste fino de whisper-large-v3 especializado en turco, entrenado exclusivamente con datos con licencia comercial, lo que lo hace apto para uso empresarial sin las restricciones habituales de los corpus de audio públicos. Esta versión concreta existe para que faster-whisper pueda cargar el modelo directamente por su nombre desde Hugging Face.

El modelo resuelve el problema de la transcripción de voz en turco con mayor precisión que whisper-large-v3 original, con mejoras de entre 0,11 y 1,36 puntos absolutos de WER según el conjunto de evaluación. Los pesos se distribuyen en float16 y el repositorio ocupa 3,1 GB, lo que refleja el tamaño del codificador-decodificador de whisper-large (aproximadamente 1.550 millones de parámetros).

Es relevante ahora porque combina una licencia Apache-2.0 con un origen de datos limpio a nivel comercial, algo poco frecuente en modelos ASR ajustados sobre Common Voice u otros corpus con cláusulas restrictivas. La integración con faster-whisper permite desplegarlo con una latencia baja en GPU y en CPU mediante cuantización int8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parámetros totales | aproximadamente 1.550 millones (heredados de whisper-large-v3) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, propia de Whisper) |
| Tipos de cuantización | float16 (pesos publicados); int8 disponible en tiempo de ejecución vía CTranslate2 |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con atención multi-cabeza, espectrogramas mel de 128 canales como entrada y decodificación autorregresiva de tokens de texto. El modelo base se ha ajustado fino sobre whisper-large-v3, manteniendo la estructura y el tokenizador multilingüe originales pero especializando la salida en turco.

El detalle clave del entrenamiento es la restricción del corpus: solo se emplearon datos con licencia comercial, lo que permite redistribuir el modelo bajo Apache-2.0 sin arrastrar las cláusulas de Common Voice u otros conjuntos con términos restrictivos. La model card no especifica el número de tokens de audio ni la composición exacta del dataset; esa información se remite a la model card principal y al repositorio de GitHub del proyecto. No se documenta en la información disponible si hubo RLHF, DPO ni otras fases de alineación posteriores al ajuste supervisado.

## Capacidades

- Transcripción de voz a texto en turco, con detección automática de idioma desactivable mediante el parámetro `language="tr"`.
- Generación de marcas de tiempo por segmento (desactivables con `without_timestamps=True` para reducir latencia).
- Decodificación con búsqueda por haz (`beam_size`) configurable, lo que permite ajustar precisión frente a velocidad.
- Procesamiento por lotes y en streaming mediante faster-whisper sobre CTranslate2.
- Ejecución en GPU con float16 y en CPU con int8.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe limitada al turco; no se documenta soporte fiable de otros idiomas en esta especialización.

## Casos de uso

- Subtitulado automático de vídeo en turco: el modelo genera transcripciones con marcas de tiempo por segmento, adecuadas para flujos de subtitulado en plataformas de contenido, con la ventaja de una licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.
- Transcripción de reuniones y llamadas de empresa: al ejecutarse con faster-whisper en GPU o CPU int8, puede integrarse en servicios internos de actas automáticas para equipos turcoparlantes, con WER de 4,69 en FLEURS tr como referencia de calidad en audio limpio.
- Análisis de medios de comunicación: el WER de 10,16 en MediaSpeech tr lo hace viable para indexar y buscar contenido audiovisual periodístico en turco, aunque con revisión humana en pasajes con ruido.
- Procesamiento de sesiones parlamentarias: el modelo reporta 9,48 WER en el conjunto de parlamento turco, por lo que sirve para digitalizar y buscar actas oficiales con un pipeline de postproceso y corrección.
- Atención al cliente basada en voz: transcripción de llamadas entrantes para su clasificación y enrutamiento, aprovechando la baja latencia de CTranslate2 en GPU y la posibilidad de desplegar en CPU con int8 cuando no hay acelerador disponible.
- Investigación lingüística y corpus orales: generación de transcripciones a escala para estudios de turco hablado, con la advertencia de marcar las salidas como generadas por máquina cuando se deriven de datos de Common Voice 27, según los términos citados en la model card.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en aplicaciones y servicios en turco.

## Benchmarks y rendimiento

Resultados de WER reportados en la model card, evaluados con `language="tr"`, `beam_size=5` y `without_timestamps=True`, comparados con whisper-large-v3 en la misma ejecución:

| Conjunto de evaluación | Bitig Large 1.0 | whisper-large-v3 |
|---|---|---|
| FLEURS tr | 4,69 | 6,05 |
| Common Voice 17 tr | 6,09 | 7,90 |
| Parlamento turco | 9,48 | 9,59 |
| MediaSpeech tr | 10,16 | 11,21 |

La mejora es consistente en los cuatro conjuntos, con la mayor diferencia en FLEURS tr (1,36 puntos absolutos) y la menor en el corpus parlamentario (0,11 puntos).

## Requisitos de hardware

- VRAM estimada en float16: en torno a 3-4 GB para los pesos más memoria de trabajo; el repositorio pesa 3,1 GB.
- VRAM estimada en int8: aproximadamente 1,5-2 GB, lo que permite ejecución en CPU sin GPU dedicada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para float16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 para despliegues de alto throughput con lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 y superiores con float16, y en GPUs con 4 GB o menos usando int8.
- Opciones de despliegue: faster-whisper (vía CTranslate2), con `device="cuda"` y `compute_type="float16"`, o `compute_type="int8"` en CPU. Requiere `pip install faster-whisper "av<19"`, ya que PyAV 19 rompe faster-whisper 1.2.1.
- Latencia y throughput: no se han publicado cifras de latencia o throughput en la información disponible; dependen del hardware, del tamaño de lote y del `beam_size` configurado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | WER FLEURS tr |
|---|---|---|---|---|---|
| Bitig Large 1.0 (CTranslate2) | ~1.550 M | 30 s por segmento | tr | Apache-2.0 | 4,69 |
| whisper-large-v3 | ~1.550 M | 30 s por segmento | multilingüe | MIT (según el repositorio original de OpenAI) | 6,05 |
| whisper-large-v3-turbo | ~809 M | 30 s por segmento | multilingüe | MIT (según el repositorio original de OpenAI) | no disponible |

Frente a whisper-large-v3, Bitig ofrece mejor WER en turco a costa de perder cobertura multilingüe. Frente a whisper-large-v3-turbo, el modelo de OpenAI es más ligero y rápido pero no está especializado en turco; no se dispone de cifras comparativas de WER para turbo en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en turco: no debe esperarse calidad aceptable en otros idiomas, a diferencia de whisper-large-v3.
- Riesgo de alucinación en pasajes de audio con ruido, música o silencios largos, comportamiento heredado de la familia Whisper; conviene aplicar umbrales de confianza y revisión humana en producción.
- Sesgos potenciales derivados del corpus de entrenamiento: no se detalla su composición demográfica ni geográfica, por lo que pueden aparecer diferencias de precisión entre variedades dialectales del turco.
- La model card indica que los términos de Common Voice 27 piden marcar como generadas por máquina las transcripciones que usen sus datos; hay que aplicar esa marca en las salidas cuando corresponda.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el fichero NOTICE y la atribución correspondiente.
- Dependencia de versión: PyAV 19 rompe faster-whisper 1.2.1, por lo que el despliegue debe fijar `av<19`.
- No se documentan resultados de benchmarks más allá de los cuatro conjuntos citados, ni cifras de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0-ct2
- Modelo base: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Repositorio del proyecto: https://github.com/Coflazo/turkish-sa-asr
