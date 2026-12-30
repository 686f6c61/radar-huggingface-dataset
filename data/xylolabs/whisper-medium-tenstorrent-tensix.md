# Xylolabs/whisper-medium-Tenstorrent-Tensix

## Resumen
`whisper-medium-Tenstorrent-Tensix` es una cuantización del modelo de reconocimiento automático del habla (ASR) `openai/whisper-medium` (769 M de parámetros) publicada por Xylolabs, empaquetada específicamente para las NPU Tenstorrent Tensix de la familia Blackhole. El objetivo es ejecutar Whisper medium íntegramente en silicio de Tenstorrent mediante el stack `tt-metal`/`ttnn` y el runner propio `tensix-runner`, con pesos en formato block-floating-point `bfloat8_b` para las proyecciones lineales del encoder y decoder y `bf16` para embeddings, convoluciones y normalizaciones. El repo ocupa 0,9 GB, con un directorio `bfp8-packed/` de 831,5 MB.

El modelo hereda la arquitectura Transformer encoder-decoder de Whisper medium, entrenada originalmente por OpenAI sobre 680 000 horas de audio etiquetado con supervisión débil, y conserva las capacidades de transcripción multilingüe y traducción de voz del modelo base. La relevancia de esta versión es que, según las mediciones del autor en una única chip Blackhole p300c, alcanza un RTF de 0,0468 en una ventana caliente de 30 s y un 1,80 % de WER en 40 clips de LibriSpeech test-clean, con un consumo de 44 W de placa (límite de 180 W), lo que la convierte en una alternativa de inferencia ASR sobre aceleradores no-GPU con cuantización block-floating-point y trazado de kernels (`--trace`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia) heredado de `openai/whisper-medium` |
| Parametros totales | 769 M (indicado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja sobre ventanas de audio de 30 s; la card no detalla longitud de contexto token a token) |
| Tipos de cuantizacion | `bfloat8_b` (block floating point 8-bit) en proyecciones lineales del encoder y decoder; `bf16` en embeddings, convoluciones y normas; pesos empaquetados como tiles Tensix |
| Idiomas soportados | no disponible en la card (el modelo base `whisper-medium` es multilingüe; los ejemplos de la card usan `--language en`) |
| Licencia | Apache 2.0 (con `NOTICE` de modificaciones de Xylolabs/Jiyong Youn, 2026) |
| Formato de pesos | `bfp8-packed/` (Tensix packed tiles, safetensors en el repo) |

## Arquitectura y entrenamiento
La arquitectura es la de Whisper medium: un transformer encoder-decoder con 769 M de parámetros, pensado para ASR y traducción de voz. Los pesos se derivan del checkpoint `openai/whisper-medium` mediante un proceso de cuantización block-floating-point (BFP) desarrollado en el repositorio `tensix-bfp-gptq`, según la documentación del autor. Las lineal del encoder y decoder se almacenan como `bfloat8_b` empaquetado en tiles nativos de Tensix, mientras que los embeddings de tokens (compartidos entre entrada y salida) y las capas de convolución y normalización permanecen en `bf16`. No se entrena un modelo nuevo: se cuantiza el checkpoint base sin datos de entrenamiento adicionales indicados en la card.

El entrenamiento original de Whisper, descrito en el paper `arXiv:2212.04356` (Radford et al., OpenAI), emplea 680 000 horas de audio etiquetado con supervisión débil, y whisper-medium se entrenó sobre datos multilingües (el checkpoint `medium` existe en versión multilingüe y en versión English-only; el modelo base referenciado aquí es el multilingüe). La card no detalla la composición exacta del dataset ni si hubo etapas de RLHF/DPO; tampoco reporta detalles del proceso de cuantización BFP más allá de la nomenclatura `bfloat8_b` y del empaquetado en tiles.

## Capacidades
- Transcripción ASR en inglés (los ejemplos de la card usan `--language en`); el checkpoin base soporta multilingüe y traducción de voz, pero la card no lo verifica explícitamente para esta versión cuantizada.
- Reconocimiento de voz con salida token a token consistente entre ejecución eager y trazada (la card indica coincidencia exacta de tokens en la ventana de 30 s medida).
- Ejecución trazada con `--trace y kernels compilados (`tensix-kernels`), pensada para despliegue de producción en hardware Tenstorrent.
- Compatibilidad con el runner `tensix-runner` y con la integración `oTensix` (alias corto `whisper:medium`).
- No se indican capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de ASR.

## Casos de uso
- Transcripción de audio en borde para NPU Tenstorrent: desplegar Whisper medium en un TT-QuietBox 2 con chips Blackhole para procesar colas de audio sin depender de GPU, con un consumo de 44 W por chip medido en inferencia.
- Servicios de logística y centros de datos con voz: transcribir notas de voz o llamadas a soporte en hardware no-GPU cuando el despliegue ya sea Tenstorrent, aprovechando el RTF de 0,0468 en ventana caliente de 30 s.
- Procesamiento por lotes de LibriSpeech y datasets ASR: usar el modelo con `tensix-runner` para evaluar pipelines de ASR con un WER de 1,80 % en 40 clips test-clean, con trazado activado para perfilado de kernels.
- Integración en pipelines de CI para modelos ASR sobre Tensix: compilar kernels y validar soporte de cuantización `bfloat8_b` frente a `bf16`, usando la coincidencia exacta de tokens como test de regresión.
- Investigación en cuantización block-floating-point: comparar el impacto de `bfloat8_b` frente a cuantizaciones estándar (int8, fp8) en un checkpoint conocido como Whisper medium.
- Aplicaciones de transcripción con requisitos de eficiencia energética: utilizar la medida de 44 W por chip para deployments con restricción de presupuesto térmico y eléctrico.
- Prototipado con agentes de código: el quickstart de la card permite a un agente descargar el repo y lanzar `tensix-runner transcribe` sobre un WAV de entrada sin configuración manual extensa.

## Benchmarks y rendimiento
Datos de la model card medidos en una única chip Tenstorrent Blackhole p300c (límite de placa de 180 W), con `tensix-runner` (fuente 2026-12-16) y `tensix-kernels` (2026-12-14) sobre TT-NN 0.83.0:

| Metrica | Valor |
|---|---|
| Carpeta evaluada | `bfp8-packed/` |
| Chips | 1 |
| RTF en ventana caliente de 30 s | 0,0468 (1,403 s para 94 tokens, coincidencia exacta de tokens entre eager y trazado) |
| RTF en 40 clips LibriSpeech test-clean | 0,0707 (25,59 s de tiempo total para 362,0 s de audio) |
| WER LibriSpeech test-clean (40 clips, 945 palabras, greedy en inglés) | 1,80 % |
| Consumo | 44,0 W |

No se han publicado en la información proporcionada resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) porque este es un modelo ASR; no se reportan WER para otras configuraciones ni comparaciones con `openai/whisper-medium` en GPU.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix, familia Blackhole (la card cita TT-QuietBox 2 y un chip Blackhole p300c con límite de placa de 180 W).
- No se indica ejecución en GPU NVIDIA/AMD; no hay estimaciones de VRAM publicadas en la card.
- El tamaño del repo es de 0,9 GB (831,5 MB en `bfp8-packed/`), lo que orienta el espacio de almacenamiento necesario.
- Despliegue mediante `tensix-runner` y `tensix-kernels`; la primera ejecución compila kernels y es más lenta.
- Opciones como vLLM, llama.cpp u Ollama no están soportadas según la información disponible.
- Consumo medido: 44,0 W en un chip Blackhole p300c durante la inferencia evaluada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Plataforma |
|---|---|---|---|---|---|
| `Xylolabs/whisper-medium-Tenstorrent-Tensix` | 769 M | No disponible (ventanas de 30 s) | 1,80 % WER LibriSpeech test-clean (40 clips), RTF 0,0468 | Apache 2.0 | Tenstorrent Tensix (Blackhole) con `tensix-runner` |
| `openai/whisper-medium` (base cuantizado) | 769 M | No disponible (ventanas de 30 s) | No reportado en la card para GPU | Apache 2.0 | GPU/CPU con bibliotecas estándar |
| `openai/whisper-large-v2` | 1550 M | No disponible (ventanas de 30 s) | No reportado en la información disponible | Apache 2.0 | GPU/CPU |
| Whisper large (1550 M) | 1550 M | No disponible (ventanas de 30 s) | No reportado en la información disponible | Apache 2.0 | GPU/CPU |

La comparativa directa en la misma plataforma solo es posible frente al checkpoint base de Whisper medium; no hay datos de benchmarks en GPUs en la información proporcionada.

## Limitaciones y advertencias
- Es un checkpoint cuantizado (`bfloat8_b` block floating point) sobre pesos empaquetados para Tensix: no es un checkpoint genérico de Hugging Face Transformers y no se espera carga directa con `pipeline` o `AutoModel` sin adaptación.
- Requiere el stack Tenstorrent (`tt-metal`, `ttnn` 0.83.0) y `tensix-runner`/`tensix-kernels`; no es portable a GPU o CPU sin reconversión.
- La card no documenta pérdida de precisión por cuantización más allá de la coincidencia exacta de tokens en la ventana medida; no hay datos de WER para idiomas distintos del inglés en esta versión.
- Whisper, como modelo de ASR, puede alucinar transcripciones en segmentos con ruido o música y reproducir sesgos de los datos originales; no se reportan auditorías de sesgo en la card.
- La licencia Apache 2.0 permite uso comercial, pero el archivo `NOTICE` documenta modificaciones de Xylolabs Inc. y Jiyong Youn que deben conservarse.
- Aviso de marcas: no es un proyecto afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- La primera ejecución compila kernels y es más lenta; los tiempos reportados corresponden a una configuración concreta de chip, versiones de kernel y datos de evaluación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-medium
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-medium-tenstorrent-tensix/
- Runner `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels` (rama `v0.4.0`): https://github.com/XylolabsInc/tensix-kernels
- Proyecto de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Integración `oTensix`: https://github.com/XylolabsInc/oTensix
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
