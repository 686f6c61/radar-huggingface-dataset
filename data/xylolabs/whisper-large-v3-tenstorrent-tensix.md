# Xylolabs/whisper-large-v3-Tenstorrent-Tensix

## Resumen

`Xylolabs/whisper-large-v3-Tenstorrent-Tensix` es una exportación cuantizada de `openai/whisper-large-v3` preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (chips Blackhole y Wormhole) mediante su runtime `tensix-runner` (v0.4.0 o superior) y el stack `tt-metal`/`ttnn`. El modelo conserva la tarea original de reconocimiento automático de voz (ASR) de Whisper large-v3 (1.550 millones de parámetros, encoder-decoder transformer con ventanas de 30 segundos) y redistribuye el peso de los tensores en el formato de bloques *block floating point* propio de Tensix.

La relevancia de esta ficha es de infraestructura más que algorítmica: es una de las pocas publicaciones que demuestra Whisper large-v3 ejecutándose de forma nativa sobre hardware no GPU (NPU Tensix) con cuantización BFP4/BFP8 empaquetada en *tiles* de TT-NN, manteniendo un WER de 1,16 % en LibriSpeech `test-clean` y un factor de tiempo real (RTF) de 0,065 en ventana de 30 segundos sobre un único chip Blackhole p300c (46-52 W de consumo). El repositorio pesa 2,2 GB e incluye dos carpetas (`bfp4-packed/` de 1.436,16 MiB y `bfp8-packed/` de 1.636,16 MiB).

El proyecto es independiente de Tenstorrent Inc. (las menciones a Tenstorrent, Tensix, Blackhole y Wormhole son marcas de dicha compañía) y se distribuye bajo licencia Apache 2.0, coherente con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (arquitectura Whisper large-v3 de OpenAI) |
| Parametros totales | 1.550 millones (heredados de `openai/whisper-large-v3`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (detección de idioma por ventana de 30 s) |
| Tipos de cuantizacion | `bfloat4_b` (encoder FFN), `bfloat8_b` (atención del encoder y atención/FFN del decoder), `bf16` (LM head y normas); empaquetado en *tiles* Tensix; GPTQ para calibrar el export BFP4 |
| Idiomas soportados | No disponible (la model card no lista idiomas; el modelo base Whisper large-v3 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpetas `bfp4-packed/` y `bfp8-packed/` con metadatos `tensix_pack.json` y `quant4.json`; se descomprimen a `bf16` vía `tensix_bfp.packed` de `tensix-bfp-gptq`; tags `safetensors` |

## Arquitectura y entrenamiento

El modelo es una reexportación cuantizada de `openai/whisper-large-v3`, cuya arquitectura es un encoder-decoder transformer con 1.550 millones de parámetros entrenado por OpenAI sobre cientos de miles de horas de audio etiquetado para ASR y traducción de voz. Xylolabs no vuelve a entrenar el modelo: aplica un proceso de cuantización a bloques (*block floating point*, BFP) adaptado a los *tiles* de matriz de los NPU Tensix, con GPTQ como método de calibración para el export BFP4 (usando 17 clips de desarrollo de FLEURS, CC BY 4.0).

La diferencia técnica clave respecto al original es el formato: en lugar de pesos FP16/FP32 convencionales, los tensores se almacenan como `bfloat4_b` y `bfloat8_b` empaquetados en `tensix_pack.json` y `quant4.json`, y se descomprimen a `bf16` en tiempo de carga mediante `tensix_bfp.packed`. El stack de ejecución combina `tt-metal`, `ttnn` (versión 0.83.0 en los benchmarks publicados), `tt-forge` y `tensix-kernels` (compilados en la primera ejecución). El pipeline es de ASR puro: `automatic-speech-recognition` sobre audio WAV.

## Capacidades

- Reconocimiento automático de voz (transcripción) sobre audio en ventanas de 30 segundos.
- Detección automática de idioma por ventana de 30 segundos; se puede forzar con `--language`.
- Traducción de voz a texto (heredada de Whisper large-v3; la model card no documenta explícitamente su rendimiento en esta exportación).
- Ejecución en NPU Tenstorrent Tensix (Blackhole p300c y, por arquitectura del stack, Wormhole) mediante `tensix-runner`.
- Dos perfiles de precisión intercambiables: BFP4 (menor tamaño, menor consumo) y BFP8 (mayor precisión de pesos en atención).
- Integración con el agente `oTensix` bajo el nombre corto `whisper:large-v3`.
- Trazado de ejecución (`--trace`) para depuración y perfilado de kernels.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio generativo ni thinking mode.

## Casos de uso

- Transcripción en *edge* sobre NPU Tenstorrent: desplegar ASR en cajas con chips Blackhole/Wormhole (por ejemplo TT-QuietBox 2) sin GPU, usando `bfp4-packed/` para minimizar consumo (46 W medidos) y tamaño (1,4 GB).
- Procesado por lotes de audio de larga duración: dividir el audio en ventanas de 30 s y alimentar `tensix-runner transcribe` con RTF ~0,065 en ventana caliente, lo que permite transcribir horas de audio en minutos sobre un solo chip.
- Integración en pipelines de agentes: usar `oTensix` con el alias `whisper:large-v3` para que un agente de código o un asistente local consuma transcripciones sin depender de APIs externas.
- Transcripción multilingüe con detección automática: dejar la detección de idioma por defecto (por ventana) para audios con cambios de idioma, o fijar `--language` cuando se conozca el idioma de origen para evitar errores de clasificación.
- Evaluación y *benchmarking* de cuantización BFP4 vs BFP8: comparar WER y consumo entre `bfp4-packed/` y `bfp8-packed/` sobre el conjunto LibriSpeech `test-clean` para validar si la pérdida de precisión es aceptable en un dominio concreto.
- Prototipado de ASR en investigación de hardware: usar `tensix-kernels` como base para experimentar con operadores cuantizados en Tensix y medir rendimiento con `--trace`.
- Servicio de subtitulado con restricciones de latencia: con RTF 0,065 en ventana de 30 s, el modelo procesa audio aproximadamente 15 veces más rápido que tiempo real en un chip, suficiente para subtitulado casi en directo por lotes.

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`, `tensix-runner` del 2026-12-18 y `tensix-kernels` del 2026-12-17) sobre 40 clips de LibriSpeech `test-clean` (362,0 s de audio), con decodificación trazada `--kernels` y RTF en ventana caliente de 30 s:

| Carpeta | RTF 40 clips (trazado) | RTF ventana caliente 30 s | WER LibriSpeech | Consumo del chip | Carga (s) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 0,0884 | 0,0653 (15,3x tiempo real) | 1,16 % | 46,0 W | 14,2 |
| `bfp8-packed/` | 0,0879 | 0,0656 (15,2x tiempo real) | 1,16 % | 51,9 W | 16,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es coherente con un modelo exclusivamente de ASR.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c medido; Wormhole soportado por el stack según las marcas del repositorio). No está pensado para GPUs NVIDIA/AMD ni para CPU convencional.
- Tamaño en disco de los pesos: 1.436,16 MiB (`bfp4-packed/`) y 1.636,16 MiB (`bfp8-packed/`); repositorio total 2,2 GB.
- Memoria de dispositivo: no disponible de forma explícita; los benchmarks se ejecutaron en un solo chip Blackhole p300c dentro de TT-QuietBox 2.
- Consumo medido: 46,0 W (BFP4) y 51,9 W (BFP8) vía TT-KMD `hwmon`.
- Despliegue: `tensix-runner` v0.4.0 o posterior, `tensix-kernels` (rama v0.4.0) y `tensix-bfp-gptq` para desempaquetado; primera ejecución compila los kernels (más lenta). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: RTF 0,088 con trazado sobre 40 clips y 0,065 en ventana caliente de 30 s; carga del modelo de 14,2 s (BFP4) y 16,2 s (BFP8).
- No cabe en GPU de consumo: depende de NPU Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Xylolabs/whisper-large-v3-Tenstorrent-Tensix` (BFP4/BFP8) | 1.550 M | 30 s | NPU Tenstorrent Tensix | 1,16 % | Apache 2.0 | HF, 0 descargas / 0 likes |
| `openai/whisper-large-v3` (FP16) | 1.550 M | 30 s | GPU/CPU | No disponible en esta ficha (WER publicado por OpenAI; aquí no se dispone del dato) | Apache 2.0 | HF |
| `Xylolabs/whisper-large-v3-Tenstorrent-Tensix` carpeta `bfp8-packed/` | 1.550 M | 30 s | NPU Tenstorrent Tensix | 1,16 % | Apache 2.0 | Diferencia principal: 51,9 W frente a 46,0 W |

Comparativa con otros modelos de ASR cuantizados o NPU-ready no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación cuantizada: aunque el WER en LibriSpeech `test-clean` sea 1,16 % en ambas variantes, no se han publicado métricas en la versión original ni en dominios ruidosos o no ingleses, por lo que no se puede cuantificar la degradación real frente a `whisper-large-v3` en FP16.
- El modelo base Whisper large-v3 presenta sesgos heredados (rendimiento inferior en determinados acentos y lenguas de bajos recursos) que esta exportación no corrige.
- Riesgo de alucinación típico de Whisper en audios con silencios prolongados, ruido o música; no hay mitigaciones documentadas en la model card.
- Limitación de ventana: la detección de idioma y el procesamiento se realizan por bloques de 30 s; audios con cambios de idioma dentro de una misma ventana pueden degradar la transcripción.
- Restricción de hardware: solo se ejecuta sobre NPU Tensix con `tensix-runner >= 0.4.0`; no hay ruta de inferencia estándar (PyTorch, ONNX) incluida en el repositorio.
- Primera ejecución con coste elevado por compilación de kernels.
- Licencia Apache 2.0 permite uso comercial, pero se debe revisar `NOTICE` y `LICENSE` del repositorio, y recordar que el proyecto no está afiliado a Tenstorrent Inc. ni utiliza sus marcas con permiso.
- Solo 0 descargas y 0 likes en el momento de la consulta; comunidad muy reducida y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-Tenstorrent-Tensix
- Model base: https://huggingface.co/openai/whisper-large-v3
- Model Zoo (guía de ejecución): https://modelzoo.xylolabs.com/m/whisper-large-v3-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Agente oTensix: https://github.com/XylolabsInc/oTensix
- Dataset de calibración FLEURS: https://huggingface.co/datasets/google/fleurs
