# Renesas/Qwen3-ASR-1.7B-GGUF

## Resumen

Renesas/Qwen3-ASR-1.7B-GGUF es una conversión a formato GGUF del modelo Qwen/Qwen3-ASR-1.7B, un sistema de reconocimiento automático del habla (ASR) con capacidad de identificación de idioma. La conversión la publica Renesas y está optimizada para su plataforma X5H (SoC R-Car X5H con NPU), con soporte de cuantización W4A16 y FP16 sobre el acelerador NPX.

El modelo combina un codificador de audio de 24 capas (hidden size 1024, 16 cabezas, 128 mel bins, salida de 2048 dimensiones) con un decodificador de texto tipo transformer de 28 capas (hidden size 2048, 16 cabezas de atención y 8 cabezas KV, FFN de 6144, vocabulario de 151.936 tokens, RoPE theta 1e6). El total de parámetros de los pesos es de 2.031.739.904 (~2,03 mil millones).

Su relevancia radica en que es una implementación de ASR generativo lista para desplegar en hardware embebido automovilístico/industrial de Renesas, con licencia Apache 2.0 y soporte declarado de 30 idiomas y 22 dialectos chinos. El repositorio ocupa 6,3 GB e incluye binarios, coeficientes y ficheros GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de audio (24 capas, hidden 1024, FFN 4096, 16 cabezas, head dim 64, 128 mel bins) + decoder de texto transformer (28 capas, hidden 2048, FFN 6144, 16 cabezas, 8 cabezas KV, head dim 128, group size 2, vocab 151.936, RMSNorm eps 1e-6, RoPE theta 1e6) |
| Parámetros totales | 2.031.739.904 (~2,03 B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 y W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos (según model card); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3-ASR-1.7B-FP16.gguf y mmproj-Qwen3-ASR-1.7b-FP16.gguf) |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal de tipo encoder-decoder orientado a ASR: un codificador de audio procesa la señal (128 mel bins, 24 capas, hidden 1024, 16 cabezas de 64 dimensiones, salida proyectada a 2048) y un decodificador de texto de 28 capas genera la transcripción. El decodificador emplea atención con 8 cabezas KV (GQA con group size 2), RMSNorm con epsilon 1e-6 y RoPE con theta 1.000.000, lo que sugiere ventanas de contexto largas en el componente de texto. El vocabulario es de 151.936 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es Qwen/Qwen3-ASR-1.7B; esta ficha corresponde únicamente a la conversión GGUF y al empaquetado para la plataforma Renesas X5H, que incluye binarios runners, módulos de kernel, firmwares y coeficientes W4A16 para ejecutar en la NPU (NPX) del SoC.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Identificación de idioma (language identification) integrada.
- Soporte declarado de 30 idiomas y 22 dialectos chinos.
- Inferencia en modo conversacional (tag `conversational` en el Hub).
- Ejecución en hardware embebido Renesas X5H con offloading completo del encoder de audio y del decoder LLM a la NPU (NPX).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en tiempo real en dispositivos embebidos: el modelo puede ejecutarse sobre la NPU del SoC Renesas X5H con cuantización W4A16, lo que permite integrar ASR en equipos con restricciones de consumo y sin GPU dedicada.
- Identificación de idioma previa a la transcripción: útil en sistemas de atención multilingüe donde el idioma del usuario no se conoce a priori y debe detectarse a partir del audio.
- Subtitulado y actas de reuniones: el decoder de texto de 28 capas con vocabulario de 151.936 tokens permite generar transcripciones en los 30 idiomas soportados.
- Asistentes de voz en vehículo o industria: al estar empaquetado para X5H (plataforma de Renesas orientada a automoción/industrial), encaja en cabinas conectadas o interfaces manos libres.
- Pipelines de voz a texto en servidores: los ficheros GGUF en FP16 pueden cargarse con runtimes compatibles con GGUF (por ejemplo, llama.cpp con soporte multimodal) para transcripción por lotes.
- Transcripción de contenido en chino con variantes dialectales: el soporte de 22 dialectos chinos lo hace adecuado para aplicaciones de ASR en mercados sinohablantes.
- Evaluación comparativa de precisión/rendimiento en NPU: los runners incluidos permiten medir prefill y decode rate en el dispositivo para validar despliegues antes de producción.

## Benchmarks y rendimiento

La model card incluye métricas de rendimiento de inferencia (no de precisión ASR) medidas con una muestra de audio en inglés de 15 segundos sobre X5H en un único clúster NPX, con offloading de audio encode y LLM decoder a la NPU:

| Modelo | Precisión | Dispositivo | Offloading | Prefill (tokens/s, batch=1) | Decode (tokens/s) |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B | W4A16 | X5H - Single Cluster NPX | AudioEncode [NPX], LLM Decoder [NPX] | 20,84 | 20,71 |
| Qwen3-ASR-1.7B | FP16 | X5H - Single Cluster NPX | AudioEncode [NPX], LLM Decoder [NPX] | 12,28 | 12,23 |

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible en la model card; el modelo tiene ~2,03 B de parámetros, por lo que en FP16 rondaría los 4 GB de pesos y en cuantizaciones de 4 bits alrededor de 1-1,5 GB, pero estos valores no están confirmados por el autor.
- Hardware objetivo principal: placa Renesas X5H con SDK v4.34.0 y NPU NPX; se requiere el runner específico (qwen3-asr-w4a16-runner o qwen3-asr-runner) y los ficheros GGUF FP16 más el mmproj.
- GPU recomendadas: no documentadas. Al ser un GGUF multimodal, podría ejecutarse en GPUs consumer compatibles con runtimes GGUF, pero no hay validación oficial en la información disponible.
- Despliegue: los runners oficiales de Renesas para X5H (W4A16 y FP16). No se documenta soporte oficial con vLLM, TGI, Ollama ni llama.cpp en la model card, aunque el formato GGUF es compatible con ecosistemas GGUF.
- Latencia y throughput: en X5H con W4A16, ~20,7 tokens/s en decode y ~20,8 tokens/s en prefill (batch=1, audio de 15 s en inglés). En FP16, ~12,2 tokens/s en decode y ~12,3 tokens/s en prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3-ASR-1.7B-GGUF | ~2,03 B | No disponible | 30 idiomas + 22 dialectos chinos | Apache 2.0 | GGUF + runners X5H |
| Qwen/Qwen3-ASR-1.7B (base) | ~2,03 B | No disponible | 30 idiomas + 22 dialectos chinos | Apache 2.0 | Pesos originales en HF |
| Alternativas ASR open source (p. ej. Whisper) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros sistemas ASR no se ha podido completar con datos verificables en la información proporcionada; el único punto de comparación directo es el modelo base Qwen/Qwen3-ASR-1.7B, del que esta ficha es una conversión GGUF empaquetada para X5H.

## Limitaciones y advertencias

- No hay métricas de precisión (WER) publicadas en la información disponible, por lo que el rendimiento de transcripción no está verificado.
- El soporte de idiomas se declara de forma agregada (30 idiomas, 22 dialectos chinos); no se detalla la lista ni la calidad por idioma.
- La longitud de contexto no está documentada, lo que dificulta planificar transcripciones de audio muy largas.
- El despliegue documentado está atado a la plataforma Renesas X5H y al SDK v4.34.0; fuera de ese entorno no hay instrucciones oficiales de ejecución.
- Los binarios runners se distribuyen como instaladores Linux con `--skip-license`; conviene revisar los términos de uso del software de Renesas aparte de la licencia Apache 2.0 del modelo.
- Riesgo de alucinación inherente a modelos generativos de ASR: en audio ruidoso o con solapamiento de voces puede generar texto no presente en la señal.
- Licencia Apache 2.0 permite uso comercial, pero el empaquetado y los binarios específicos de Renesas pueden tener condiciones propias no detalladas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Arquitectura (imagen referenciada en la model card): qwen3_asr_model_architecture.jpg (en el propio repositorio)
