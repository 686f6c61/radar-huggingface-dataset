# yujiepan/tiny-asr-fa-tiny-random

## Resumen

`yujiepan/tiny-asr-fa-tiny-random` es una versión reducida e inicializada de forma aleatoria del modelo de reconocimiento automático de voz `TelegramMessenger/TinyASR`, publicada por el usuario `yujiepan` con fines de prueba y depuración. No es un modelo entrenado para transcribir voz real: se trata de un artefacto de desarrollo cuya arquitectura (Zapformer-v10 con cuatro stacks) y flujo de exportación reproducen los del modelo original, pero con dimensiones recortadas y pesos aleatorios.

La relevancia es puramente de ingeniería: permite validar pipelines de inferencia en streaming y por fichero con la librería nativa `tinyasr`, comprobar la exportación a TZF (INT4/G64, INT8/G64, INT8/G512, INT8/G2432) y verificar la carga del VAD Silero compartido y del tokenizer persa. El checkpoint tiene unos 5,85 M de parámetros en layout de entrenamiento F32 (frente a los 64,43 M del checkpoint persa original) y un fichero `model.safetensors` de 23,43 MB.

Los pesos se conservan en `model.safetensors` con las 254 tensiones del layout de entrenamiento, mientras que el artefacto de ejecución es `model.tzf` con 250 tensiones cuantizadas. Dado que los pesos son aleatorios, cualquier salida de texto que genere el modelo carece de valor semántico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer-v10, cuatro stacks (variante reducida), capas 2/2/2/2 |
| Parámetros totales | 5.848.981 (5,85 M en F32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | TZF con grupos INT4/G64, INT8/G64, INT8/G512 e INT8/G2432; escalas FP16 |
| Idiomas soportados | Persa (`fa`) según la model card; metadatos del Hub: no disponibles |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (254 tensores, layout de entrenamiento) y `model.tzf` (250 tensores, runtime) |
| Biblioteca | `tinyasr` |
| Pipeline | automatic-speech-recognition |
| Modelo base | TelegramMessenger/TinyASR |
| Anchuras del frontend d0 / encoder | 64 / 64, 128, 128, 128 |
| Anchuras decoder / joiner | 512 / 512 |
| Cabezas Q / V / posición | 48 / 64 / 4 |
| Kernels CNN | 31, 31, 0, 31 |
| Vocabulario | 1.056 tokens (persa) |
| VAD incluido | Silero VAD (`silero_vad.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zapformer-v10 del TinyASR base, organizada en cuatro stacks de encoder con dos capas cada uno. Las anchuras del frontend y del encoder están reducidas a 64 y 64/128/128/128, respectivamente, mientras que las anchuras de decoder y joiner se mantienen en 512 porque sus dimensiones de grupo dependen del número de columnas. Se conservan las mismas dimensiones de cabeza (Q = 48, V = 64, posición = 4), los kernels CNN (31, 31, 0, 31) y el vocabulario persa de 1.056 tokens.

No ha habido entrenamiento: la model card indica explícitamente que los pesos se inicializaron de forma aleatoria. Aun así, el repositorio reproduce el flujo completo de exportación del modelo original, incluyendo las cuatro proyecciones auxiliares que el exportador de runtime omite (de ahí 254 tensores en safetensors frente a 250 en TZF) y las mismas familias de cuantización agrupada. Se incluye el VAD Silero compartido, el tokenizer persa y `own.json`.

## Capacidades

- Inferencia de reconocimiento automático de voz con la API nativa `tinyasr.Model`, en modo streaming (`Model.stream`) y sobre ficheros WAV (`Model.transcribe`).
- Soporte de audio PCM 16 kHz mono en el ejemplo de la model card.
- Integración de VAD Silero para segmentación de voz.
- Carga de artefacto `model.tzf` con grupos de cuantización INT4/INT8 y escalas FP16.
- Identificación de idioma vía `model.languages == ("fa",)`.
- Validación de pipelines de exportación y depuración de modelos.
- No dispone de capacidades reales de transcripción: los pesos son aleatorios y la salida no tiene valor semántico.
- No se documenta soporte de tool calling, agentes, visión, audio más allá del propio ASR ni razonamiento multi-paso.

## Casos de uso

- Pruebas de integración de `tinyasr`: sirve para verificar que la librería carga `model.tzf`, resuelve el VAD y devuelve eventos en streaming antes de desplegar un modelo entrenado.
- Depuración de exportadores TZF: permite comprobar que las cuatro proyecciones auxiliares y los grupos de cuantización (INT4/G64, INT8/G64, INT8/G512, INT8/G2432) se preservan correctamente al exportar.
- Validación de pipelines de CI: el modelo es lo bastante pequeño (23,43 MB en safetensors) para incluirlo en tests automáticos de carga e inferencia sin coste relevante de almacenamiento.
- Pruebas de tokenizer persa: el vocabulario de 1.056 tokens permite validar la carga y el uso del tokenizer sin necesidad del checkpoint completo de 64,43 M de parámetros.
- Benchmarking de latencia del runtime: al fijar anchuras de encoder reducidas, sirve como referencia estable para medir sobrecarga del runtime `tinyasr` con `threads=1`.
- Verificación de streaming con audio sintético: el ejemplo de la model card genera una señal de 1 segundo a 16 kHz para comprobar el flujo `stream.push` / `stream.finish`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un modelo con pesos aleatorios, cualquier métrica de WER o precisión carecería de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el fichero `model.safetensors` ocupa 23,43 MB en F32 y el TZF cuantizado es todavía más pequeño.
- GPU recomendadas: no requiere GPU; el ejemplo oficial usa `threads=1` y puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU de consumo, incluso en tarjetas con menos de 4 GB de VRAM.
- Opciones de despliegue: librería nativa `tinyasr` (streaming y transcripción de fichero); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yujiepan/tiny-asr-fa-tiny-random | 5,85 M (F32) | no disponible | Persa (según model card) | no disponible | Hub (0 descargas) |
| TelegramMessenger/TinyASR (checkpoint persa) | 64,43 M (F32) | no disponible | Persa | no disponible | Hub |
| TinyASR (packs multilingües del repo base) | no disponible | no disponible | Múltiples (no detallados) | no disponible | Hub |

## Limitaciones y advertencias

- Los pesos están inicializados de forma aleatoria: el modelo no transcribe voz y sus salidas no son utilizables en producción.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no declarados en los metadatos del Hub; la model card solo menciona persa (`fa`).
- No se documentan sesgos, riesgos de alucinación ni límites de contexto, porque el modelo no está entrenado.
- El modelo base `TelegramMessenger/TinyASR` tiene su propia licencia, que debe revisarse antes de cualquier uso derivado.
- El repositorio no incluye datos de entrenamiento ni métricas; cualquier afirmación sobre calidad sería infundada.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/tiny-asr-fa-tiny-random
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Script de creación: `.meta/create_model.py` (en el repositorio)
- Estructura del modelo: `.meta/model.log` (en el repositorio)
- Entorno: `.meta/env.json` (en el repositorio)
