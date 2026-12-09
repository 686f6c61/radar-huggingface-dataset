# vanch007/magenta-realtime-3-mlx-4bit

## Resumen

`vanch007/magenta-realtime-3-mlx-4bit` es una exportación cuantizada a 4 bits en formato MLX del modelo `google/magenta-realtime-3` de Google DeepMind, un sistema de generación musical en tiempo real de tipo audio-to-audio. El autor, vanch007, publica un grafo MLX pre-exportado (`mrt3_base_q4_probe.mlxfn`, 1,69 GB) pensado para ejecutar el modelo en Macs con Apple Silicon, evitando el pico de memoria de inicialización que provoca cargar los pesos originales en float32 (9,47 GB) y que alcanza 19,33 GB de pico en GPU MLX, causando OOM o swap severo en máquinas de 16 GB.

El modelo base es un transformer autorregresivo de 2,3B parámetros (denominado Depthformer) que genera acompañamiento instrumental en streaming a 25 Hz, con un vocoder SpectroStream que reconstruye la forma de onda estéreo a 48 kHz. Esta versión mantiene las 168 capas Conv2D/Conv2DTranspose de SpectroStream (52,46M parámetros, 209,85 MB) en float32 para preservar la paridad de la señal de audio, mientras cuantiza el resto del grafo a 4 bits.

La relevancia de esta ficha es práctica: demuestra que es viable ejecutar un modelo musical de 2,3B en hardware de consumo Apple con latencia de tiempo real (RTF 0,638, P50 de 24,85 ms por paso), algo que la ruta de carga directa de pesos F32 no permite en equipos de 16-24 GB. Es una adaptación de inferencia, no un modelo nuevo: los pesos derivan íntegramente del modelo de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depthformer autorregresivo (audio-to-audio) con vocoder SpectroStream |
| Parametros totales | 2.307B (Depthformer) + 52,46M (SpectroStream) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (Depthformer); float32 para las 168 capas Conv2D/Conv2DTranspose de SpectroStream |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.mlxfn` (grafo MLX pre-exportado) + `.safetensors` (estado de streaming) |

## Arquitectura y entrenamiento

El modelo base `google/magenta-realtime-3` es un sistema de generación musical en tiempo real que opera como audio-to-audio: recibe audio de entrada y produce acompañamiento instrumental en streaming. La arquitectura se describe como un Depthformer de 2,3B parámetros que genera tokens a 25 Hz (pasos de 40 ms), acoplado a un vocoder SpectroStream que sintetiza la forma de onda final a 48 kHz en estéreo. La cadena incluye además componentes MusicCoCa y SpectroStream distribuidos como recursos en el repositorio oficial.

Esta adaptación concreta no reentrena el modelo: se limita a exportar el grafo a MLX y cuantizar el Depthformer a 4 bits, dejando el vocoder en float32 para no degradar la reconstrucción de la onda. El autor documenta una auditoría de cuantización por capas (`mrt3_quant_and_cpp_probe.json`) y telemetría de tiempos C++/Python. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens musicales, ni si hubo RLHF o ajuste por preferencias; esos datos corresponden a la model card upstream, no incluida en la información proporcionada.

## Capacidades

- Generación de acompañamiento instrumental en tiempo real (bajo, batería y otras pistas), no canto con letra léxica.
- Conversión audio-to-audio con streaming continuo a 25 Hz (pasos de 40 ms).
- Salida de audio estéreo a 48 kHz mediante el vocoder SpectroStream.
- Inferencia en Apple Silicon mediante MLX, con ruta C++ y ruta Python.
- Soporte de decodificación de `.mp3`, `.m4a` y WAV de 24 bits mediante el parche del repositorio `vanch007/magenta-rt3-mlx`.
- Enrutamiento `--use-a2a` para el modo audio-to-audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni multilingüismo textual.

## Casos de uso

- Producción musical asistida en Mac: un compositor puede generar acompañamiento instrumental en streaming mientras toca o canta, usando el modelo como capa de acompañamiento en tiempo real con latencia de 24,85 ms P50.
- Jam sessions en local: el RTF de 0,638 y los 40,3 pasos/s en C++ permiten generar audio más rápido que tiempo real en un M3 Max, habilitando sesiones interactivas sin conexión.
- Prototipado rápido de ideas musicales: la ventana de streaming y el bajo consumo de memoria (1,79-1,92 GiB de pico en GPU MLX) permiten iterar en un portátil de 16 GB sin swap.
- Investigación en generación musical: el JSON de auditoría de cuantización y la telemetría permiten estudiar el impacto de la cuantización 4-bit en la calidad de audio frente a la ruta 8-bit oficial.
- Integración en DAW: la salida estéreo a 48 kHz y la ganancia conservadora de 0,5x (-24,7 a -16,0 LUFS) facilitan insertar el modelo en cadenas de mezcla, añadiendo un limitador de pico real (+0,2 a +0,8 dBTP observados).
- Despliegue en hardware de consumo: al evitar el pico de inicialización de 19,33 GB, el modelo cabe en Macs de 16-24 GB, ampliando el acceso a equipos no profesionales.
- Evaluación comparativa de vocoders: mantener SpectroStream en float32 permite aislar el efecto de la cuantización del Depthformer en la calidad final.

## Benchmarks y rendimiento

Datos de la model card, medidos en Apple M3 Max con 128 GiB y macOS 27.3, en 16 ejecuciones controladas con 0 bytes de swap:

| Ruta de ejecución | Tamano en disco | Pico RSS Python | Pico GPU MLX | Huella C++ | Velocidad de streaming |
|---|---:|---:|---:|---:|---|
| `mrt3_base.safetensors` directo (F32) | 9,47 GB | 19,98 GB | 19,33 GB (init) | — | 46,89-75,44 ms/paso |
| `mrt3_base.mlxfn` oficial (8-bit) | 2,69 GB | 3,93-4,12 GiB | 2,72-2,92 GiB | 3,20 GB | 27,96-29,93 ms P50 (35,9 pasos/s C++) |
| Este repo (4-bit) | 1,69 GB | 3,03-3,12 GiB | 1,79-1,92 GiB | 2,21 GB | 24,85 ms P50 (RTF 0,638; TTFA 34,28 ms; 40,3 pasos/s C++) |

No se han publicado resultados de benchmarks de calidad musical (MOS, FAD u otros) en la información disponible.

## Requisitos de hardware

- VRAM/pico de GPU MLX: 1,79-1,92 GiB con el grafo 4-bit; 2,72-2,92 GiB con la ruta 8-bit oficial.
- Pico RSS de proceso Python: 3,03-3,12 GiB (4-bit) frente a 19,98 GB con la carga directa F32.
- Huella C++: 2,21 GB (4-bit) frente a 3,20 GB (8-bit).
- GPU recomendadas: Apple Silicon; el benchmark de referencia es un M3 Max de 128 GiB. Cabe en Macs de 16-24 GB según el autor, que es precisamente el objetivo de la exportación pre-cuantizada.
- GPU de consumo: sí, en Apple Silicon; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: MLX mediante el repositorio `vanch007/magenta-rt3-mlx` (rutas C++ y Python), con los recursos upstream `musiccoca` y `spectrostream` en `$MAGENTA_HOME/models/mrt3_base_q4_probe/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia: P50 de 24,85 ms por paso, TTFA de 34,28 ms, RTF 0,638 y 40,3 pasos/s en la ruta C++.
- Almacenamiento: 1,69 GB para el grafo `.mlxfn` más 23,08 MB para el estado de streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (4-bit MLX) | 2,307B + 52,46M | no disponible | `.mlxfn` + `.safetensors` | CC-BY-4.0 | Hugging Face (0 descargas) |
| `google/magenta-realtime-3` (upstream) | 2,3B | no disponible | safetensors F32 | CC-BY-4.0 | Hugging Face |
| `mrt3_base.mlxfn` oficial (8-bit) | 2,3B | no disponible | `.mlxfn` | CC-BY-4.0 | distribución oficial MLX |

No se dispone de datos de benchmarks comparativos de calidad musical con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo genera acompañamiento instrumental (bajo, batería, otras pistas) y no canta letra léxica; no es un modelo de voz cantada.
- Ganancia de salida conservadora de 0,5x (-24,7 a -16,0 LUFS nativos); en cadenas de producción conviene añadir un limitador de pico real por los transitorios de +0,2 a +0,8 dBTP observados en batería y mezclas completas.
- Requiere descargar los recursos upstream `musiccoca` y `spectrostream` del repositorio oficial; el `.mlxfn` por sí solo no es autosuficiente.
- Depende del repositorio `vanch007/magenta-rt3-mlx` y de sus parches (decodificación `.mp3`/`.m4a`/WAV 24-bit, `--use-a2a`); no es un paquete autónomo.
- Solo soporta Apple Silicon vía MLX; no hay ruta CUDA ni despliegue en GPU NVIDIA documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Google DeepMind (Copyright 2026 Google LLC); hay que conservar el aviso de atribución.
- Riesgo de degradación de calidad por la cuantización 4-bit del Depthformer; el vocoder se mantiene en float32 precisamente para mitigar artefactos en la onda, pero no se aportan métricas de calidad subjetiva.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; es una adaptación reciente (diciembre de 2026) sin validación comunitaria amplia.
- No se dispone de información sobre sesgos, idiomas ni límites de contexto del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanch007/magenta-realtime-3-mlx-4bit
- Modelo base upstream: https://huggingface.co/google/magenta-realtime-3
- Código adaptado y benchmark YuE2-MLX: https://github.com/vanch007/magenta-rt3-mlx
- Código upstream (Apache 2.0): https://github.com/magenta/magenta-realtime
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
