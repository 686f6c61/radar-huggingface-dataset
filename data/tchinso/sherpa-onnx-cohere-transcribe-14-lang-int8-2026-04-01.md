# tchinso/sherpa-onnx-cohere-transcribe-14-lang-int8-2026-04-01

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un espejo de preservación (preservation mirror) de una conversión ONNX cuantizada a int8 del modelo de reconocimiento de voz `CohereLabs/cohere-transcribe-03-2026` de Cohere Labs. El artefacto original fue producido por el usuario `csukuangfj2` para el ecosistema sherpa-onnx, y este repositorio lo replica byte a byte para proteger a los proyectos downstream frente a posibles renombrados, privatizaciones o borrados del origen. La conversión y la cuantización no son autoría del publicador del espejo.

El modelo subyacente es un sistema de transcripción de voz (speech recognition) que, según el nombre del artefacto, cubre 14 idiomas. El espejo incluye nueve ficheros preservados, un manifiesto `SHA256SUMS` para verificación de integridad y una copia literal de la licencia Apache 2.0 del modelo original. El tamaño total del repositorio es de 2,9 GB.

La relevancia de este artefacto es fundamentalmente de infraestructura: proporciona un punto de descarga estable y verificable de un modelo ASR cuantizado listo para desplegarse con sherpa-onnx, en un contexto en el que la disponibilidad de artefactos intermedios de terceros no está garantizada. No aporta pesos nuevos ni mejoras de rendimiento respecto al original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de voz; arquitectura del modelo base no detallada en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 |
| Idiomas soportados | 14 (según el nombre del artefacto; el listado concreto no está disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado a int8) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-03-2026` en la documentación proporcionada. El artefacto de este repositorio es una conversión a formato ONNX con cuantización a int8, orientada a inferencia eficiente en el runtime sherpa-onnx. No se detallan datos de entrenamiento, número de tokens, composición del corpus ni si hubo etapas de RLHF o DPO.

La innovación técnica del artefacto no reside en el modelo, sino en el proceso de preservación: los nueve ficheros se descargaron directamente del commit fijado `156a470cf08eefe706a0004f3c52d9ee567ca7a0` del repositorio fuente y se subieron sin usar la función "Copy to bucket" de Hugging Face, garantizando identidad byte a byte verificable mediante `SHA256SUMS`.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio, en formato ONNX int8.
- Cobertura de 14 idiomas según la denominación del artefacto (listado no disponible).
- Inferencia optimizada para el runtime sherpa-onnx, pensada para despliegue en producción y en dispositivos con recursos limitados.
- Verificación de integridad de los artefactos mediante manifiesto SHA256.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo int8 puede ejecutarse con sherpa-onnx en servidores modestos para convertir audio a texto en flujos internos de documentación.
- Subtitulado automático de vídeo: integración en pipelines de postproducción que necesiten transcripciones en varios de los 14 idiomas cubiertos.
- Atención al cliente con transcripción de llamadas: generación de transcripts para análisis de calidad y búsqueda posterior sobre conversaciones grabadas.
- Dictado por voz en aplicaciones de escritorio o móviles: la cuantización int8 reduce el coste computacional, lo que facilita el despliegue en equipos de gama media.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un archivo histórico para habilitar búsqueda por texto sobre el contenido hablado.
- Preservación de dependencias en producción: proyectos que ya dependen de este artefacto pueden fijar la descarga a este espejo verificado para evitar roturas si el repositorio fuente desaparece.
- Investigación en ASR multilingüe: uso como línea base cuantizada para comparar latencia y precisión frente a otras conversiones ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 2,9 GB, pero el reparto entre pesos, ficheros auxiliares y metadatos no está detallado.
- GPU recomendadas: no disponibles. La cuantización int8 y el runtime sherpa-onnx están orientados a inferencia en CPU y en GPU de gama baja, pero no se aportan cifras de latencia ni throughput.
- Compatibilidad con GPU de consumo: probable por el formato ONNX int8, aunque no confirmada en la documentación.
- Opciones de despliegue: sherpa-onnx (runtime principal del artefacto); otros runtimes ONNX no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Este repositorio es un espejo, no un modelo original: no debe citarse como autoría del publicador del espejo.
- Los términos de licencia y las condiciones de uso aplicables son los del modelo original `CohereLabs/cohere-transcribe-03-2026` (Apache 2.0); el espejo no añade ni modifica licencia alguna.
- El listado exacto de los 14 idiomas no está disponible en la documentación, lo que impide confirmar la cobertura real antes de desplegar.
- No se documentan sesgos, tasas de alucinación ni precisión por idioma del modelo base.
- Al ser una cuantización int8, es esperable una degradación de precisión frente a los pesos originales, aunque no se cuantifica en la información disponible.
- El repositorio tiene cero descargas y cero likes, por lo que no hay evidencia de uso en producción.
- La fecha del artefacto (2026-04-01) y la de creación del repositorio (2026-12-01) deben verificarse contra el commit fuente antes de confiar en la correspondencia.

## Enlaces

- Repositorio del espejo: https://huggingface.co/tchinso/sherpa-onnx-cohere-transcribe-14-lang-int8-2026-04-01
- Repositorio fuente original: https://huggingface.co/csukuangfj2/sherpa-onnx-cohere-transcribe-14-lang-int8-2026-04-01
- Commit fijado del origen: https://huggingface.co/csukuangfj2/sherpa-onnx-cohere-transcribe-14-lang-int8-2026-04-01/commit/156a470cf08eefe706a0004f3c52d9ee567ca7a0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
