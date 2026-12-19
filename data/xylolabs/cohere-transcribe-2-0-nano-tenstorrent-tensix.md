# Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix

## Resumen

Cohere Transcribe 2.0 Nano Tenstorrent Tensix es un paquete de pesos "preparados para operador" derivado del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, adaptado para su ejecución en aceleradores NPU Tensix de Tenstorrent. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su propósito es ofrecer un formato de pesos listo para cargar en el stack `ttnn`/`tensix-runner` sin necesidad de conversión previa.

El artefacto contiene un único directorio, `components-bfp8/`, con 824 operandos: 274 en BFP8, 506 en BF16 nativo y 44 en FP32 estático, que cubren el frontend, el subsampling, 24 capas de encoder, 4 capas de decoder, la cabeza de salida, el módulo de alineamiento y 9 buckets de frames. El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

Su relevancia es acotada pero clara: permite desplegar un modelo ASR multilingüe (14 idiomas) sobre hardware Tenstorrent Blackhole con un rendimiento medido de RTF 0,0174 (57,36x en tiempo real) y un WER del 1,16% sobre LibriSpeech test-clean, con un consumo de 38,88 W y 0,678 J por segundo de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (24 capas de encoder, 4 de decoder, frontend, subsampling, head y alignment) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (274 operandos), BF16 nativo (506), FP32 estático (44) |
| Idiomas soportados | ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (operandos preparados para Tensix) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla con arquitectura encoder-decoder: un frontend de procesado de audio, un módulo de subsampling, 24 capas de encoder y 4 capas de decoder, más una cabeza de salida y un módulo de alineamiento. El paquete de Xylolabs no reentrena el modelo, sino que reorganiza y convierte los pesos del checkpoint original en operandos compatibles con el formato nativo de los NPU Tensix: BFP8 para las capas donde la cuantización de bloque es viable, BF16 para los tensores sensibles y FP32 para los 44 operandos estáticos que requieren precisión completa. También incluye 9 buckets de frames para gestionar distintas duraciones de audio sin recompilación dinámica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: coreano, inglés, japonés, chino, alemán, español, francés, italiano, portugués, árabe, neerlandés, polaco, vietnamita y griego.
- Transcripción de audio con alineamiento temporal mediante el módulo de alignment incluido en el paquete.
- Procesado de audio de duración variable gracias a los 9 buckets de frames.
- Ejecución en NPU Tenstorrent Tensix (Blackhole) mediante el stack `ttnn` y `tensix-runner`.
- Carga directa de operandos con el script `components-bfp8/load_components.py` para inspección de tensores.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en tiempo real: con un RTF de 0,0174 (57,36x tiempo real) sobre una sola chip Blackhole p300c, el modelo puede transcribir flujos de audio en directo con margen sobrado para tareas posteriores de resumen o indexación.
- Subtitulado multilingüe de vídeo: los 14 idiomas soportados y el módulo de alineamiento permiten generar subtítulos con marcas temporales para contenido en inglés, español, japonés, coreano o árabe desde un único modelo.
- Procesado de audio en el borde (edge) con bajo consumo: 38,88 W y 0,678 J por segundo de audio lo hacen adecuado para despliegues en dispositivos con restricciones energéticas basados en Blackhole, como cajas QuietBox.
- Servicio de transcripción por lotes en centro de datos: el formato de operandos precompilados elimina la conversión en tiempo de carga (0,26 s de load), lo que reduce la latencia de arranque en despliegues contenerizados.
- Evaluación e investigación en hardware alternativo: el paquete permite medir el rendimiento de un modelo ASR de referencia sobre NPU Tensix sin portar manualmente cada operador, útil para estudios comparativos frente a GPU.
- Integración en pipelines de accesibilidad: transcripción de audio a texto para aplicaciones de accesibilidad en varios idiomas, con la ventaja de ejecutarse en hardware de bajo consumo y licencia permisiva.
- Benchmarking de cuantización BFP8: al separar explícitamente operandos BFP8, BF16 y FP32, el paquete sirve para analizar el impacto de la cuantización de bloque en la precisión (WER del 1,16% en LibriSpeech test-clean).

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre una chip Tenstorrent Blackhole p300c en un QuietBox 2 (`ttnn 0.83.0`, `tensix-runner 556211e`), con 40 enunciados de LibriSpeech test-clean (362,0 s de audio, pasada en caliente tras warmup de buckets):

| Variante | Chips | RTF | Velocidad | WER | Wall (s) | Load (s) | Potencia (W) | Energía (J/audio-s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `components-bfp8/` | 1 | 0,0174 | 57,36x | 1,16% | 6,31 | 0,26 | 38,88 | 0,678 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, específicamente Blackhole (medido en p300c dentro de QuietBox 2). No se documenta soporte para Wormhole en la información disponible.
- VRAM: no aplica; el modelo se ejecuta en memoria del NPU Tensix, no en GPU.
- GPU recomendadas: no disponible; este paquete está orientado exclusivamente a Tenstorrent Tensix.
- Consumo medido: 38,88 W en la configuración de benchmark.
- Software necesario: `ttnn 0.83.0` y `tensix-runner` (commit 556211e o posterior), con el módulo `tensix_runner.models.cohere_transcribe_v2.CohereTranscribeV2`.
- Carga: 0,26 s de load en caliente; descarga del repositorio de 1,0 GB mediante `hf download`.
- Latencia y throughput: RTF 0,0174, equivalente a 57,36x tiempo real sobre una sola chip.
- Opciones de despliegue: `tensix-runner` y carga directa de tensores con `components-bfp8/load_components.py`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Tensix, este paquete) | no disponible | no disponible | WER 1,16% en LibriSpeech test-clean; RTF 0,0174 en Blackhole p300c | Apache 2.0 | Hugging Face (Xylolabs) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (CohereLabs) |
| Otras alternativas ASR multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base, del que este paquete deriva: mismos pesos, pero reorganizados en operandos BFP8/BF16/FP32 para ejecución en Tensix. No se dispone de datos de benchmarks de modelos ASR alternativos en la información proporcionada.

## Limitaciones y advertencias

- El paquete está diseñado exclusivamente para NPU Tenstorrent Tensix; no es directamente utilizable en GPU ni CPU sin reconversión de vuelta al formato del modelo base.
- No se documentan sesgos conocidos del modelo base en la información disponible.
- El WER del 1,16% se ha medido únicamente sobre LibriSpeech test-clean (inglés); no hay datos de precisión para los otros 13 idiomas soportados.
- Riesgo de alucinación en transcripciones con audio ruidoso o de baja calidad: no se documentan métricas en condiciones adversas.
- La cuantización BFP8 de 274 operandos puede degradar la precisión frente al checkpoint original en BF16/FP32; no se publica una comparativa de WER entre variantes de cuantización.
- Licencia Apache 2.0 permisiva para uso comercial, pero el proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto recién publicado y sin validación comunitaria amplia.
- Requiere versiones concretas del stack (`ttnn 0.83.0`, `tensix-runner` commit 556211e); cambios de versión pueden romper la compatibilidad de los operandos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Commit de referencia de `tensix-runner`: https://github.com/XylolabsInc/tensix-runner/tree/556211e604b29e01a68eeb5be3ddfc74a2abd81b
- Repositorio `tensix-bfp-gptq` (recursos gráficos): https://github.com/XylolabsInc/tensix-bfp-gptq
- Protocolo de benchmarks: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Script de carga de componentes: `components-bfp8/load_components.py` dentro del repositorio de Hugging Face
