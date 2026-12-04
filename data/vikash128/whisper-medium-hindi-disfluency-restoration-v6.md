# vikash128/whisper-medium-hindi-disfluency-restoration-v6

## Resumen

El modelo `vikash128/whisper-medium-hindi-disfluency-restoration-v6` es un ajuste fino de `openai/whisper-medium` desarrollado por el usuario vikash128 para una tarea poco habitual dentro del reconocimiento automático del habla (ASR): la restauración de disfluencias en hindi. En lugar de transcribir audio a texto limpio, el modelo recibe como prompt la transcripción limpia junto con el audio y genera la transcripción literal, incluyendo muletillas y vacilaciones. Esto invierte el flujo convencional del ASR y resulta útil para tareas de anotación lingüística, evaluación de sistemas de limpieza de texto o generación de datos sintéticos de habla espontánea.

El modelo se construye sobre la arquitectura encoder-decoder transformer de Whisper medium, con 763.857.920 parámetros totales (unos 764 millones) y un repositorio de 3,1 GB en formato safetensors. Está especializado exclusivamente en hindi (`hi`) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada pero específica: cubre un nicho (restauración de disfluencias) que la mayoría de modelos ASR no abordan, y lo hace sobre un idioma con relativamente pocos recursos ajustados. La model card es extremadamente escueta y no aporta detalles sobre datos de entrenamiento, métricas ni metodología más allá de la fórmula de prompting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper medium usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Whisper) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un transformer encoder-decoder con atención estándar, entrenado originalmente por OpenAI para transcripción multilingüe sobre ventanas de audio de 30 segundos. El ajuste fino mantiene esa estructura y modifica el comportamiento del decoder mediante prompting condicionado: se le pasa la transcripción limpia como contexto previo (etiquetas `startofprev` y secuencia de control de Whisper con idioma `hi`, tarea `transcribe` y `notimestamps`) junto con el audio, y el modelo genera la versión literal con disfluencias.

La model card no especifica el volumen de datos de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni detalles sobre el corpus hindi utilizado. Tampoco se documentan innovaciones técnicas adicionales más allá de la estrategia de prompting invertido. El identificador "DLP 26T3 NPPE-2" que aparece en la model card no se explica en la información disponible.

## Capacidades

- Generación de transcripciones literales en hindi a partir de audio, incluyendo muletillas y disfluencias.
- Restauración de disfluencias: dado un texto limpio y su audio correspondiente, reconstruye la versión verbalizada.
- Transcripción ASR condicionada por prompt de texto previo (prompting con `startofprev`).
- Especialización monolingüe en hindi; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio más allá del ASR ni modo thinking.

## Casos de uso

- Anotación lingüística de corpus orales: el modelo permite generar transcripciones literales con disfluencias a partir de grabaciones y sus transcripciones limpias, acelerando la creación de corpus anotados para estudios de habla espontánea en hindi.
- Evaluación de sistemas de limpieza de texto: sirve como generador de pares (texto limpio, texto con disfluencias) para probar y comparar modelos de normalización o puntuación.
- Generación de datos sintéticos de habla espontánea: al invertir el proceso, se pueden producir versiones verbatim de textos limpios para aumentar datasets de entrenamiento de otros sistemas ASR.
- Investigación en psicolingüística: facilita el análisis de patrones de vacilación y muletillas en hindi a escala, al automatizar la restauración de disfluencias sobre grandes volúmenes de audio.
- Preprocesado para sistemas de subtitulado: permite disponer de dos versiones (limpia y literal) de una misma grabación para distintos fines editoriales o de accesibilidad.
- Docencia y evaluación de ASR: útil como referencia para medir cuánta información de disfluencias pierden los sistemas ASR convencionales al transcribir hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,5-2 GB para los pesos (764 M de parámetros), más overhead de activaciones y del encoder de audio; en la práctica, 4-6 GB suele ser suficiente.
- En cuantización de 8 bits o 4 bits, la huella de pesos baja aproximadamente a 0,8 GB y 0,4 GB respectivamente, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para inferencia cómoda; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más.
- Opciones de despliegue: transformers (con `WhisperForConditionalGeneration`), vLLM no aplica de forma nativa a Whisper, llama.cpp no soporta Whisper de forma estándar; alternativas habituales son faster-whisper y WhisperX para inferencia optimizada, aunque la estrategia de prompting con `startofprev` requiere verificar compatibilidad.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| vikash128/whisper-medium-hindi-disfluency-restoration-v6 | 764 M | 30 s (Whisper) | hi | Apache 2.0 | Restauración de disfluencias en hindi |
| openai/whisper-medium | 764 M | 30 s | multilingüe | Apache 2.0 | ASR multilingüe |
| openai/whisper-small | 244 M | 30 s | multilingüe | Apache 2.0 | ASR multilingüe (menor precisión) |
| Modelos ASR hindi especializados (p. ej. fine-tunes de Whisper o IndicWhisper) | variable | 30 s | hi | variable | ASR en hindi sin restauración de disfluencias |

La comparativa directa con alternativas de restauración de disfluencias en hindi no está disponible en la información proporcionada; no se conocen modelos públicos equivalentes en esta tarea concreta.

## Limitaciones y advertencias

- La model card es muy escueta: no documenta datos de entrenamiento, métricas de evaluación ni metodología, lo que dificulta estimar su fiabilidad en producción.
- Especializado exclusivamente en hindi; no se espera un comportamiento correcto en otros idiomas.
- La tarea es invertida respecto al ASR convencional: requiere proporcionar la transcripción limpia como prompt, lo que limita su uso a escenarios donde ya se dispone de ese texto.
- Riesgo de alucinación y de generar disfluencias inexistentes si el prompt o el audio no están alineados.
- No se documentan sesgos conocidos, pero al entrenarse sobre un corpus hindi no especificado podría reflejar sesgos dialectales o de registro del dataset.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el origen de los datos de entrenamiento impide verificar su procedencia y posibles restricciones subyacentes.
- Solo 22 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido, sin validación comunitaria.
- No se documenta soporte de tool calling, agentes ni otras capacidades más allá del ASR condicionado.

## Enlaces

- Hugging Face: https://huggingface.co/vikash128/whisper-medium-hindi-disfluency-restoration-v6
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de referencia de Whisper (OpenAI): https://github.com/openai/whisper
