# tankim-prio/vokal-bangla

## Resumen

Vokal Bangla es una copia sin modificaciones de IndicF5, el modelo de síntesis de voz (text-to-speech) publicado por AI4Bharat para lenguas índicas. El autor del repositorio, tankim-prio, lo redistribuye bajo el identificador `tankim-prio/vokal-bangla` con el único propósito de que la aplicación gratuita Vokal TTS pueda descargarlo sin requerir inicio de sesión en Hugging Face. Todo el mérito técnico corresponde a AI4Bharat; el único cambio realizado en el código es el nombre del repositorio interno.

El modelo resuelve la generación de voz en bengalí (`bn`) a partir de texto, con capacidad de clonación de voz zero-shot: toma una muestra de audio de referencia y reproduce su timbre y tono. Los pesos suman 350.681.834 parámetros (aproximadamente 350 millones) en formato safetensors, con un repositorio de 1,4 GB. Se distribuye con licencia MIT.

Es relevante ahora porque cubre un hueco poco atendido: TTS de calidad para bengalí con clonación de voz, empaquetado para consumo directo desde una aplicación. Al ser una copia exacta, sus características técnicas y limitaciones son las de IndicF5, no las de un desarrollo propio del autor del fork.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (copia de IndicF5; el autor no documenta la arquitectura en la model card) |
| Parametros totales | 350.681.834 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengalí (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se trata de una copia literal de `ai4bharat/IndicF5`, por lo que su diseño corresponde al de IndicF5, pero el repositorio no aporta detalles sobre capas, mecanismo de atención ni componentes del decoder. El dato verificable es el recuento de parámetros obtenido de los safetensors: 350.681.834.

Tampoco se documentan en este repositorio los datos de entrenamiento (número de tokens, composición del corpus, horas de audio), ni si hubo ajuste por RLHF o DPO. La model card indica únicamente que la carpeta `vokal/` contiene muestras de voz emocionales cortas (calma, alegría, tristeza, enfado, miedo, sorpresa, asco, susurro y narración) para dos voces, generadas con `ai4bharat/indic-parler-tts` bajo licencia Apache-2.0, sin uso de la voz de ninguna persona real. El mecanismo de clonación consiste en que IndicF5 copia el tono de esas muestras de referencia.

## Capacidades

- Síntesis de voz (text-to-speech) en bengalí a partir de texto.
- Clonación de voz zero-shot: reproduce el timbre y el tono de una muestra de audio de referencia.
- Control de emoción y estilo mediante la muestra de referencia (calma, alegría, tristeza, enfado, miedo, sorpresa, asco, susurro, narración).
- Generación de audio con dos voces de referencia incluidas en el repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la muestra de referencia.
- Capacidad multilingüe limitada al bengalí según los metadatos del repositorio.

## Casos de uso

- Lectura de contenido en bengalí: convertir artículos, noticias o documentación a audio con una voz consistente, usando una de las muestras incluidas como referencia de timbre.
- Audiolibros y narración: emplear la muestra de estilo "storytelling" para mantener un tono narrativo uniforme a lo largo de capítulos largos.
- Accesibilidad: generar versiones habladas de interfaces y textos para usuarios bengalíes con discapacidad visual, integrando el modelo en una aplicación de escritorio o móvil.
- Asistentes de voz para bengalí: dotar a un asistente conversacional de una voz natural en este idioma, eligiendo la emoción de la referencia según el contexto (por ejemplo, tono calmado para atención al cliente).
- Doblaje y contenido multimedia: producir pistas de voz para vídeos cortos o material educativo en bengalí, seleccionando entre las muestras emocionales disponibles.
- Prototipado de aplicaciones TTS: al estar empaquetado para descarga directa sin autenticación, sirve para probar rápidamente un pipeline de síntesis en bengalí dentro de la app Vokal TTS o en desarrollos propios.
- Investigación en clonación de voz: usar el modelo como línea base para experimentos de adaptación de timbre en lenguas índicas, respetando las restricciones de consentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 350 millones de parámetros en safetensors, el peso de los pesos ronda los 1,4 GB, por lo que la huella en memoria es moderada, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del modelo es plausible que quepa en GPUs de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no se documentan en la model card; el repositorio incluye código propio (`custom_code`), lo que sugiere que requiere cargar el código del repositorio en lugar de un pipeline estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vokal Bangla (copia de IndicF5) | 350.681.834 | no disponible | bn | MIT | Hugging Face, descarga sin autenticación |
| ai4bharat/IndicF5 | no disponible en esta ficha | no disponible | lenguas índicas | MIT | Hugging Face (requiere inicio de sesión según la model card) |
| ai4bharat/indic-parler-tts | no disponible en esta ficha | no disponible | lenguas índicas | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- Es una copia sin cambios de IndicF5: cualquier limitación del original se hereda íntegramente.
- Restricción de uso de AI4Bharat: solo se permite clonar voces para las que se tenga permiso explícito; la clonación no autorizada queda prohibida.
- La licencia MIT del repositorio no exime de cumplir las condiciones de uso de AI4Bharat sobre clonación de voz.
- Idiomas: únicamente bengalí; no se documenta soporte para otras lenguas.
- No se documentan sesgos, tasas de alucinación ni comportamiento en contextos largos.
- Las muestras de voz incluidas son sintéticas (generadas con indic-parler-tts) y no corresponden a personas reales.
- Al requerir código propio (`custom_code`), la integración no es directa con pipelines estándar y puede complicar el despliegue en producción.
- No hay datos de benchmarks ni de rendimiento que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/tankim-prio/vokal-bangla
- Modelo original: https://huggingface.co/ai4bharat/IndicF5
- Modelo usado para generar las muestras de voz: https://huggingface.co/ai4bharat/indic-parler-tts
- Model card original incluida en el repositorio: `ORIGINAL_README.md`
