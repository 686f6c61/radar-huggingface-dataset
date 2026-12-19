# tastudioby0mf99/tas-bangla-whisper

## Resumen

TAS Bangla Whisper es un repositorio de modelos de reconocimiento automático del habla (ASR) para bengalí, distribuidos en formato ggml para su uso con whisper.cpp. Lo publica el usuario tastudioby0mf99 y forma parte del proyecto Text Animation Studio by 0MF99, donde se emplea para la generación automática de subtítulos.

No se trata de un modelo entrenado desde cero, sino de conversiones a ggml de dos modelos Whisper ya existentes: BanglaASR (basado en Whisper small) de bangla-speech-processing y tugstugi_bengaliai-asr_whisper-medium (basado en Whisper medium) de bengaliAI. El repositorio ofrece cuatro ficheros: dos modelos small (completo y cuantizado a q5_0) y dos medium (completo y cuantizado a q5_0), con tamaños que van de 175 MB a 1,53 GB.

Su relevancia es práctica: permite ejecutar ASR en bengalí de forma local y ligera con whisper.cpp, sin necesidad de GPU de gama alta ni de infraestructura en la nube, lo que facilita integrar subtitulado automático en aplicaciones de escritorio o pipelines multimedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a ggml |
| Parametros totales | No disponible de forma explícita; corresponde a Whisper small (~244 M) y Whisper medium (~769 M) según el fichero |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q5_0 (ficheros `-q5`) y sin cuantizar (F16/F32 según conversión) |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Apache-2.0 (repositorio); los modelos base tienen licencias MIT y Apache-2.0 según la tabla de la model card |
| Formato de pesos | ggml (`.bin`) para whisper.cpp |

## Arquitectura y entrenamiento

Los modelos subyacentes son Whisper, un transformer encoder-decoder diseñado para transcripción y traducción de voz, con una ventana de audio fija de 30 segundos. Los ficheros de este repositorio no han sido entrenados por el autor: son conversiones a ggml mediante whisper.cpp de dos checkpoints ajustados al bengalí.

El modelo small deriva de bangla-speech-processing/BanglaASR (licencia MIT) y el medium de bengaliAI/tugstugi_bengaliai-asr_whisper-medium (licencia Apache-2.0). No se dispone en la información proporcionada de detalles sobre el dataset de ajuste, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La única optimización documentada es la cuantización a q5_0 de dos de los ficheros, que reduce el tamaño y acelera la inferencia con una pérdida de calidad mínima según el autor.

## Capacidades

- Transcripción de voz a texto en bengalí (ASR).
- Ejecución local mediante whisper.cpp en CPU y GPU, sin dependencias de servicios en la nube.
- Dos niveles de calidad/rendimiento: variantes small (más rápidas y ligeras) y medium (mayor precisión).
- Variantes cuantizadas q5_0 para entornos con recursos limitados.
- Integración en aplicaciones de escritorio y pipelines de vídeo para generación de subtítulos automáticos.
- No se documenta soporte de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Subtitulado automático de vídeo en bengalí: integración directa en Text Animation Studio by 0MF99 para generar pistas de subtítulos a partir de audio, usando whisper.cpp y los ficheros q5 para procesar en tiempo razonable en equipos modestos.
- Transcripción de reuniones y entrevistas en bengalí: ejecución local con el modelo medium para mayor precisión, sin enviar audio a servicios externos.
- Aplicaciones de escritorio offline: distribución del fichero q5 de 175 MB (small) dentro de una app para transcripción en equipos sin GPU dedicada.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones en bengalí para generar texto buscable en un archivo documental.
- Accesibilidad: generación de subtítulos para contenido audiovisual dirigido a personas con discapacidad auditiva en comunidades bengalíparlantes.
- Prototipado de asistentes de voz: uso del modelo small cuantizado como componente ASR en un pipeline de voz a texto para pruebas de concepto en local.
- Anotación de datasets de voz: transcripción preliminar de grabaciones en bengalí para acelerar el etiquetado manual posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los ficheros q5 de small (175 MB) y medium (539 MB) caben holgadamente en memoria de cualquier equipo; los ficheros completos ocupan 488 MB y 1,53 GB respectivamente.
- GPU recomendadas: no se especifican; whisper.cpp funciona en CPU y en GPU consumer (RTX 3060, RTX 4090, etc.) mediante backends CUDA/Metal/Vulkan.
- Cabe en GPU consumer: sí, todas las variantes, incluidas las medium completas.
- Opciones de despliegue: whisper.cpp (formato nativo ggml); no se documentan otros runners.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TAS Bangla Whisper (small) | ~244 M (Whisper small) | 30 s de audio | bn | Apache-2.0 (repo) / MIT (base) | ggml |
| TAS Bangla Whisper (medium) | ~769 M (Whisper medium) | 30 s de audio | bn | Apache-2.0 | ggml |
| bangla-speech-processing/BanglaASR | Whisper small | 30 s de audio | bn | MIT | safetensors (Hugging Face) |
| bengaliAI/tugstugi_bengaliai-asr_whisper-medium | Whisper medium | 30 s de audio | bn | Apache-2.0 | safetensors (Hugging Face) |

La diferencia principal frente a los modelos base es el formato: este repositorio ofrece ggml listo para whisper.cpp, mientras que los originales están en formato Hugging Face y requieren conversión para ese runtime.

## Limitaciones y advertencias

- Solo soporta bengalí; no está pensado para otros idiomas.
- Al ser conversiones de modelos de terceros, la calidad depende íntegramente de los checkpoints originales; el autor no aporta evaluación propia.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o acentos poco representados en el entrenamiento.
- La cuantización q5_0 introduce una pérdida menor de precisión frente a los ficheros completos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de las conversiones.
- Las licencias de los modelos base (MIT y Apache-2.0) deben respetarse al redistribuir; el repositorio declara Apache-2.0 a nivel global, pero conviene verificar la licencia de cada fichero según la tabla de la model card.
- No se documentan procesos de evaluación ni métricas (WER/CER) para estas conversiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tastudioby0mf99/tas-bangla-whisper
- Modelo base small: https://huggingface.co/bangla-speech-processing/BanglaASR
- Modelo base medium: https://huggingface.co/bengaliAI/tugstugi_bengaliai-asr_whisper-medium
- whisper.cpp (runtime): https://github.com/ggerganov/whisper.cpp
