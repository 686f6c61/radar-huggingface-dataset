# Su2b/whisper-small

## Resumen

Su2b/whisper-small es una copia sin modificaciones del modelo Whisper Small de OpenAI en su variante compilada a ONNX para navegadores web (build de onnx-community), publicada por Su2b para fijar la versión exacta con la que fue probado en su sitio. No es un modelo nuevo ni un fine-tuning: es un espejo de artefactos ya existentes que mantiene la licencia Apache 2.0 del original.

Whisper Small es un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder transformer con 244 millones de parámetros, entrenado por OpenAI sobre unas 680.000 horas de audio etiquetado (de las cuales unas 117.000 horas son audio no inglés). El objetivo es transcribir voz a texto y traducir audio de múltiples idiomas al inglés.

Su relevancia aquí es práctica: al estar exportado a ONNX con soporte de transformers.js, permite ejecutar ASR directamente en el navegador del cliente sin servidor, con un tamaño de repositorio de 0,7 GB. La ficha describe el modelo base y el build; los datos específicos de Su2b son mínimos (cero descargas, dos likes, sin idiomas declarados en los metadatos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 244 millones (modelo base openai/whisper-small) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana (entrada de audio); 448 tokens de contexto en el decoder |
| Tipos de cuantizacion | ONNX; el build de onnx-community incluye variantes cuantizadas (el repo pesa 0,7 GB) |
| Idiomas soportados | No disponibles en los metadatos del repo; el modelo base Whisper Small cubre 99 idiomas según OpenAI |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (biblioteca transformers.js) |

## Arquitectura y entrenamiento

Whisper Small sigue la arquitectura Whisper de OpenAI: un encoder que procesa espectrogramas Mel de audio de 30 segundos y un decoder autoregresivo que genera tokens de texto. Es un modelo denso de 244 millones de parámetros, sin mezcla de expertos. La innovación principal del diseño original es el entrenamiento multitarea: transcripción, traducción a inglés y detección de idioma comparten un único modelo entrenado sobre un corpus masivo y multilingüe de aproximadamente 680.000 horas de audio supervisado.

Los datos concretos de entrenamiento, la composición exacta del dataset y los procedimientos de ajuste (RLHF/DPO) no están documentados en la información proporcionada para este repo. Esta copia de Su2b no modifica el modelo: reproduce el build de onnx-community/whisper-small en el commit 36050c46d777d46dc4b5f43f6d90574fc38f8732, pensado para ejecución en navegador mediante transformers.js.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en múltiples idiomas.
- Traducción de audio en otros idiomas al inglés.
- Detección del idioma hablado.
- Segmentación temporal de la transcripción (timestamps a nivel de token/segmento).
- Ejecución en navegador mediante ONNX Runtime y transformers.js, sin backend.
- No incluye tool calling, agentes, visión ni modo de razonamiento; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción en el cliente sin servidor: integrar el modelo ONNX en una aplicación web con transformers.js para transcribir notas de voz o grabaciones de reuniones localmente, evitando enviar audio a un backend y reduciendo costes de infraestructura.
- Subtitulado de vídeo en el navegador: generar subtítulos a partir de la pista de audio de un vídeo subido por el usuario usando los timestamps del modelo, con la ventaja de que el procesamiento ocurre en el dispositivo.
- Dictado en aplicaciones web: convertir voz a texto en campos de formulario o editores, aprovechando que el modelo corre en el cliente y no requiere conexión a un servicio de ASR de pago.
- Accesibilidad en tiempo real (con latencia moderada): asistencia para personas con dificultades auditivas en vídeos o grabaciones, procesando ventanas de 30 segundos de audio.
- Traducción de contenido hablado al inglés: transcribir y traducir entrevistas o podcasts de otros idiomas para su posterior publicación o indexación.
- Prototipado rápido de pipelines ASR: usar el build ONNX como referencia reproducible (versión fijada por commit) en pruebas de integración o demos de aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de Su2b no incluye métricas propias; el modelo base openai/whisper-small sí tiene resultados publicados por OpenAI (por ejemplo, WER en Common Voice y LibriSpeech), pero esos datos no figuran en la información proporcionada y no se reproducen aquí.

## Requisitos de hardware

- El modelo base tiene 244 millones de parámetros; en fp32 ocupa aproximadamente 1 GB y en cuantización int8 alrededor de 250-300 MB, aunque el repo ONNX pesa 0,7 GB en total con sus variantes.
- Ejecución en navegador con transformers.js y ONNX Runtime Web (WebGPU o WASM); no requiere GPU dedicada en servidor.
- En GPU de servidor, el modelo cabe holgadamente en cualquier tarjeta consumer (RTX 3060, RTX 4090) y en A100/H100, aunque está sobredimensionado para ellas.
- Opciones de despliegue: transformers.js en navegador, ONNX Runtime, y el modelo base también puede servirse con vLLM/TGI no aplica (es ASR); para servidor se usaría transformers o faster-whisper con los pesos originales de openai/whisper-small.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Su2b/whisper-small (copia ONNX) | 244 M | 30 s por ventana | Apache 2.0 | Hugging Face, transformers.js |
| openai/whisper-small | 244 M | 30 s por ventana | Apache 2.0 | Hugging Face, pesos originales |
| openai/whisper-base | 74 M | 30 s por ventana | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por ventana | Apache 2.0 | Hugging Face |

La diferencia entre esta copia y openai/whisper-small es el formato: esta versión está exportada a ONNX para navegador, mientras que el original usa pesos PyTorch/safetensors. Frente a whisper-base es más precisa a costa de mayor tamaño; frente a whisper-medium es más ligera y rápida pero con menor precisión.

## Limitaciones y advertencias

- Es una copia sin cambios de un build de terceros; la responsabilidad de mantenimiento y actualizaciones recae en el repositorio original onnx-community/whisper-small.
- El modelo base Whisper tiene sesgos conocidos: peor rendimiento en acentos no estándar, audio con ruido o habla solapada, y puede alucinar texto en silencios o segmentos ambiguos.
- La ventana de audio es de 30 segundos por inferencia; audios más largos requieren segmentación y pueden perder coherencia entre fragmentos.
- Los metadatos del repo no declaran idiomas soportados; la cobertura multilingüe proviene del modelo base y debe verificarse por caso de uso.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribución del modelo original.
- No apto para tareas fuera de ASR (no es un modelo de chat ni de razonamiento).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Su2b/whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Build ONNX para navegador: https://huggingface.co/onnx-community/whisper-small/tree/36050c46d777d46dc4b5f43f6d90574fc38f8732
- Sitio del autor: https://su2b.com
