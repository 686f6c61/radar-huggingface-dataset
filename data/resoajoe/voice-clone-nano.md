# resoajoe/voice-clone-nano

## Resumen

voice-clone-nano es un clasificador de audio minúsculo (46.913 parámetros, 187 KB en formato ONNX) desarrollado por resoajoe y publicado bajo licencia MIT. Su objetivo es detectar voz sintética o clonada en tiempo real (< 1 ms) en llamadas WebRTC, actuando como señal de riesgo estadístico frente a ataques de deepfake de voz. El repositorio se creó el 29 de diciembre de 2026 y no registra descargas ni likes.

El modelo opera sobre una representación espectral de doble canal con forma (1, 2, 40, 98) correspondiente a 1 segundo de audio a 16 kHz, combinando Log-Mel y un banco de filtros de frecuencia lineal para exponer artefactos de vocoder neuronal en la banda de 4–8 kHz. Está endurecido con respuestas de impulso (RIR) reales del dataset MIT y compresión real de WebRTC con `ffmpeg libopus` a 16–24 kbps aplicada de forma idéntica a audio real y sintético.

Es relevante ahora como componente ligero de antispoofing desplegable en navegador o en el borde, pero su alcance es muy limitado: obtiene resultados excelentes contra el sintetizador visto en entrenamiento (VITS) y fracasa en transferencia cero contra un sintetizador no visto (SpeechT5 + HiFi-GAN), con ROC-AUC de 0,3614 y EER del 59,9 %. El propio autor lo describe como señal estadística que debe acompañarse de procedencia criptográfica, nunca como prueba única.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio en ONNX; representación espectral de doble canal) |
| Parámetros totales | 46.913 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana fija de 1 s de audio a 16 kHz) |
| Tipos de cuantización | no disponible (pesos ONNX de 187 KB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red, solo el tamaño (46.913 parámetros) y la representación de entrada: un tensor (1, 2, 40, 98) de 1 segundo a 16 kHz con doble canal (Log-Mel + banco de filtros de frecuencia lineal), normalizado por RMS. El segundo canal está orientado a detectar artefactos de vocoder en 4–8 kHz.

El entrenamiento emplea LibriSpeech (`librispeech_asr`) para habla real, con particiones estrictamente disjuntas por hablante, y respuestas de impulso de sala reales de `MIT_environmental_impulse_responses` (68 salas de evaluación estrictamente no vistas). Los spoofs sintéticos se generan con `facebook/mms-tts-eng` (VITS, en familia) y se evalúa transferencia cero con `microsoft/speecht5_tts` + HiFi-GAN, nunca visto en entrenamiento. Se aplica compresión `ffmpeg libopus` a 16–24 kbps por igual a audio real y sintético. No se reporta número de tokens ni uso de RLHF/DPO (no aplica en un clasificador de audio).

## Capacidades

- Clasificación binaria de audio para detección de voz sintética o clonada (deepfake detection / antispoofing).
- Inferencia en tiempo real con latencia inferior a 1 ms, apta para navegador o dispositivos de borde.
- Entrada de ventana fija: 1 segundo de audio a 16 kHz con doble representación espectral.
- Mecanismo de rechazo: devuelve `unknown` en silencio (RMS < -45 dBFS), clips con menos de 0,5 s de habla activa o puntuaciones en la banda incierta [0,35, 0,65].
- Robusta a respuestas de impulso de sala reales y compresión Opus de WebRTC (16–24 kbps).
- No soporta generación de texto, tool calling, agentes, visión, audio generativo ni capacidades multilingües.

## Casos de uso

- Filtro preliminar en llamadas WebRTC: integrado en el flujo de audio de una aplicación tipo 4kChat, puntúa cada segundo de audio con latencia inferior a 1 ms para marcar segmentos sospechosos antes de un análisis más profundo.
- Señal de riesgo en autenticación de voz: combinado con procedencia criptográfica (por ejemplo, `resoa-sframe`), eleva alertas cuando la puntuación cae fuera de la banda incierta, sin sustituir la verificación criptográfica.
- Despliegue en el borde o navegador: sus 187 KB en ONNX caben en cualquier entorno con ONNX Runtime Web o WASM, permitiendo detección local sin enviar audio a la nube.
- Monitorización de calidad en plataformas de contenido: preclasificación rápida de clips de 1 segundo para priorizar revisión humana en pipelines de moderación de audio.
- Investigación en antispoofing: punto de partida reproducible (licencia MIT, datasets públicos) para comparar representaciones espectrales y robustez frente a RIR y compresión Opus.
- Pruebas de regresión en pipelines de TTS: detectar si un sintetizador en producción se parece al dominio visto (VITS) o queda fuera de distribución, dado el drástico descenso de rendimiento con sintetizadores no vistos.

## Benchmarks y rendimiento

| Split de evaluación | ROC-AUC | EER | AP | Mejor escalar simple (AUC / AP) |
|---|---:|---:|---:|---:|
| Sintetizador visto (VITS, hablantes no vistos) | 0,9991 | 1,4 % | 0,9990 | 0,7152 / 0,6873 |
| Sintetizador no visto en transferencia cero (SpeechT5 + HiFi-GAN) | 0,3614 | 59,9 % | 0,0923 | 0,6992 / 0,2089 |

Evaluado con hablantes no vistos de LibriSpeech, 68 salas reales de MIT no vistas y compresión Opus a 16–24 kbps. No se han probado clonadores comerciales propietarios (ElevenLabs, OpenAI Realtime, Cartesia).

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el artefacto pesa 187 KB en ONNX y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU, navegador (ONNX Runtime Web/WASM) y dispositivos de borde.
- Cabe en cualquier GPU de consumo y en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (nativo, Web, WASM); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: inferior a 1 ms por ventana de 1 segundo según el autor. Throughput no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El propio autor compara el modelo frente a "escalares simples" (AUC/AP de 0,7152/0,6873 en el split visto y 0,6992/0,2089 en transferencia cero), pero no se identifican alternativas específicas de detección de deepfake de voz con las que contrastar parámetros, contexto, licencia o disponibilidad.

## Limitaciones y advertencias

- Transferencia cero fallida: frente a un sintetizador no visto (SpeechT5 + HiFi-GAN) el ROC-AUC cae a 0,3614 y el EER sube al 59,9 %, por debajo de un escalar simple (AUC 0,6992). No generaliza a sintetizadores fuera del dominio de entrenamiento.
- Clonadores comerciales propietarios (ElevenLabs, OpenAI Realtime, Cartesia) no han sido evaluados; el comportamiento en producción frente a ellos es desconocido.
- No debe usarse como veredicto único de identidad o fraude; el autor lo define como señal de riesgo estadístico que debe acompañarse de procedencia criptográfica.
- Mecanismo de rechazo obligatorio en la práctica: devolver `unknown` en silencio (RMS < -45 dBFS), clips con menos de 0,5 s de habla activa o puntuaciones en [0,35, 0,65]; ignorarlo produce falsos positivos y negativos.
- Ventana fija de 1 segundo a 16 kHz: no procesa clips más largos sin segmentación previa ni audio de otras frecuencias de muestreo sin remuestreo.
- Idiomas soportados no disponibles; los datos de entrenamiento son LibriSpeech (inglés) y TTS en inglés, por lo que el comportamiento en otros idiomas no está caracterizado.
- Sesgos conocidos no documentados; el repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción.
- Licencia MIT: permite uso comercial sin restricciones, pero sin garantías del autor.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/voice-clone-nano
- Repositorio de procedencia criptográfica citado: https://github.com/resoajoe/resoa-sframe
- Datasets referenciados: `librispeech_asr`, `MIT_environmental_impulse_responses`
- Sintetizadores referenciados: `facebook/mms-tts-eng`, `microsoft/speecht5_tts`
- Paper, blog o demo: no disponibles.
