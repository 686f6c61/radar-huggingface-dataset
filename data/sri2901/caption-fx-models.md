# Sri2901/caption-fx-models

## Resumen

`Sri2901/caption-fx-models` es un repositorio agregado publicado por el usuario Sri2901 que reúne los modelos de reconocimiento automático del habla (ASR) y alineamiento temporal utilizados por Caption Fx, un panel de subtitulado para Adobe Premiere Pro. El repositorio no contiene modelos entrenados por el autor: son copias sin modificar de pesos de terceros redistribuidas para que el plugin pueda descargarlos desde un único punto. El tamaño total del repositorio es de 8,2 GB.

Incluye cuatro componentes: Whisper large-v3 en formato ggml procedente de whisper.cpp (OpenAI y autores de ggml, licencia MIT), IndicConformer 600M Multilingual de AI4Bharat (MIT), IndicWav2Vec Hindi de AI4Bharat (Apache 2.0) y Wav2Vec2 Large 960h Lv60 Self de Facebook AI (Apache 2.0). El pipeline declarado en Hugging Face es `automatic-speech-recognition`, con etiquetas que indican soporte de ONNX, whisper.cpp y wav2vec2.

Su relevancia es acotada: no es un modelo nuevo ni una contribución técnica, sino un paquete de distribución. Resulta útil únicamente como referencia de qué modelos emplea una herramienta de subtitulado concreta y para descargar en bloque pesos ya disponibles en sus páginas originales. Para cualquier uso ajeno a Caption Fx, la model card recomienda explícitamente acudir a los repositorios originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: Whisper (transformer encoder-decoder), IndicConformer (Conformer), Wav2Vec2 (transformer convolucional auto-supervisado) |
| Parametros totales | No disponible de forma agregada; IndicConformer 600M Multilingual declara 600M en su nombre; Whisper large-v3 dispone de unos 1550M según su model card original; Wav2Vec2 Large 960h Lv60 Self y IndicWav2Vec Hindi son variantes "large" (tamaño exacto no disponible en la información proporcionada) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible (modelos de audio; Whisper large-v3 procesa ventanas de 30 segundos por segmento según su diseño original, dato no explicitado en esta model card) |
| Tipos de cuantizacion | No disponible; Whisper se distribuye en formato ggml (`ggml-large-v3.bin`), lo que permite cuantización posterior con whisper.cpp; el resto de pesos en formato original |
| Idiomas soportados | Whisper large-v3: inglés, hindi y la mayoría de idiomas; IndicConformer 600M: 22 idiomas oficiales de India; IndicWav2Vec Hindi: hindi; Wav2Vec2 Large 960h: inglés |
| Licencia | MIT y Apache 2.0 combinadas (`mit-and-apache-2.0`), con textos completos en `LICENSES/`; cada componente conserva su licencia original |
| Formato de pesos | ggml (`ggml-large-v3.bin`) para Whisper; carpetas con pesos originales para IndicConformer, IndicWav2Vec y Wav2Vec2; etiqueta ONNX presente en el repositorio |

## Arquitectura y entrenamiento

El repositorio agrupa arquitecturas distintas con funciones complementarias. Whisper large-v3 es un transformer encoder-decoder entrenado por OpenAI para transcripción multilingüe y traducción de voz; en este repositorio se ofrece en su conversión ggml de whisper.cpp, pensada para inferencia en CPU y GPU con esa herramienta. IndicConformer 600M Multilingual es un modelo Conformer de AI4Bharat orientado a ASR en los 22 idiomas oficiales de India. IndicWav2Vec Hindi y Wav2Vec2 Large 960h Lv60 Self son modelos auto-supervisados de representación de voz que, según la model card, se emplean aquí para localizar el instante en que se pronuncia cada palabra (alineamiento temporal o forced alignment), el primero para idiomas de India y el segundo para inglés.

No hay entrenamiento propio, ajuste fino ni modificación alguna: la model card indica que son copias sin cambios de revisiones concretas de los repositorios originales (por ejemplo, `5359861c` para Whisper ggml, `2a77d305` para IndicConformer, `e746fa3e` para IndicWav2Vec y `54074b1c` para Wav2Vec2 Large). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento como RLHF o DPO, porque el autor no entrenó ninguno de los modelos.

## Capacidades

- Transcripción de voz a texto multilingüe mediante Whisper large-v3 (inglés, hindi y la mayoría de idiomas).
- Reconocimiento de voz para los 22 idiomas oficiales de India con IndicConformer 600M Multilingual.
- Alineamiento temporal a nivel de palabra en hindi y otros idiomas de India con IndicWav2Vec Hindi.
- Alineamiento temporal a nivel de palabra en inglés con Wav2Vec2 Large 960h Lv60 Self.
- Generación de subtítulos sincronizados con el audio, que es la función final del plugin Caption Fx.
- Ejecución en local mediante whisper.cpp y formatos ggml, sin dependencia de servicios en la nube.
- Soporte declarado de ONNX en las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Subtitulado automático en edición de vídeo: integración en un panel de Premiere Pro como Caption Fx, donde Whisper large-v3 transcribe el audio y los modelos Wav2Vec2/IndicWav2Vec aportan las marcas de tiempo por palabra para generar subtítulos sincronizados.
- Descarga unificada de pesos para plugins de escritorio: el repositorio permite que una aplicación descargue en una sola operación los cuatro modelos necesarios, evitando gestionar cuatro fuentes distintas.
- Transcripción multilingüe en local: Whisper large-v3 en ggml ejecutado con whisper.cpp sobre CPU o GPU de consumo, útil para entornos sin conexión o con requisitos de privacidad.
- Subtitulado de contenido en hindi y otros idiomas de India: IndicConformer 600M cubre los 22 idiomas oficiales y IndicWav2Vec Hindi aporta los tiempos por palabra, un caso habitual en distribución de vídeo para ese mercado.
- Alineamiento forzado de transcripciones existentes: usar Wav2Vec2 Large 960h Lv60 Self para obtener marcas temporales por palabra en inglés a partir de un texto ya transcrito, por ejemplo para resincronizar subtítulos tras una reedición.
- Prototipado de pipelines ASR: punto de partida para comparar el comportamiento de Whisper frente a Conformer y Wav2Vec2 en un mismo entorno de pruebas sin descargar cada modelo por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de WER, latencia ni comparativas; los datos de referencia de cada modelo deben consultarse en sus páginas originales.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de orden de magnitud, el repositorio completo ocupa 8,2 GB en disco; Whisper large-v3 en ggml puede ejecutarse en CPU con cuantización q5 o q8 y en GPU con fp16, pero no se documentan cifras concretas en esta model card.
- GPU recomendadas: no disponible. Los modelos ASR de este tamaño suelen funcionar en GPU de consumo, pero el repositorio no especifica requisitos.
- Cabe en GPU de consumo: no confirmado en la información disponible; el formato ggml de whisper.cpp está diseñado para permitir ejecución en CPU y GPU modestas.
- Opciones de despliegue: whisper.cpp (formato ggml explícitamente soportado), inferencia con ONNX (etiqueta presente en el repositorio) y los frameworks originales de AI4Bharat y Facebook para IndicConformer, IndicWav2Vec y Wav2Vec2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sri2901/caption-fx-models | Paquete de ASR y alineamiento | Agregado (600M en IndicConformer; Whisper large-v3 ~1550M) | No disponible | MIT y Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-large-v3 | ASR multilingüe | ~1550M | Ventanas de 30 s por segmento | MIT | Hugging Face, ampliamente usado |
| ai4bharat/indic-conformer-600m-multilingual | ASR para 22 idiomas de India | 600M | No disponible | MIT | Hugging Face |
| facebook/wav2vec2-large-960h-lv60-self | ASR y alineamiento en inglés | Variante large | No disponible | Apache 2.0 | Hugging Face |

El repositorio de Sri2901 no aporta mejoras sobre los originales: es una copia de los tres modelos anteriores más IndicWav2Vec Hindi. Para uso general conviene acudir a los repositorios originales, que tienen mantenimiento, documentación y comunidad activos.

## Limitaciones y advertencias

- No es un modelo propio: todos los pesos son copias sin modificar de terceros; los créditos y el soporte corresponden a OpenAI, los autores de ggml, AI4Bharat y Facebook AI.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento ni de verificación por parte de la comunidad.
- Licencias combinadas: cada componente conserva su licencia (MIT para Whisper e IndicConformer, Apache 2.0 para IndicWav2Vec y Wav2Vec2); es necesario revisar `LICENSES/` antes de un uso comercial y cumplir las condiciones de atribución de cada una.
- Idiomas limitados por componente: Whisper cubre muchos idiomas, pero IndicConformer se restringe a los 22 idiomas oficiales de India y los dos modelos Wav2Vec2 solo cubren hindi e inglés respectivamente.
- Alucinaciones en ASR: los modelos Whisper son conocidos por generar texto plausible en segmentos de silencio o ruido; no se documenta ningún mecanismo de mitigación en este repositorio.
- Sin datos de rendimiento: no hay benchmarks, latencias ni requisitos de hardware documentados, lo que dificulta evaluar su idoneidad en producción.
- Fecha de creación anómala (2026-12-18) en los metadatos de Hugging Face; conviene verificar la integridad de los pesos frente a los repositorios originales antes de desplegarlos.
- La model card recomienda usar las páginas originales para cualquier uso distinto de Caption Fx.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sri2901/caption-fx-models
- Licencias del repositorio: https://huggingface.co/Sri2901/caption-fx-models/tree/main/LICENSES
- Whisper (OpenAI): https://github.com/openai/whisper
- Whisper ggml (whisper.cpp): https://huggingface.co/ggerganov/whisper.cpp
- IndicConformer 600M Multilingual (AI4Bharat): https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- IndicWav2Vec Hindi (AI4Bharat): https://huggingface.co/ai4bharat/indicwav2vec-hindi
- Wav2Vec2 Large 960h Lv60 Self (Facebook AI): https://huggingface.co/facebook/wav2vec2-large-960h-lv60-self
