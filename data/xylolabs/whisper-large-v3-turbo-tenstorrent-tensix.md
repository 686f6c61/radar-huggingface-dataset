# Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix

## Resumen
Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix es una exportación cuantizada de openai/whisper-large-v3-turbo optimizada para los aceleradores Tensix de Tenstorrent, publicada por Xylolabs el 6 de diciembre de 2026. El modelo resuelve la transcripción automática de voz (ASR) sobre hardware NPU de Tenstorrent en lugar de GPU convencional, empaquetando los pesos en formatos bloque-flotante `bfloat4_b` y `bfloat8_b` compatibles con la pila TT-NN / tt-metal.

Se distribuyen dos variantes: `bfp4-packed` (691,20 MiB), con el FFN del encoder en BFP4 y el resto de capas en BFP8 o bf16, y `bfp8-packed` (891,20 MiB), con todas las capas de atención y FFN en BFP8. Sobre un chip Blackhole p300c, la variante BFP4 alcanza un RTF de 0,0142 en ventana caliente de 30 s (70,6x tiempo real) y un WER del 1,38 % en LibriSpeech test-clean, con un consumo de 60,4 W.

Es relevante para desarrolladores que evalúan alternativas de inferencia en NPUs de Tenstorrent y necesitan ASR de calidad con un footprint inferior a 1 GiB de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a tiles Tensix |
| Parametros totales | no disponible (base: whisper-large-v3-turbo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (detección de idioma por ventana de 30 s) |
| Tipos de cuantizacion | `bfloat4_b` (encoder FFN), `bfloat8_b` (resto), `bf16` (LM head y norms), block floating point |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | Tensix tiles (`tensix_pack.json`, `quant4.json`), safetensors en el repo |

## Arquitectura y entrenamiento
El modelo base es un transformer encoder-decoder de OpenAI para reconocimiento automático de voz. Xylolabs no reentrena el modelo: realiza una exportación cuantizada con empaquetado en tiles Tensix propios de la NPU. En `bfp4-packed`, el FFN del encoder usa `bfloat4_b`, mientras que la atención del encoder y la atención y FFN del decoder emplean `bfloat8_b`; la LM head y las capas de normalización permanecen en `bf16`. En `bfp8-packed` toda la atención y los FFN de encoder y decoder están en `bfloat8_b`, con LM head y norms en `bf16`.

La cuantización de `bfp4-packed` emplea calibración GPTQ con 17 clips de desarrollo de FLEURS (CC BY 4.0). Las matrices cuantizadas se almacenan como tiles TT-NN (`tensix_pack.json`, `quant4.json`) y se desempaquetan a `bf16` mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. La ejecución requiere `tensix-runner` v0.4.0 o superior y los kernels en `tensix-kernels`.

## Capacidades
- Transcripción de audio a texto con Whisper large-v3-turbo como base.
- Detección de idioma automática por ventana de 30 s; opción `--language` para fijar idioma.
- Ejecución en NPUs Tensix de Tenstorrent (p. ej., Blackhole p300c) mediante `tensix-runner`.
- Decodificación traced con `--kernels` para reducir latencia.
- Uso desde el entorno oTensix con el alias corto `whisper:large-v3-turbo`.
- No se documentan capacidades de tool calling, agentes, visión, audio synthesis ni etiquetas think.

## Casos de uso
- Transcripción por lotes en servidores con NPU Tenstorrent: el modelo procesa clips por ventanas de 30 s con RTF 0,0142 en caliente, lo que permite transcribir horas de audio con un único chip a 60 W.
- Pipelines de ASR en el borde o en centros de datos con presupuesto térmico ajustado: sustituye a una GPU convencional sobre TT-QuietBox 2.
- Evaluación de calidad de ASR en herramientas propias: el WER de 1,38 % en LibriSpeech test-clean sirve como referencia reproducible.
- Subtitulado de medios: la opción `--language` y la detección automática permiten fijar o descubrir el idioma por ventana.
- Integración en aplicaciones Python con oTensix usando el alias `whisper:large-v3-turbo`.
- Experimentación con cuantización bloque-flotante: permite comparar `bfp4-packed` frente a `bfp8-packed` en el mismo runner para medir impacto de precisión y latencia.

## Benchmarks y rendimiento
Mediciones sobre un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`, `tensix-runner` 2026-12-18 + `tensix-kernels` 2026-12-17), 40 clips LibriSpeech test-clean (362,0 s), decodificación traced `--kernels`, RTF en ventana caliente de 30 s y potencia medida por `hwmon`:

| Variante | RTF 40 clips | RTF 30 s | WER LibriSpeech | Potencia | Carga (s) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed` | 0,0266 | 0,0142 (70,6x RT) | 1,38 % | 60,4 W | 7,7 |
| `bfp8-packed` | 0,0273 | 0,0144 (69,4x RT) | 1,38 % | 60,6 W | 8,1 |

## Requisitos de hardware
- Hardware objetivo: NPUs Tensix de Tenstorrent (Blackhole p300c validado; otras generaciones no documentadas).
- Memoria de pesos: 691,20 MiB (`bfp4-packed`) o 891,20 MiB (`bfp8-packed`).
- No cabe en GPU consumer: los pesos están empaquetados en tiles TT-NN, no en formato ejecutable por CUDA/ROCm.
- Software: `tensix-runner` v0.4.0 o superior, `tensix-kernels` rama v0.4.0, `ttnn 0.83.0`.
- Despliegue: `tensix-runner transcribe <ruta>/bfp4-packed FILE.wav --trace --kernels tensix-kernels`.
- Latencia: primera ejecución compila kernels y es más lenta; en caliente, RTF 0,0142–0,0144 en ventana de 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs whisper-large-v3-turbo-Tenstorrent-Tensix (bfp4) | no disponible (691,20 MiB en disco) | 30 s/ventana | WER 1,38 %, RTF 0,0142 | MIT | HF + tensix-runner |
| openai/whisper-large-v3-turbo (FP16) | no disponible | 30 s/ventana | WER no disponible en la ficha | MIT | HF |
| whisper-large-v3 (FP16) | no disponible | 30 s/ventana | no disponible | MIT | HF |

## Limitaciones y advertencias
- Solo ejecutable en hardware Tenstorrent Tensix: no es utilizable en GPU o CPU estándar con `tensix-runner`.
- Requiere `tensix-runner` v0.4.0 o superior y compilación inicial de kernels (primera ejecución lenta).
- La lista de idiomas soportados no está documentada en la ficha; la detección es por ventana de 30 s.
- Solo se publica rendimiento de ASR en LibriSpeech test-clean; no hay benchmarks de otros dominios ni idiomas.
- La cuantización a `bfloat4_b` en el FFN del encoder puede degradar calidad en audio con ruido o dominios alejados de FLEURS.
- No es un proyecto oficial de Tenstorrent: las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia MIT heredada del modelo base; se recomienda revisar `NOTICE` para los cambios respecto al original.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Empaquetado BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-tenstorrent-tensix/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
