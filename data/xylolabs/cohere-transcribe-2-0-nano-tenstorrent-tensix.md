# Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix

## Resumen

Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix es una preparación de pesos del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). No es un modelo nuevo: es una conversión cuantizada y empaquetada en componentes operativos (frontend, subsampling, 24 capas de encoder, 4 capas de decoder, cabeza de salida y alineamiento) lista para el runtime `tensix-runner`.

El interés actual de esta ficha radica en que ofrece una vía de despliegue de ASR en hardware NPU alternativo a GPU, con pesos en BFP8 y BF16 nativos y métricas publicadas sobre un chip Blackhole p300c: RTF de 0,0174, velocidad 57,36x en tiempo real y un WER del 1,16 % sobre 40 locuciones de LibriSpeech test-clean.

El modelo base es un sistema de transcripción multilingüe que cubre 14 idiomas (coreano, inglés, japonés, chino, alemán, español, francés, italiano, portugués, árabe, neerlandés, polaco, vietnamita y griego) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa aproximadamente 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (24 capas de encoder y 4 de decoder, con frontend y módulo de subsampling) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio procesada por buckets de frames; 9 frame buckets) |
| Tipos de cuantizacion | BFP8 (274 operandos), BF16 nativo (506), FP32 estático (44) |
| Idiomas soportados | ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como componentes (`components-bfp8/`), con `load_components.py` para inspección |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |
| Hardware objetivo | Tenstorrent Tensix (Blackhole, Wormhole) |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder orientado a reconocimiento automático de voz. El pipeline se descompone en frontend de audio, módulo de subsampling, 24 capas de encoder, 4 capas de decoder, cabeza de salida y módulo de alineamiento, organizado en 9 buckets de frames para gestionar distintas duraciones de audio. La preparación para Tensix distribuye los operandos en tres precisiones: BFP8 (formato de bloque de 8 bits específico de Tenstorrent), BF16 nativo y FP32 estático para las operaciones que requieren mayor rango dinámico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta conversión tampoco detalla innovaciones de decodificación (como decodificación especulativa) ni mecanismos de atención lineal. El trabajo de Xylolabs se limita a la cuantización y empaquetado de operandos para el runtime `tensix-runner`, manteniendo la arquitectura del modelo original de CohereLabs.

## Capacidades

- Reconocimiento automático de voz (ASR) en 14 idiomas: coreano, inglés, japonés, chino, alemán, español, francés, italiano, portugués, árabe, neerlandés, polaco, vietnamita y griego.
- Transcripción de audio con alineamiento temporal mediante el módulo de alineamiento incluido en el paquete de componentes.
- Procesamiento por buckets de frames (9 buckets), lo que permite manejar entradas de distinta duración con un coste de cómputo acotado.
- Ejecución en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante `tensix-runner`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio generativo; el modelo es exclusivamente de transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas en tiempo real: con un RTF de 0,0174 sobre Blackhole p300c (57,36x tiempo real), el modelo puede transcribir flujos de audio en directo con margen sobrado para procesar varios canales simultáneos en un solo chip.
- Subtitulado automático multilingüe: los 14 idiomas soportados permiten generar subtítulos para contenido en español, inglés, japonés, árabe o vietnamita desde un único modelo desplegado en NPU.
- Despliegue en edge con bajo consumo: las métricas publicadas (38,88 W y 0,678 J por segundo de audio) lo hacen adecuado para dispositivos con restricciones energéticas donde una GPU no es viable.
- Procesamiento por lotes de archivos de audio en servidores con NPU: el particionado en 9 buckets de frames y el cargador en streaming permiten encolar audios de duración variable sin recargar el modelo (carga de 0,26 s).
- Integración en pipelines de accesibilidad: transcripción de voz a texto para sistemas de ayuda a personas con discapacidad auditiva, aprovechando el WER del 1,16 % en inglés test-clean.
- Análisis de grabaciones de atención al cliente: transcripción masiva de llamadas en varios idiomas para extracción posterior de métricas y búsqueda, con el modelo ejecutándose en hardware Tensix dedicado.
- Evaluación e investigación en hardware alternativo: el paquete sirve como referencia para comparar el rendimiento de ASR en NPU Tensix frente a GPU, con protocolo de benchmark documentado en `BENCHMARKS.md`.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre un chip Tenstorrent Blackhole p300c en QuietBox 2 (`ttnn 0.83.0`, `tensix-runner` del 2026-12-17), sobre 40 locuciones de LibriSpeech test-clean (362,0 s de audio, pasada en caliente tras warmup de buckets):

| Variante | Chips | RTF | Velocidad | WER | Wall (s) | Carga (s) | Potencia (W) | Energía (J/s de audio) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `components-bfp8/` | 1 | 0,0174 | 57,36x | 1,16 % | 6,31 | 0,26 | 38,88 | 0,678 |

No se han publicado en la información disponible resultados de benchmarks comparativos frente a otros modelos (MMLU, HumanEval, GSM8K u otros) ni métricas del modelo base en GPU.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, validado en un chip Blackhole p300c dentro de QuietBox 2. No hay datos de ejecución en Wormhole ni en configuraciones multi-chip.
- VRAM: no aplica; el modelo se ejecuta sobre memoria del NPU Tensix. El repositorio de pesos ocupa 1,0 GB.
- GPU: no se documenta soporte para GPU NVIDIA o AMD en esta preparación; el runtime es específico de Tensix (`tensix-runner`).
- Consumo medido: 38,88 W durante la inferencia y 0,678 J por segundo de audio procesado en Blackhole p300c.
- Latencia y throughput: RTF de 0,0174 y 57,36x tiempo real sobre el protocolo de benchmark indicado.
- Opciones de despliegue: `tensix-runner` (clase `CohereTranscribeV2` del paquete `tensix_runner.models.cohere_transcribe_v2`), con carga mediante `hf download` del directorio `components-bfp8/` y script `load_components.py` para inspección de tensores.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix (esta ficha) | no disponible | no disponible | WER 1,16 % en LibriSpeech test-clean (Blackhole p300c) | Apache 2.0 | Hugging Face, runtime tensix-runner |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas del modelo base | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, Whisper u otros sistemas ASR multilingües). La única comparación directa posible es con el modelo base de CohereLabs, del que esta ficha no incluye métricas propias.

## Limitaciones y advertencias

- El WER publicado (1,16 %) corresponde exclusivamente a LibriSpeech test-clean en inglés; no hay métricas para el resto de los 13 idiomas ni para audio con ruido, acentos o dominio conversacional.
- El benchmark se realizó sobre 40 locuciones y un único chip Blackhole p300c; el rendimiento en otras configuraciones (Wormhole, multi-chip, lotes mayores) no está documentado.
- La cuantización BFP8 puede degradar la precisión frente al modelo base en BF16/FP32; no se publica una comparación de WER entre la variante BFP8 y el modelo original.
- El modelo está empaquetado para Tensix y depende de `tensix-runner`; no es portable a GPU ni a CPU sin una conversión adicional no documentada.
- Riesgo de alucinación en transcripción: como todo sistema ASR encoder-decoder, puede generar texto plausible en segmentos de silencio o audio degradado; no se documentan mecanismos de detección de silencio o confianza.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales documentadas para uso comercial; el proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.
- Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.; su mención en la ficha no implica respaldo.
- No se documentan sesgos conocidos del modelo base ni limitaciones específicas de idioma más allá de la lista de 14 idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/cohere-transcribe-2.0-nano-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Protocolo de benchmarks: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
