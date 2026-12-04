# sanjayamaharjan/meeting-translator-models

## Resumen

`meeting-translator-models` es un repositorio espejo (mirror) publicado por el usuario sanjayamaharjan que contiene copias exactas de modelos de voz de terceros utilizados por la aplicación Meeting Translator. No se trata de un modelo entrenado por el autor, sino de un paquete de distribución que agrupa varios sistemas de reconocimiento automático de voz (ASR), embeddings de hablante y síntesis de voz (TTS) en formato ONNX, con el objetivo de que la aplicación deje de depender de ficheros upstream que pueden ser reemplazados o retirados.

El repositorio surge como respuesta a un incidente concreto: el asset de la release de GitHub de CAM++ fue sustituido el 19 de noviembre de 2026, lo que rompía la reproducibilidad de la app. Para mitigarlo, el autor congela versiones congeladas de cada modelo, organizadas en la estructura `<model id>/<file>`, con un fichero `SHA256SUMS.txt` que permite verificar la integridad de cada fichero. La aplicación comprueba el sha256 de cada archivo contra su propio manifiesto fijado, independientemente de la fuente, y recurre a la URL upstream como fallback.

El paquete incluye modelos ASR como NVIDIA Parakeet TDT 0.6B v3 (int8), ReazonSpeech zipformer ja-en, Omnilingual ASR 300M CTC v2, X-ASR zipformer zh-en, además de un extractor de embeddings de hablante (CAM++) y varias voces Piper para TTS en bengalí, inglés, español, francés, hindi, japonés, nepalí, portugués y chino. El tamaño total del repositorio es de 2.4 GB y la licencia es mixta: cada modelo conserva su licencia original, con algunas voces restringidas a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: transducer (Parakeet TDT, ReazonSpeech zipformer, X-ASR zipformer), CTC (Omnilingual ASR), embedding de hablante (CAM++), VITS (TTS zh) y Piper (TTS) |
| Parametros totales | No disponible de forma agregada; Parakeet TDT 0.6B (600 M), Omnilingual ASR 300M, resto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | int8 para los modelos ASR (sherpa-onnx); Piper y VITS en sus formatos originales ONNX |
| Idiomas soportados | Ingles, espanol, frances, portugues, bengali, hindi, japones, nepalí, chino, arabe (algunas voces Piper), ruso (no espejado) |
| Licencia | Mixta: CC-BY-4.0, Apache-2.0, CC-BY-SA-4.0, CC-BY-3.0, CC0, CC-BY-NC-SA-4.0 (voces hi y ja, solo no comercial) |
| Formato de pesos | ONNX (sherpa-onnx); Piper voices en ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es un mirror de artefactos ya entrenados. Los componentes ASR incluyen NVIDIA Parakeet TDT 0.6B v3 (arquitectura transducer con decodificación TDT, convertida a int8 por sherpa-onnx), ReazonSpeech zipformer ja-en (transducer zipformer para japonés-inglés), Omnilingual ASR 300M CTC v2 de Meta (CTC sobre arquitectura omnilingual) y X-ASR zipformer zh-en (transducer zipformer para chino-inglés). El extractor de embeddings de hablante es CAM++ de 3D-Speaker (Alibaba), que produce embeddings de 16 kHz para tareas de diarización o verificación de hablante.

En el lado TTS, el paquete incluye varias voces Piper (modelos VITS ligeros, medium) para múltiples idiomas, y un modelo VITS de sherpa-onnx (vits-icefall-zh-aishell3) entrenado con el dataset AISHELL-3 y 174 hablantes a 8 kHz. No se dispone de información sobre el número de tokens de entrenamiento, composición exacta de datasets ni procesos de RLHF/DPO, ya que el mirror no documenta esos detalles y remite a las fichas upstream de cada modelo.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, japonés, chino, entre otros, mediante los modelos transducer y CTC incluidos.
- Traducción indirecta en pipelines de reuniones: ASR en un idioma y TTS en otro, combinando los modelos del paquete.
- Síntesis de voz (TTS) en bengalí, inglés, español, francés, hindi, japonés, nepalí, portugués y chino mediante voces Piper.
- Extracción de embeddings de hablante (CAM++) para diarización, verificación de hablante y separación de interlocutores en una reunión.
- Verificación de integridad de ficheros mediante `SHA256SUMS.txt`, con fallback a la URL upstream.
- No incluye tool calling, function calling, agentes ni razonamiento multi-paso: es un paquete de modelos de audio, no un LLM.
- Capacidades multilingües limitadas a los pares e idiomas cubiertos por cada modelo (no hay un modelo único multilingüe global).
- No incluye visión, audio generativo general ni modo thinking.

## Casos de uso

- Transcripción de reuniones multilingües: usar Parakeet TDT 0.6B v3 (int8) para ASR en inglés y ReazonSpeech zipformer ja-en para segmentos en japonés, encadenando la salida a un motor de traducción externo.
- Traducción de voz en tiempo real: pipeline ASR (X-ASR zh-en o ReazonSpeech) seguido de TTS (Piper es_ES o en_US) para doblar intervenciones en una videollamada.
- Diarización de hablantes: emplear CAM++ para generar embeddings por segmento y agrupar intervenciones de cada participante antes de transcribir.
- Generación de subtítulos localizados: transcribir con Omnilingual ASR 300M CTC v2 y sintetizar la versión doblada con las voces Piper del idioma destino.
- Aplicaciones de accesibilidad: convertir texto a voz en español con las voces es_ES-sharvard o es_ES-davefx para lectores de pantalla o asistentes de voz.
- Despliegue offline en dispositivos: al estar en ONNX int8 y con tamaños moderados (Parakeet 0.6B, Omnilingual 300M), el paquete puede ejecutarse en CPU o GPUs de gama baja sin conexión.
- Integración en pipelines de reuniones empresariales: usar el mirror como dependencia fijada por hash para garantizar reproducibilidad en producción y evitar roturas por cambios upstream.
- Prototipado de asistentes de voz multilingües: combinar ASR y TTS del paquete con un LLM externo para construir un asistente conversacional en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; Parakeet TDT 0.6B int8 requiere del orden de 1-2 GB, Omnilingual ASR 300M int8 en torno a 0.5-1 GB, y las voces Piper son ligeras (decenas o cientos de MB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para ejecutar los modelos ASR en paralelo; RTX 3060, RTX 4090, A100 o H100 son suficientes y en muchos casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (GTX 1650 en adelante) e incluso en CPU para los modelos int8.
- Opciones de despliegue: sherpa-onnx (runtime nativo para los modelos ASR y TTS), ONNX Runtime, y contenedores propios de la aplicación Meeting Translator.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meeting-translator-models (este mirror) | Heterogeneo (0.3B-0.6B por componente) | No aplica (audio) | Multiples (ver tabla de especificaciones) | Mixta (incluye NC para hi y ja) | Hugging Face, ONNX |
| NVIDIA Parakeet TDT 0.6B v3 (upstream) | 0.6B | No aplica | Ingles principalmente | CC-BY-4.0 | Hugging Face |
| Omnilingual ASR 300M (Meta, upstream) | 300M | No aplica | Multilingue | Apache-2.0 | GitHub / Hugging Face |
| Whisper large-v3 (OpenAI) | 1.55B | No aplica | Multilingue | MIT | Hugging Face, ONNX, etc. |

La comparación directa es limitada porque este repositorio agrupa varios modelos de distinta naturaleza; frente a Whisper large-v3, el paquete ofrece menor tamaño por componente y licencias más heterogéneas, pero carece de un único modelo multilingüe unificado.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es un mirror; la calidad y los sesgos dependen de cada modelo upstream.
- `voice_hi` y `voice_ja` están bajo CC-BY-NC-SA-4.0: uso exclusivamente no comercial; no pueden emplearse en productos comerciales.
- Las voces Piper ar_JO-kareem, de_DE-ramona, ru_RU-irina y zh_CN-huayan no están espejadas por licencias de dataset desconocidas o no confirmadas; la app las descarga de rhasspy/piper-voices.
- Riesgo de alucinación en ASR: los modelos transducer/CTC pueden producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no cubiertos.
- Cobertura de idiomas desigual: no todos los idiomas tienen ASR y TTS; por ejemplo, el nepalí solo dispone de TTS (Piper), no de ASR en este paquete.
- El mirror no está afiliado a los autores originales; cualquier problema de licencia debe resolverse contra los repositorios upstream.
- La fecha de creación (2026-11-28) y la mención a un reemplazo de asset el 19 de noviembre de 2026 indican que el paquete está pensado para congelar versiones; no recibirá actualizaciones de los modelos subyacentes salvo que el autor lo decida.
- En producción, conviene verificar el `SHA256SUMS.txt` antes de cargar cualquier fichero, ya que el propio autor advierte de que los assets upstream pueden cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanjayamaharjan/meeting-translator-models
- Fichero de licencias: https://huggingface.co/sanjayamaharjan/meeting-translator-models/blob/main/LICENSES.md
- NVIDIA Parakeet TDT 0.6B v3 (upstream): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversion sherpa-onnx de Parakeet: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- ReazonSpeech k2 v2 ja-en (mirror): https://huggingface.co/csukuangfj/reazonspeech-k2-v2-ja-en
- Omnilingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
- Releases de modelos ASR de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models
- Modelos de speaker embedding (sherpa-onnx): https://huggingface.co/csukuangfj/speaker-embedding-models
- 3D-Speaker (CAM++): https://github.com/modelscope/3D-Speaker
- Piper voices: https://huggingface.co/rhasspy/piper-voices
- X-ASR: https://github.com/Gilgamesh-J/X-ASR
- X-ASR zh-en (card): https://huggingface.co/GilgameshWind/X-ASR-zh-en
- VITS sherpa-onnx (zh-aishell3): https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/vits.html
- Dataset AISHELL-3: https://www.openslr.org/93/
