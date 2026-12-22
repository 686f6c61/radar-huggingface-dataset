# shuko-tuto/skvoznyak-translate-models

## Resumen

`skvoznyak-translate-models` es un repositorio de pesos empaquetados que reúne todos los modelos que necesita la aplicación skvoznyak-translate, una herramienta de traducción de voz en tiempo real entre ruso e inglés en ambos sentidos. No es un modelo único, sino un conjunto de artefactos heterogéneos (detección de actividad de voz, reconocimiento de habla, traducción de texto y síntesis de voz) con un total de 4.954.823.665 parámetros declarados en los metadatos del Hub y un tamaño de 16,9 GB.

El componente central de traducción es Gemma 4 E4B instruction-tuned en un único fichero GGUF Q8_0 de 8,0 GB (licencia Apache-2.0), que traduce el texto transcrito en ambos sentidos. El reconocimiento se cubre con GigaAM-v4 RNN-T convertido a ONNX para ruso (1,0 GB) y Whisper large-v3-turbo convertido a ggml para inglés (1,6 GB). La voz se genera con Piper (voces `en_US-ljspeech-high` y `ru_RU-denis-medium`) y, de forma opcional, con Fish Audio S2-Pro convertido a GGUF Q8_0.

Es relevante ahora porque empaqueta un pipeline completo de traducción de voz en streaming en formatos ejecutables localmente (ONNX, GGUF, ggml) con sumas de verificación SHA256, lo que simplifica el despliegue offline y la reproducibilidad, aunque la licencia global es "other" con condiciones por carpeta y una componente (Fish Audio S2-Pro) restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline heterogéneo: Silero VAD v6.3, GigaAM-v4 RNN-T, Whisper large-v3-turbo, Gemma 4 E4B-it, Piper y Fish Audio S2-Pro |
| Parametros totales | 4.954.823.665 (metadatos del Hub; suma de todos los ficheros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (Gemma 4 E4B y Fish Audio S2-Pro); 16-bit (Whisper ggml); float32 (mel filterbank y ventana de GigaAM); ONNX con formas de entrada fijas |
| Idiomas soportados | ru, en |
| Licencia | other / per-folder (MIT para Silero VAD, GigaAM, Whisper, voces Piper; Apache-2.0 para Gemma 4 E4B; CC BY-SA 4.0 para la tabla de pronunciación rusa; Fish Audio S2-Pro solo no comercial) |
| Formato de pesos | ONNX, GGUF, ggml, ficheros Piper (voces y lexicon.tsv) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta y, en varios casos, convierte modelos de terceros para que la aplicación skvoznyak-translate los ejecute localmente. La cadena de procesamiento tiene cuatro etapas: detección de actividad de voz con Silero VAD v6.3 (2 MB, sin modificar), reconocimiento de habla con GigaAM-v4 RNN-T para ruso (exportado a ONNX con formas de entrada fijas y simplificado para ejecutarse como CUDA graphs; incluye decoder, joint, vocabulario, ventana y filterbank mel en float32) o Whisper large-v3-turbo para inglés (convertido a ggml 16-bit), traducción con Gemma 4 E4B instruction-tuned en un único GGUF Q8_0, y síntesis de voz con Piper o, opcionalmente, Fish Audio S2-Pro.

Las conversiones documentadas incluyen la exportación de GigaAM con su propio exportador de streaming, la conversión de Whisper al formato de whisper.cpp, la generación de tablas de pronunciación `word<TAB>phonemes` (palabras inglesas del CMU Pronouncing Dictionary y palabras rusas de FrequencyWords, procesadas con espeak-ng una vez sin incluir espeak-ng en el repo) y la fusión de transformers y códec de Fish Audio S2-Pro en un único GGUF Q8_0. No se proporcionan datos sobre tokens de entrenamiento, composición de datasets ni uso de RLHF o DPO, ya que los modelos son de terceros.

## Capacidades

- Reconocimiento de voz en streaming en ruso (GigaAM-v4 RNN-T) e inglés (Whisper large-v3-turbo).
- Detección de actividad de voz (VAD) con Silero VAD v6.3 para segmentar el habla.
- Traducción de texto ruso-inglés e inglés-ruso mediante Gemma 4 E4B instruction-tuned.
- Síntesis de voz con Piper (voces `en_US-ljspeech-high` y `ru_RU-denis-medium`) y, opcionalmente, con Fish Audio S2-Pro para una voz "más viva".
- Traducción de voz en tiempo real en ambos sentidos (pipeline completo).
- Clonación de voz con Fish Audio S2-Pro a partir de una grabación de referencia de 10-30 s con transcripción exacta.
- Ejecución local en formatos ONNX, GGUF y ggml (compatible con llama.cpp y whisper.cpp).
- Verificación de integridad mediante fichero `SHA256SUMS`.

## Casos de uso

- Traducción simultánea en videollamadas entre hablantes de ruso e inglés: la cadena VAD + ASR + Gemma 4 E4B + TTS permite transcribir, traducir y sintetizar la voz en streaming sin salir del equipo local.
- Subtitulado en directo de conferencias bilingües: GigaAM-v4 y Whisper large-v3-turbo cubren el reconocimiento y Gemma 4 E4B produce el texto traducido, con la ventaja de ejecutarse offline y evitar enviar audio a servicios externos.
- Atención al cliente en centros de contacto con clientes rusófonos: el pipeline traduce en tiempo real las intervenciones del agente al ruso y las del cliente al inglés, manteniendo los datos dentro de la infraestructura propia.
- Asistencia presencial para viajeros o personal sanitario: despliegue en portátil con modelos ONNX y GGUF que funciona sin conexión, útil en entornos con conectividad limitada.
- Generación de doblaje de vídeos o pódcasts: el pipeline puede procesar grabaciones por lotes y producir pistas de audio traducidas con Piper o, si se requiere mayor naturalidad y el uso es no comercial, con Fish Audio S2-Pro.
- Investigación en traducción de voz de baja latencia: el repositorio ofrece un punto de partida reproducible con checksums y modelos ya convertidos a formatos de inferencia eficientes para experimentar con el pipeline completo.
- Integración en aplicaciones de accesibilidad: transcripción y traducción en vivo de conversaciones para usuarios con discapacidad auditiva o para personas que no comparten idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que, en los 36 clips de prueba del proyecto, las palabras y sus tiempos producidos por GigaAM-v4 en ONNX coinciden con los del modelo PyTorch original.

## Requisitos de hardware

- VRAM estimada para inferencia: el componente más pesado es Gemma 4 E4B en Q8_0 (8,0 GB de pesos), por lo que se necesitan aproximadamente 9-10 GB de VRAM para cargarlo con margen. Fish Audio S2-Pro Q8_0 añade 6,1 GB adicionales si se usa. Whisper large-v3-turbo ggml (1,6 GB) y GigaAM-v4 ONNX (1,0 GB) son ligeros en comparación.
- GPU recomendadas: NVIDIA con al menos 16 GB de VRAM para el pipeline completo con Gemma 4 E4B (RTX 4080, RTX 4090, A10, L4); A100 o H100 para mayor concurrencia o latencia más baja. La conversión de GigaAM a formas fijas está pensada para ejecutarse como CUDA graphs.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más para el modo básico (Gemma 4 E4B Q8_0 + ASR + VAD + Piper). Con Fish Audio S2-Pro harían falta aproximadamente 16 GB o más.
- Opciones de despliegue: llama.cpp para Gemma 4 E4B y Fish Audio S2-Pro (GGUF), whisper.cpp para Whisper (ggml), runtime ONNX para GigaAM-v4 y Silero VAD, y Piper para la síntesis de voz. La descarga completa se realiza con `hf download shuko-tuto/skvoznyak-translate-models --local-dir models`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo / solucion | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skvoznyak-translate-models | Pipeline completo ASR + MT + TTS local (ru/en) | 4.954.823.665 en total | no disponible | other / per-folder | Hugging Face |
| SeamlessM4T (Meta) | Modelo único de traducción de voz y texto | no disponible | no disponible | no disponible | Hugging Face |
| Whisper + NLLB + TTS (pipeline manual) | Combinación de modelos separados | variable | variable | MIT / CC-BY-NC / variable | Hugging Face |
| Servicios comerciales de traducción simultánea | API en la nube | no aplica | no aplica | propietaria | SaaS |

La ventaja diferencial de este repositorio frente a pipelines manuales es el empaquetado listo para usar en formatos locales (ONNX, GGUF, ggml) con checksums y una disposición de carpetas que la aplicación consume directamente. Frente a soluciones en la nube, ofrece privacidad y funcionamiento offline, a costa de requerir hardware local y de una licencia fragmentada por componentes.

## Limitaciones y advertencias

- La licencia es "other" con condiciones por carpeta: Fish Audio S2-Pro está restringida a uso no comercial, y la tabla de pronunciación rusa de Piper es CC BY-SA 4.0, lo que puede afectar a la distribución de productos derivados.
- El repositorio no es un modelo único sino un conjunto de artefactos de terceros; la calidad final depende de cada componente y de la integración que haga la aplicación.
- Solo cubre ruso e inglés; no hay soporte para otros idiomas.
- No se publican benchmarks de calidad de traducción ni de latencia, por lo que el rendimiento real debe medirse en el caso de uso concreto.
- La conversión de GigaAM a ONNX con formas fijas puede limitar la flexibilidad ante entradas de duración distinta a la esperada por la aplicación.
- El uso de voces de referencia en Fish Audio S2-Pro exige tener derechos sobre la grabación; la model card lo advierte explícitamente.
- El tamaño total del repositorio (16,9 GB) puede ser un obstáculo para despliegues con almacenamiento limitado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al depender de Gemma 4 E4B para la traducción, hereda las limitaciones de ese modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shuko-tuto/skvoznyak-translate-models
- Silero VAD: https://huggingface.co/snakers4/silero-vad
- GigaAM: https://huggingface.co/salute-developers/GigaAM
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Gemma 4 E4B-it GGUF: https://huggingface.co/ggml-org/gemma-4-E4B-it-GGUF
- Gemma 4 E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Piper voices: https://huggingface.co/rhasspy/piper-voices
- Fish Audio S2-Pro: https://huggingface.co/fishaudio/s2-pro
