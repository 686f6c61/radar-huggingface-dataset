# Saystroke/nemotron-3.5-asr-streaming-0.6b-gguf

## Resumen

Nemotron Streaming 3.5 es un modelo de reconocimiento automático del habla (ASR) de 638 millones de parámetros desarrollado originalmente por NVIDIA y redistribuido en formato GGUF por el usuario Saystroke. Su característica principal es la transcripción en streaming: genera texto parcial mientras el usuario habla, lo que lo hace adecuado para aplicaciones de dictado y subtitulado en tiempo real.

Esta ficha corresponde a la conversión GGUF Q8_0 del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b`, con un tamaño en disco de 751,1 MB (el repositorio completo ocupa 0,8 GB). La conversión se distribuye para el runtime transcribe.cpp y soporta 32 códigos de idioma, detección automática de idioma y marcas de tiempo.

Su relevancia actual radica en que permite ejecutar inferencia local de ASR multilingüe en equipos de consumo, sin depender de servicios en la nube, gracias a su tamaño reducido y a la cuantización Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 638M (637.991.968 pesos según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única cuantización distribuida en este repositorio) |
| Idiomas soportados | 27 idiomas / 32 códigos de idioma: en-US, en-GB, es-US, es-ES, fr-FR, fr-CA, it-IT, pt-BR, pt-PT, nl-NL, de-DE, tr-TR, ru-RU, ar-AR, hi-IN, ja-JP, ko-KR, vi-VN, uk-UA, pl-PL, sv-SE, cs-CZ, nb-NO, da-DK, bg-BG, fi-FI, hr-HR, sk-SK, zh-CN, hu-HU, ro-RO, et-EE |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. Se trata de un modelo de ASR de 638 millones de parámetros, diseñado específicamente para transcripción en streaming, con soporte de detección automática de idioma y marcas de tiempo.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni el uso de técnicas de ajuste como RLHF o DPO. La única información de entrenamiento indirecta proviene de las métricas de evaluación publicadas por el conversor upstream (Handy) para esta cuantización, que se recogen en la sección de benchmarks.

## Capacidades

- Transcripción automática del habla (ASR) en streaming, con generación de texto parcial mientras se habla.
- Detección automática de idioma entre los 32 códigos soportados.
- Generación de marcas de tiempo en la transcripción.
- Cobertura multilingüe amplia: 27 idiomas, incluyendo inglés (variantes US/GB), español (US/ES), francés (FR/CA), portugués (BR/PT), alemán, italiano, neerlandés, turco, ruso, árabe, hindi, japonés, coreano, vietnamita, ucraniano, polaco, sueco, checo, noruego, danés, búlgaro, finés, croata, eslovaco, chino, húngaro, rumano y estonio.
- Inferencia local mediante el runtime transcribe.cpp.
- No se dispone de información sobre soporte de tool calling, capacidades de agentes, visión, audio de entrada distinto de voz o modo de razonamiento.

## Casos de uso

- Dictado en tiempo real: el modelo genera texto parcial mientras el usuario habla, lo que permite integrarlo en aplicaciones de escritorio tipo Saystroke para dictado local sin conexión a internet.
- Subtitulado de vídeo y streaming: las marcas de tiempo y la transcripción en streaming permiten generar subtítulos sincronizados en directo para emisiones o grabaciones.
- Transcripción de reuniones multilingües: con detección automática de idioma y 32 códigos soportados, puede transcribir conversaciones en las que participan hablantes de distintos idiomas sin configurar el idioma manualmente.
- Atención al cliente con voz: integrado en un pipeline de telefonía o VoIP, permite transcribir llamadas en tiempo real para alimentar sistemas de análisis o búsqueda posterior.
- Accesibilidad: aplicaciones de ayuda a personas con discapacidad auditiva que necesitan transcripción instantánea de conversaciones presenciales en el dispositivo, sin enviar audio a la nube.
- Análisis de contenido audiovisual: transcripción por lotes de archivos de audio o vídeo para indexación, búsqueda y generación de metadatos en múltiples idiomas.
- Asistentes de voz locales: al ejecutarse con transcribe.cpp en equipos de consumo, puede servir como capa de entrada de voz para asistentes o chatbots que operan íntegramente en local.

## Benchmarks y rendimiento

Los datos siguientes provienen de las mediciones upstream publicadas por Handy para esta cuantización Q8_0. Saystroke indica explícitamente que no ha reproducido estas puntuaciones de forma independiente. Menor tasa de error de palabras (WER) es mejor.

| Evaluación | WER |
|---|---:|
| FLEURS · en | 7,88% |
| LibriSpeech test-clean | 3,06% |

No se han publicado resultados de benchmarks adicionales (por ejemplo, para otros idiomas, ni comparativas con modelos similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 751,1 MB en disco; la memoria necesaria en ejecución debe incluir además el espacio del motor transcribe.cpp y los búferes de audio, por lo que conviene reservar un margen adicional sobre el tamaño del archivo.
- GPU recomendadas: no se especifican en la documentación disponible. Por el tamaño del modelo (638M parámetros en Q8_0), es previsible que funcione en GPU de consumo, pero no hay datos verificados en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la documentación; el tamaño del archivo sugiere compatibilidad con GPUs de consumo actuales, aunque no se aportan cifras oficiales.
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor de la conversión) y la aplicación Saystroke (descarga del modelo desde la sección Models).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada, ni de comparativas publicadas entre este modelo y alternativas de la misma categoría. Por tanto, la comparativa no está disponible.

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos del modelo ni sobre su comportamiento en acentos, ruido de fondo o audio de baja calidad.
- Como todo sistema ASR, existe riesgo de errores de transcripción (el WER medido en inglés es del 3,06% en LibriSpeech test-clean y del 7,88% en FLEURS), que puede aumentar en otros idiomas o condiciones acústicas adversas.
- El modelo está orientado a voz; no se dispone de información sobre su rendimiento en audio musical, múltiples hablantes simultáneos o audio muy comprimido.
- La licencia es openmdw-1.1 (etiquetada como "other" en el Hub), separada de la licencia MIT de la aplicación Saystroke. Es necesario revisar los términos de openmdw-1.1 antes de un uso comercial.
- La conversión GGUF redistribuye el modelo base sin cambios; la calidad de la cuantización depende de la conversión original de Handy y de las mediciones upstream, no verificadas de forma independiente por Saystroke.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de validación comunitaria.
- No se dispone de información sobre la longitud de contexto (ventana de audio procesable) ni sobre límites de duración de las sesiones de streaming.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/nemotron-3.5-asr-streaming-0.6b-gguf
- Descarga directa del GGUF Q8_0: https://huggingface.co/Saystroke/nemotron-3.5-asr-streaming-0.6b-gguf/resolve/main/nemotron-3.5-asr-streaming-0.6b-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/nemotron-3.5-asr-streaming-0.6b-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/nemotron-3.5-asr-streaming-0.6b-gguf/blob/main/NOTICE
- Modelo base original: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversión GGUF upstream (Handy): https://huggingface.co/handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf/blob/6d44e540bc31b0de1dbe174a3cea87f53a7f22fb/README.md
- Autor de la conversión (Saystroke): https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
