# OmkarVahile/whisper-small-sinhala-ggml-q5

## Resumen

`OmkarVahile/whisper-small-sinhala-ggml-q5` es una exportación cuantizada en formato GGML (Q5_0) del modelo de reconocimiento automático del habla `SinhaSpeech/whisper-small-sinhala-run12-best`, un Whisper Small ajustado para cingalés. El modelo lo publica el usuario OmkarVahile y deriva de un fine-tuning comunitario (SinhaSpeech) sobre la arquitectura Whisper Small de OpenAI.

El objetivo es ofrecer reconocimiento de voz offline en cingalés para Android y escritorio, integrado en la herramienta Phravia, mediante un único fichero `ggml-q5_0.bin` de 175.209.680 bytes (unos 0,17 GB) ejecutable con whisper.cpp v1.8.3. La relevancia radica en que reduce un modelo Whisper Small (~244 M de parámetros) a un binario cuantizado de ~167 MiB apto para dispositivos con recursos limitados, manteniendo la licencia Apache 2.0 del upstream.

La información pública disponible es escasa: el repositorio tiene 0 descargas y 0 likes, no se publican métricas de calidad ni datos del conjunto de entrenamiento, y la model card se limita a documentar la procedencia y el proceso de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) exportado a GGML para whisper.cpp |
| Parametros totales | Aproximadamente 244 M (heredados de Whisper Small; no indicado explícitamente en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana estándar de Whisper Small de 30 s de audio; no detallada en la model card) |
| Tipos de cuantizacion | Q5_0 (ggml-q5_0.bin) generada con whisper-quantize de whisper.cpp v1.8.3 |
| Idiomas soportados | Cingalés (si) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGML binario (`ggml-q5_0.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small, un transformer encoder-decoder diseñado para reconocimiento del habla, ajustado en cingalés por el proyecto SinhaSpeech (commit `96eac6280bc937432db4b58c5ec2641826732552`). La model card de esta ficha no documenta el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO durante el ajuste.

La aportación de esta versión es únicamente la conversión y cuantización: los pesos en formato de Hugging Face se transformaron con `convert-h5-to-ggml.py` y se cuantizaron a Q5_0 con `whisper-quantize` de whisper.cpp v1.8.3, produciendo un fichero de 175.209.680 bytes con SHA-256 `8a3cfb5c0cd48f23ad393f9689b1357fde326757e3553ca38391cedb5d57716c`. El tag `whisper.cpp` y el identificador de la toolchain (`v1.8.3`) indican que el artefacto está pensado para inferencia en CPU y dispositivo móvil sin GPU.

## Capacidades

- Reconocimiento automático del habla en cingalés (tarea `automatic-speech-recognition`) sobre ficheros de audio o streaming en whisper.cpp.
- Transcripción offline en Android y escritorio mediante el binario GGML.
- Inferencia en CPU sin dependencias de GPU ni de servicios en la nube.
- Cumplimiento de la licencia Apache 2.0 del upstream (sin notas de uso adicionales en la model card).
- Soporte de una única ventana de audio por pasada según el comportamiento estándar de Whisper Small, aunque la model card no especifica el límite de duración.
- No hay constancia en la información disponible de soporte de tool calling, agentes, visión, audio aparte de ASR, ni modo de razonamiento.

## Casos de uso

- Reconocimiento de voz offline en Android: el fichero GGML Q5_0 puede cargarse con whisper.cpp/JNI en la app Phravia para transcribir dictado en cingalés sin red, con un peso de ~167 MiB compatible con móviles de gama media.
- Transcripción de reuniones o notas de voz en dispositivos de escritorio: ejecutable con `whisper.cpp` en CPU, permite convertir grabaciones en cingalés a texto en local sin subir el audio a la nube.
- Subtitulado de vídeos y audios en cingalés: el binario puede integrarse en pipelines que procesan archivos WAV y generan transcripciones posteriores a la grabación.
- Transcripción de atención al cliente: grabaciones en cingalés pueden transcribirse localmente para alimentar bases de conocimiento o sistemas de búsqueda sin exponer datos fuera del entorno.
- Investigación en ASR de bajo recurso: utilizable como punto de partida en experimentos con cingalés gracias a la licencia Apache 2.0 y a la procedencia documentada del commit upstream.
- Prototipado y demostraciones: al ser un único fichero GGML, permite montar demos en Raspberry Pi o portátiles sin GPU con el toolkit whisper.cpp v1.8.3.
- Integración en asistentes de voz de código abierto: puede combinarse con modelos de texto y TTS locales para construir un pipeline de voz completo en cingalés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en GPU; el modelo Q5_0 ocupa ~167 MiB en disco y requiere del orden de unos cientos de MiB de RAM al cargarse en whisper.cpp (el encabezado de la model card indica 175.209.680 bytes para el binario).
- GPU recomendadas: no requerida; al ser GGML con cuantización Q5_0 está pensado para CPU. No se documenta backend CUDA ni recomendaciones específicas (A100, H100, RTX 4090 u otras).
- Cabe en GPU consumer: sí, pero su uso previsto es CPU/Whisper.cpp; ejecutar Whisper Small en una RTX 4090 o cualquier GPU con al menos ~1 GB de VRAM sobrada sería posible si se usara un backend GPU, dato no documentado.
- Opciones de despliegue: whisper.cpp v1.8.3, integración en Android mediante JNI (app Phravia), escritorio Windows/Linux/macOS. No se indica soporte en Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-sinhala-ggml-q5 (este) | ~244 M (Whisper Small) | No disponible (ventana estándar Whisper) | No disponible (sin benchmarks publicados) | Apache 2.0 | Hugging Face (0 descargas) |
| SinhaSpeech/whisper-small-sinhala-run12-best | ~244 M (Whisper Small) | No disponible | No disponible | Apache 2.0 | Hugging Face (upstream) |
| Whisper Small original (openai/whisper-small) | 244 M | 30 s de audio por ventana | Rendimiento multilingüe publicado por OpenAI, no comparable en cingalés | MIT | Hugging Face |
| Modelos ASR en cingalés alternativos | No disponibles en la información proporcionada | — | — | — | — |

## Limitaciones y advertencias

- La model card no documenta métricas de calidad (WER/CER) en cingalés, por lo que el rendimiento real es desconocido.
- No se especifican datos del dataset de entrenamiento ni sesgos conocidos; el modelo hereda los sesgos del fine-tuning comunitario y del Whisper Small original.
- Riesgo de alucinación en segmentos con silencio, ruido o audio fuera de dominio (comportamiento típico de Whisper), pero no cuantificado para este fine-tuning.
- Soporte exclusivo de cingalés (si) según la model card; no se detalla multilingüismo adicional.
- No se documenta la duración máxima de audio admitida por ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y notificación; no se indica ningún aviso adicional en la model card.
- Fichero único `ggml-q5_0.bin` con SHA-256 concreto; cualquier distribución debe verificar la integridad y fijar la versión de whisper.cpp (v1.8.3 recomendada) por compatibilidad de formato GGML.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; escaso mantenimiento y soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/OmkarVahile/whisper-small-sinhala-ggml-q5
- Modelo base: https://huggingface.co/SinhaSpeech/whisper-small-sinhala-run12-best
- Repositorio de la aplicación Phravia: https://github.com/Omkar-glitch/VoiceFlow-Android
