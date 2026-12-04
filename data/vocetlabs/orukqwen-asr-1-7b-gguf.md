# vocetlabs/orukqwen-asr-1.7b-gguf

## Resumen

OrukQwen-ASR 1.7B GGUF (Q4_K_M) es una conversión cuantizada del modelo de reconocimiento automático del habla `oruk/orukqwen-asr-1.7b`, publicada por vocetlabs como artefacto de distribución para Vocet, una aplicación de dictado para macOS. El modelo original es un ajuste fino (fine-tune) de Qwen3-ASR 1.7B, desarrollado por el equipo Qwen de Alibaba bajo licencia Apache 2.0, y especializado en transcripción de voz en inglés. Esta variante GGUF no introduce entrenamiento adicional: solo convierte los pesos originales a formato GGUF y los cuantiza a Q4_K_M para su uso en inferencia local.

El interés de esta ficha radica en que ejemplifica el patrón de despliegue de modelos ASR pequeños en dispositivos de consumo: un modelo de aproximadamente 2.038 millones de parámetros (2,038 mil millones), empaquetado en un único fichero de 1,32 GB, pensado para ejecutarse en local con el runtime transcribe.cpp. No es un modelo conversacional de propósito general ni funciona con llama.cpp; su único cometido es transcribir audio a texto en inglés.

La relevancia actual es doble: por un lado, demuestra la madurez de las herramientas de conversión a GGUF aplicadas a modelos de audio (no solo a LLM de texto); por otro, ilustra cómo un modelo base de ASR puede redistribuirse como artefacto de aplicación concreta, con licencia permisiva y trazabilidad de revisión y hash del fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3-ASR 1.7B; arquitectura del transformer de audio no detallada en la informacion proporcionada) |
| Parametros totales | 2.038.078.608 (dato real de safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica version publicada en este repositorio) |
| Idiomas soportados | ingles (en); el modelo original esta ajustado para ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `orukqwen-asr-1.7b-Q4_K_M.gguf`, 1.319.830.656 bytes) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3-ASR 1.7B, el sistema de reconocimiento automático del habla del equipo Qwen de Alibaba. Según la model card, el ajuste fino (realizado por el autor original, oruk) está orientado al inglés y no produce por sí mismo mayúsculas ni puntuación; esa normalización se delega a un paso de limpieza posterior en la aplicación que lo consume. No se detalla en la información proporcionada la composición del dataset de ajuste fino, el número de tokens de audio empleados, ni si hubo etapas de RLHF o DPO.

La conversión a GGUF se realizó con transcribe.cpp en el commit `db678a03`, aplicando cuantización Q4_K_M. No se realizó ningún entrenamiento ni modificación de los pesos más allá de la conversión y cuantización. El fichero resultante tiene un SHA-256 documentado (`057471662f060800a6374708ad679d4abe51775e52ca591a88ea4ade78b273bb`), lo que permite verificar la integridad de la descarga. Es importante subrayar que este modelo no es un modelo de chat de llama.cpp: requiere el runtime transcribe.cpp, específico para transcripción de audio.

## Capacidades

- Transcripción de voz a texto en inglés (speech-to-text).
- Reconocimiento automático del habla en modo dictado, orientado a audio de micrófono de un solo hablante.
- No genera puntuación ni mayúsculas de forma nativa; requiere un paso de postprocesado externo.
- No soporta tool calling ni function calling (no es un modelo de lenguaje conversacional).
- No soporta razonamiento multi-paso ni uso como agente.
- Capacidades multilingües limitadas al inglés; no se documentan otros idiomas.
- No dispone de modo thinking, visión ni audio de salida.
- Inferencia local en dispositivo mediante transcribe.cpp.

## Casos de uso

- Dictado en aplicaciones de escritorio: es el caso de uso nativo del artefacto, que alimenta la app Vocet en macOS; el modelo transcribe la voz del usuario en local y un paso de limpieza añade puntuación y mayúsculas.
- Transcripción de notas de voz en local: integrable en herramientas de productividad que necesiten convertir grabaciones cortas en texto sin enviar audio a la nube, gracias a su tamaño de 1,32 GB en Q4_K_M.
- Subtitulado o indexación de audio de un solo hablante en inglés: útil para generar borradores de transcripción que luego se revisan, dado que no produce puntuación automática.
- Prototipado de pipelines ASR embebidos: sirve como modelo de referencia para evaluar transcribe.cpp en hardware de consumo antes de escalar a modelos mayores.
- Aplicaciones de accesibilidad: dictado por voz para usuarios con movilidad reducida en entornos de escritorio, con inferencia totalmente offline.
- Investigación en cuantización de modelos de audio: al ser un GGUF Q4_K_M documentado con hash y commit de conversión, permite reproducir experimentos de calidad frente al modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-2 GB en Q4_K_M (el fichero pesa 1,32 GB; el runtime añade overhead de contexto y buffers de audio).
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cualquier GPU con 2-4 GB de VRAM libre es suficiente en teoría.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con al menos 2-4 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: exclusivamente transcribe.cpp (commit `db678a03` documentado); no es compatible con llama.cpp, vLLM, TGI ni Ollama como modelo de chat.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| orukqwen-asr-1.7b-gguf (este) | ~2,04 B | no disponible | en | Apache 2.0 | GGUF / transcribe.cpp |
| oruk/orukqwen-asr-1.7b (original) | ~2,04 B | no disponible | en | Apache 2.0 | safetensors / no disponible |
| Whisper large-v3 (referencia ASR) | ~1,55 B | 30 s de audio por ventana | multilingue | MIT | safetensors, GGUF (whisper.cpp) |
| Qwen3-ASR 1.7B (modelo base) | ~1,7 B | no disponible | multilingue | Apache 2.0 | safetensors |

Nota: los datos de Whisper large-v3 y Qwen3-ASR 1.7B se incluyen como referencia de categoría; no se dispone de comparación de rendimiento publicada entre ellos y este modelo en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está ajustado para inglés y no se documentan otros idiomas.
- No genera puntuación ni mayúsculas de forma nativa; cualquier uso en producción requiere un paso de postprocesado.
- Riesgo de alucinación en audio con ruido, acentos no cubiertos por el ajuste fino o habla solapada; no se documentan métricas de error (WER) en la información disponible.
- No es un modelo conversacional: no admite tool calling, agentes ni instrucciones de sistema.
- Dependencia estricta del runtime transcribe.cpp; no funciona en ecosistemas llama.cpp/Ollama.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de atribución a los autores originales (oruk y el equipo Qwen).
- Este repositorio es una redistribución de un tercero; la responsabilidad sobre cambios en el modelo original recae en sus autores.
- No se dispone de información sobre sesgos demográficos o acústicos del ajuste fino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vocetlabs/orukqwen-asr-1.7b-gguf
- Modelo base: https://huggingface.co/oruk/orukqwen-asr-1.7b
- Runtime de inferencia: https://github.com/handy-computer/transcribe.cpp
- Aplicación Vocet: https://vocetlabs.com
