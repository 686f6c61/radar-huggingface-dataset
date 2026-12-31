# ttv20/zipformer2-he-personal-v7

## Resumen

Zipformer2 66M v7 es un modelo de reconocimiento automático del habla (ASR) en hebreo, con soporte secundario de inglés, desarrollado por el usuario ttv20 a partir del modelo base `ivrit-ai/zipformer2-66m-streaming-he` de ivrit-ai. Está pensado para transcripción local, tanto de grabaciones (offline) como de audio en tiempo real (streaming), mediante exportaciones INT8 en ONNX y su propio motor "Zipformer Rattle", así como paquetes compatibles con sherpa-onnx.

El problema que resuelve es disponer de un motor de transcripción en hebreo ligero y ejecutable en entornos sin GPU dedicada, navegadores, Android, Windows y Linux, sin dependencia obligatoria de ONNX Runtime o sherpa-onnx en el momento de la inferencia cuando se usa Rattle. El repositorio ocupa 0,4 GB e incluye cinco variantes INT8: General 20/90, Balanced 35/90, Soup, Dictation y Soup Live, cada una orientada a un caso de uso distinto (audio general, audio personal adaptado, mensajes de voz, dictado por teclado y streaming en directo).

La relevancia actual radica en la combinación de tamaño reducido (modelo base de 66 millones de parámetros), soporte de decodificación streaming con chunk 64 y contexto izquierdo 512, y un empaquetado autocontenido con VAD (Silero), scripts de Python, avisos legales y checksums. Es una versión piloto fechada en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (codificador Zipformer streaming), exportado a ONNX |
| Parametros totales | 66 millones (modelo base `ivrit-ai/zipformer2-66m-streaming-he`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; en streaming usa chunk 64 y contexto izquierdo 512 (variante Soup Live) |
| Tipos de cuantizacion | INT8 (exportaciones ONNX INT8) |
| Idiomas soportados | hebreo (principal), inglés |
| Licencia | `other` / `zipformer-v7-source-notices` (archivo LICENSE.md en el repositorio) |
| Formato de pesos | ONNX INT8, paquetes ZFP para el motor Zipformer Rattle, ZIP con tokenizer, componentes del modelo, VAD Silero, scripts de Python, requirements, avisos y checksums |

## Arquitectura y entrenamiento

El modelo deriva de `ivrit-ai/zipformer2-66m-streaming-he`, un Zipformer2 de 66 millones de parámetros orientado a streaming. Zipformer es una evolución del transformer con atención lineal/mixta y topología escalonada por etapas, diseñada para reducir coste computacional en ASR. Sobre esa base, ttv20 ha generado un ajuste fino (finetune) que da lugar a cinco exportaciones INT8 independientes: General 20/90, Balanced 35/90, Soup, Dictation y Soup Live.

La variante Dictation incluye una "gate" aprendida (Adaptive) que decide en qué fotogramas dispara un segundo paso de decodificación sobre la misma porción de audio, aportando precisión extra sin penalizar todos los fotogramas. La variante Soup Live está configurada para entrada en streaming con chunk 64 y contexto izquierdo 512, emitiendo transcripciones parciales y finales.

No se dispone en la información proporcionada de datos sobre volumen de tokens, composición del dataset, ni si se aplicó RLHF o DPO. El ajuste es de ASR supervisado sobre el modelo base; no hay evidencia de entrenamiento con refuerzo.

## Capacidades

- Transcripción de voz en hebreo (principal) e inglés (secundario).
- Reconocimiento offline de grabaciones (WAV/FLAC mono a 16 kHz) y streaming en tiempo real con parciales y resultado final.
- Decodificación con beam search, configurable (beam 4 por defecto en CLI y JavaScript; beam 6 en la demo Adva; beam 16 en las variantes Dictation y Soup).
- Modo adaptativo (Adaptive) en la variante Dictation: segunda pasada de decodificación selectiva por fotogramas.
- Detección de actividad de voz integrada via Silero VAD en los paquetes ZIP.
- Ejecución local en Linux, Windows, Android y navegadores, sin ONNX Runtime ni sherpa-onnx en inferencia con el motor Rattle.
- Integración mediante CLI, API C (`zfr.h`), JavaScript en navegador (`zfr.js`) y Python (`zfr.py`).
- Manejo de silencio de cola: 1,6 s en Live y 0,5 s en Offline, añadido automáticamente por CLI y JavaScript para evitar cortar la última palabra.
- No dispone de capacidad de visión, audio de salida ni tool calling; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado por teclado en hebreo: la variante Dictation (beam 16, modo Adaptive) está diseñada para dictado y grabaciones cortas, con detección automática de cuándo ejecutar un segundo paso de decodificación, mejorando la precisión en frases dictadas sin multiplicar el coste en toda la entrada.
- Transcripción de mensajes de voz: la variante Soup (beam 16, adaptativa) cubre mensajes de voz y conversaciones grabadas, donde la mezcla de modelos (model soup) equilibra precisión entre audio general y personal.
- Streaming en tiempo real en navegador: la variante Soup Live (chunk 64, contexto izquierdo 512, beam 16) permite transcripción parcial y final en aplicaciones web mediante `stream.finish()` y `stream.text` del wrapper JavaScript, sin servidor backend.
- Subtitulado o transcripción de reuniones locales: el motor Rattle corre en Linux, Windows y Android sin GPU; con los scripts `stream.py` y `transcribe.py` y el VAD Silero integrado se pueden trocear archivos largos en pausas naturales.
- Pipeline de ASR en producción con sherpa-onnx: los ZIP contienen tokenizer, componentes ONNX INT8, VAD, scripts y checksums, listos para desplegar en servidores CPU con beam ajustable según presupuesto de latencia.
- Reconocimiento de voz en dispositivos Android: la ejecución sin ONNX Runtime en el momento de inferencia (mediante Rattle) y el tamaño de unos 29 MB por ZFP facilitan el empaquetado en apps móviles.
- Evaluación y comparativa de exportaciones: los cinco ZIP permiten medir WER sobre el mismo conjunto de audio eligiendo variante y beam (General 20/90 con beam 4 frente a Balanced 35/90, con más peso en el codificador adaptado para audio personal).
- Prototipado en Python: `transcribe.py --verify` y `transcribe.py --json recording.wav` permiten validar instalación y obtener transcripciones estructuradas en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que General 20/90 obtiene el mejor WER medio público entre las exportaciones Zipformer de la v7, y que Balanced 35/90 da más peso al codificador adaptado para audio personal, pero no se incluyen cifras numéricas de WER ni comparaciones con otros modelos en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el ZFP pesa unos 29 MB y el repositorio completo 0,4 GB, por lo que la inferencia INT8 de un modelo de 66 M de parámetros es viable en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el motor Rattle está diseñado para ejecución local en CPU en Linux x86-64, Windows, Android y navegadores.
- Consumer GPU: el modelo es lo bastante pequeño para caber en cualquier GPU de consumo, aunque no se documenta soporte GPU específico en la información disponible.
- Opciones de despliegue: motor Zipformer Rattle (CLI `zfr-x86`, API C `zfr.h`, JavaScript `zfr.js`, Python `zfr.py`), paquetes sherpa-onnx con scripts `transcribe.py` y `stream.py`, y formato ZFP para Rattle. Requiere `ffmpeg` para convertir a PCM 16 kHz mono s16le en streaming.
- Latencia y throughput: no se documentan cifras de latencia ni throughput; la model card solo indica los márgenes de silencio de cola (1,6 s en Live, 0,5 s en Offline) y el tamaño de chunk (64) y contexto izquierdo (512) en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zipformer2 66M v7 (este) | 66 M (base) | Streaming, chunk 64, contexto izq. 512 (Soup Live) | `other` / zipformer-v7-source-notices | Hugging Face, ONNX INT8, ZFP, sherpa-onnx |
| ivrit-ai/zipformer2-66m-streaming-he (base) | 66 M | Streaming (modelo base) | no disponible en la información | Hugging Face |
| Otros ASR hebreo open source (p. ej. Whisper fine-tunes de ivrit-ai) | no disponible | No streaming nativo en la información | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (WER) entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other` con nombre `zipformer-v7-source-notices`: es necesario revisar `LICENSE.md` y los avisos de fuentes antes de cualquier uso comercial; las restricciones concretas no están detalladas en la información disponible.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no vistos en el ajuste o vocabulario técnico fuera de dominio; no se han publicado métricas WER que permitan cuantificarlo.
- Soporte de idiomas limitado a hebreo e inglés; no hay evidencia de otros idiomas.
- En streaming es obligatorio añadir silencio de cola (1,6 s en Live, 0,5 s en Offline) para evitar cortar la última palabra; en el uso directo desde C o Python hay que insertar esos ceros manualmente (25 600 muestras a 16 kHz en Live, 8 000 en Offline).
- Los scripts de sherpa-onnx ya añaden 1,6 s de silencio automáticamente; en clientes streaming propios hay que alimentar 25 600 muestras cero una sola vez antes de `input_finished()`.
- Se recomienda usar clips WAV/FLAC cortos y trocear archivos largos en pausas naturales; la variante offline no está pensada para entradas extensas sin segmentación.
- Es una versión piloto de diciembre de 2026 con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- El ajuste fino es personal del autor (tntv20); la calidad sobre audio personal puede diferir de la de audio general, como reflejan las variantes Balanced 35/90 y General 20/90.
- No se documentan sesgos específicos, pero al ser un ASR entrenado principalmente en hebreo puede degradarse con mezcla de idiomas o inglés con acento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttv20/zipformer2-he-personal-v7
- Modelo base: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- Repositorio Zipformer Rattle: https://github.com/ttv20/zipformer-rattle
- Instrucciones de compilación de Rattle: https://github.com/ttv20/zipformer-rattle#building
- JavaScript de navegador: https://github.com/ttv20/zipformer-rattle/blob/main/web/zfr.js
- API C: https://github.com/ttv20/zipformer-rattle/blob/main/src/zfr.h
- Rattle Python: https://github.com/ttv20/zipformer-rattle/blob/main/python/zfr.py
- Demo en navegador (Adva): https://adva.ttv20.com/
- Descarga ZFP General 20/90: https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/rattle/v7-general.zfp?download=true
- Descarga ZFP Personal Dictation: https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/rattle/v7-personal.zfp?download=true
- ZIP ONNX General 20/90: https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-e20d90-b4.zip?download=true
- ZIP ONNX Dictation: https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-dictation-adaptive-b16.zip?download=true
- ZIP ONNX Soup: https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-soup-adaptive-b16.zip?download=true
- ZIP ONNX Soup Live: https://huggingface.co/ttv20/zipformer2-he-personal-v7/resolve/main/v7p-soup-live-adaptive-b16.zip?download=true
