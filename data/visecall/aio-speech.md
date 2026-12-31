# Visecall/aio-speech

## Resumen

Visecall/aio-speech es un paquete de modelos de reconocimiento automático del habla (ASR) en formato ONNX cuantizado a INT4, basados en la arquitectura Zipformer y publicados bajo el paraguas de "AIO v4 Free", una solución de transcripción offline. El repositorio no contiene un único modelo, sino un catálogo de 41 archivos (aproximadamente 1298 MiB comprimidos) que incluye modelos ASR multilingües por grupos de idiomas, detección de actividad de voz (Silero VAD), identificación de idioma (tinyLID) y formateo de párrafos (tinyPAR).

Su relevancia reside en el enfoque: en lugar de un modelo monolítico, ofrece un conjunto modular de modelos pequeños y cuantizados que cubren decenas de idiomas y variantes regionales, pensados para ejecutarse en local sin conexión. La librería asociada es `tinyasr` y la licencia es Apache 2.0, lo que facilita su integración en productos comerciales de transcripción.

No se dispone de información sobre el número de parámetros de cada modelo, la longitud de contexto (en ASR no aplica del mismo modo) ni datos de entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (ASR), Silero VAD, tinyLID, tinyPAR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (modelos ASR en ONNX) |
| Idiomas soportados | Multilingüe: más de 60 idiomas y variantes (ver lista en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX comprimido con gzip (`.tzf.gz`, `.onnx.gz`, `.bin.gz`, `.tpar.gz`) |

## Arquitectura y entrenamiento

El componente principal son modelos ASR basados en Zipformer, una arquitectura de transformer eficiente diseñada para reconocimiento de voz, aquí cuantizada a INT4 y exportada a ONNX para inferencia en local. El repositorio organiza los modelos ASR por grupos de idiomas (por ejemplo, `en-ru-uk.tzf.gz`, `en-es-it-pt.tzf.gz`, `ar.tzf.gz`, `zh.tzf.gz`, etc.), lo que permite cargar solo el modelo correspondiente al idioma o conjunto de idiomas necesario.

Junto a los modelos ASR se incluyen tres componentes auxiliares: Silero VAD (`silero_vad.onnx.gz`, 1,85 MiB) para detección de actividad de voz, tinyLID (`tinylid.bin.gz`, 3,70 MiB) para identificación de idioma y tinyPAR (`tinypar.tpar.gz`, 0,68 MiB) para formateo de párrafos. La model card no proporciona detalles sobre el dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la cuantización INT4 y el empaquetado modular.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en más de 60 idiomas y variantes regionales, incluyendo inglés, ruso, ucraniano, español, italiano, portugués, árabe (con múltiples dialectos), chino (simplificado y tradicional), japonés, coreano, hindi, turco, entre muchos otros.
- Detección de actividad de voz (VAD) mediante Silero VAD para segmentar audio y evitar procesar silencios.
- Identificación automática de idioma (LID) mediante tinyLID.
- Formateo de párrafos mediante tinyPAR para estructurar la salida de la transcripción.
- Ejecución completamente offline, sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el paquete permite transcribir audio en múltiples idiomas sin conexión, usando VAD para segmentar y tinyPAR para estructurar párrafos, lo que resulta adecuado para aplicaciones de privacidad donde el audio no debe salir del dispositivo.
- Subtitulado automático de vídeo en varios idiomas: los modelos ASR por grupos de idiomas permiten generar subtítulos en español, inglés, francés, alemán, árabe, chino, etc., cargando solo el modelo necesario para reducir el uso de memoria.
- Atención al cliente multilingüe: integración en sistemas de call center o chatbots de voz que necesitan transcribir llamadas en distintos idiomas y dialectos (por ejemplo, árabe egipcio, levantino o del Golfo) con un único catálogo de modelos.
- Aplicaciones de accesibilidad: dictado por voz y transcripción en tiempo real en dispositivos con recursos limitados, gracias a la cuantización INT4 y al formato ONNX.
- Análisis de contenido audiovisual: procesamiento por lotes de archivos de audio para extraer transcripciones y detectar el idioma automáticamente con tinyLID antes de aplicar el modelo ASR correspondiente.
- Sistemas de búsqueda y indexación de audio: transcripción offline de archivos de audio para alimentar motores de búsqueda textual, con VAD para filtrar segmentos sin habla y reducir cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los modelos ASR individuales ocupan entre aproximadamente 28 y 38 MiB comprimidos, por lo que la huella en memoria es reducida tras la carga.
- GPU recomendadas: no disponible; al ser modelos ONNX cuantizados a INT4, están pensados para ejecución en CPU y GPU de gama baja.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el tamaño reducido de cada modelo.
- Opciones de despliegue: inferencia mediante ONNX Runtime (formato `.onnx`), con la librería `tinyasr`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visecall/aio-speech | Zipformer ASR + VAD + LID + PAR | Más de 60 idiomas y variantes | INT4 (ONNX) | Apache 2.0 | Hugging Face |
| Whisper (OpenAI) | Transformer encoder-decoder ASR | Multilingüe (~99 idiomas) | FP16, INT8 | MIT | Hugging Face, OpenAI |
| wav2vec 2.0 (Meta) | Transformer ASR | Multilingüe (según checkpoint) | FP16 | MIT / Apache 2.0 (según checkpoint) | Hugging Face |
| Silero STT | Modelos ASR pequeños | Varios idiomas | ONNX | Apache 2.0 / MIT (según componente) | Hugging Face, GitHub |

No se dispone de datos de rendimiento comparativo (WER, latencia) en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de sesgo en la model card.
- Riesgo de alucinación en ASR: no se han publicado métricas de tasa de error (WER) que permitan estimar la fiabilidad de las transcripciones.
- La model card no especifica la longitud máxima de audio soportada ni el contexto de procesamiento.
- Aunque se listan más de 60 idiomas y variantes, no se detalla la calidad por idioma ni el volumen de datos de entrenamiento de cada uno.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes de terceros incluidos (Silero VAD, tinyLID, tinyPAR) antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- El formato `.tzf.gz` es específico de la librería `tinyasr`; no es un formato estándar y requiere usar esa librería o descomprimir manualmente los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Visecall/aio-speech
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
