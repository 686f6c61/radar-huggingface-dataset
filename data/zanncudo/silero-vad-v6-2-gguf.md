# ZannCudo/silero-vad-v6.2-gguf

## Resumen

`ZannCudo/silero-vad-v6.2-gguf` es una conversión a formato GGUF del detector de actividad de voz (VAD) Silero VAD v6.2, publicada por el usuario ZannCudo para su uso con `transcribe.cpp`, el runtime de transcripción de Handy Computer. No es un modelo de transcripción ni de generación de texto: su función es producir probabilidades de voz por trama (en modo offline o en streaming) y segmentos de habla, de modo que un pipeline de ASR pueda procesar únicamente las regiones con voz.

El modelo deriva de `snakers4/silero-vad` (commit `5cd7945`, fijado el 2026-10-09) y se validó frente a la referencia TorchScript de silero-vad 6.2.3 (CPU, F32) en el commit `2674b95d` de transcribe.cpp el 2026-10-10. El repositorio contiene una única cuantización F32 de aproximadamente 1 MB. Por su tamaño (unos 309.633 parámetros según los metadatos del Hub) y su coste computacional, está pensado para ejecutarse en CPU y actuar como etapa previa de detección en sistemas de audio.

Su relevancia actual es práctica: permite integrar VAD basado en Silero dentro del ecosistema GGUF/ggml sin depender de PyTorch, con streaming y bajo coste de cómputo, lo que facilita pipelines de audio en C/C++ o en entornos sin dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificación de voz por trama (VAD); arquitectura interna no detallada en la información disponible |
| Parametros totales | 309.633 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio por tramas; ventana de contexto no disponible) |
| Tipos de cuantizacion | F32 (única cuantización publicada, ~1 MB) |
| Idiomas soportados | no disponible (detección de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con transcribe.cpp; también puede cargar pesos de whisper.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo de detección de actividad de voz portado desde Silero VAD v6.2. La model card no detalla la arquitectura interna de la red, pero describe su rol operativo: genera probabilidades de voz por trama tanto en modo offline como en streaming, y en modo offline devuelve segmentos de habla. La conversión a GGUF se realizó a partir del commit `5cd7945` de `snakers4/silero-vad` y se validó contra la implementación de referencia TorchScript 6.2.3 en CPU con precisión F32.

Los metadatos de transcribe.cpp indican soporte de streaming (`streaming: true`), una métrica `rtf_m4` en CPU de 1630,87, y ausencia de traducción y de detección de idioma (`translate: false`, `lang_detect: false`), con marcas temporales desactivadas (`timestamps: none`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO, algo esperable dado que no es un modelo generativo.

## Capacidades

- Detección de actividad de voz por trama con probabilidades de habla.
- Modo offline: devolución de segmentos de habla mediante `transcribe_vad_run`.
- Modo streaming: probabilidades por trama en tiempo real mediante `transcribe_vad_stream_feed`.
- Ejecución en CPU como backend por defecto para fidelidad de referencia.
- Integración con transcribe.cpp mediante el rol VAD (`include/transcribe/vad.h`).
- Compatibilidad con pesos de whisper.cpp (`ggml-silero-v5.1.2.bin` / `v6.2.0.bin`) en transcribe.cpp.
- No soporta detección de idioma ni traducción.
- No genera texto ni transcripciones: es exclusivamente un clasificador de voz/no voz.

## Casos de uso

- Segmentación previa a ASR: ejecutar el VAD sobre un WAV mono para dividir el audio en segmentos de habla y enviar solo esos fragmentos al modelo de transcripción, reduciendo cómputo y silencios procesados.
- Transcripción en streaming con corte por silencio: usar `transcribe_vad_stream_feed` para detectar el final de cada intervención y disparar la transcripción por turnos en tiempo real.
- Filtrado de grabaciones largas: eliminar o marcar zonas sin voz en reuniones, podcasts o llamadas antes de almacenar o procesar el audio.
- Activación por voz en asistentes: integrar el VAD en un pipeline C/C++ para detectar cuándo hay habla antes de invocar un modelo más pesado, con coste de CPU mínimo.
- Diarización aproximada por turnos: combinar los segmentos de habla offline con marcas de tiempo para separar intervenciones en conversaciones multi-participante.
- Pipeline de audio en dispositivos con recursos limitados: al ser un GGUF F32 de ~1 MB y ejecutarse en CPU, es adecuado para sistemas embebidos o entornos sin GPU donde no se quiere depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento presentes son los metadatos de transcribe.cpp: `rtf_m4` en CPU de 1630,87 (tiempo real factor sobre la referencia m4 de transcribe.cpp, según la clave del esquema), con validación frente a silero-vad 6.2.3 (TorchScript, CPU, F32) en el commit `2674b95d`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica o es despreciable; el archivo F32 ocupa aproximadamente 1 MB y el modelo está pensado para CPU.
- GPU recomendadas: no disponibles ni necesarias para el caso de referencia; cualquiera serviría por tamaño, pero la model card indica CPU como backend por defecto.
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU sin requisitos relevantes.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli` y API C con `transcribe_vad_run` / `transcribe_vad_stream_feed`); también es cargable en whisper.cpp según la model card.
- Latencia y throughput estimados: no disponible más allá del `rtf_m4` de 1630,87 en CPU reportado en los metadatos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| ZannCudo/silero-vad-v6.2-gguf | 309.633 | GGUF (F32, ~1 MB) | MIT | Conversión para transcribe.cpp; streaming y offline |
| silero-vad (snakers4) | no disponible en la información | TorchScript | MIT | Original de referencia; requiere PyTorch |
| ggml-silero-v5.1.2.bin / v6.2.0.bin (whisper.cpp) | no disponible | GGML | MIT | Pesos Silero para whisper.cpp; cargables también en transcribe.cpp |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de transcripción ni de generación: solo clasifica voz/no voz.
- No realiza detección de idioma ni traducción (`lang_detect: false`, `translate: false`).
- No devuelve marcas temporales por palabra (`timestamps: none`); en modo offline únicamente segmentos de habla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-28: es una publicación muy reciente y sin validación comunitaria.
- Solo se publica cuantización F32; no hay versiones cuantizadas (Q8, Q4, etc.) en la información disponible.
- La licencia MIT se hereda del modelo base; conviene revisar los términos de `snakers4/silero-vad` para uso comercial.
- El archivo se validó frente a la referencia en un commit concreto de transcribe.cpp (`2674b95d`); otros runtimes o versiones pueden diferir.
- Riesgo de sesgos o de falsos positivos/negativos en audio ruidoso no documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ZannCudo/silero-vad-v6.2-gguf
- Repositorio upstream Silero VAD: https://github.com/snakers4/silero-vad
- Commit upstream fijado: https://github.com/snakers4/silero-vad/commit/5cd7945
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/2674b95d
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/silero-vad-v6.2.md
- Documentación de uso de VAD: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/vad.md
- Descarga directa F32: https://huggingface.co/handy-computer/silero-vad-v6.2-gguf/resolve/main/silero-vad-v6.2-F32.gguf
- Licencia en el repo: https://huggingface.co/handy-computer/silero-vad-v6.2-gguf/blob/main/LICENSE
