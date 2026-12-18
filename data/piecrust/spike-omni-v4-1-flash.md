# Piecrust/Spike-Omni-V4.1-Flash

## Resumen
Spike-Omni-V4.1-Flash es un modelo multimodal "omni" de Piecrust que combina un LLM de la familia DeepSeek-V4.1 (versión Flash "abliterated", sin censura) con un codificador de audio extraído de Qwen3-ASR-1.7B y un proyector entrenado que conecta ambos. El resultado es un modelo autónomo de texto + visión + audio nativo de aproximadamente 511 GB, con una ventana de contexto de 1 millón de tokens y soporte para ocho idiomas europeos (de, en, fr, es, it, nl, pl, pt).

La propuesta técnica principal es eliminar el bucle clásico STT → LLM: en lugar de transcribir el audio a texto y pasarlo al modelo de lenguaje, el codificador acústico de 314M de parámetros genera embeddings que entran directamente en el prefill de DeepSeek, con una latencia de frontend de audio de 15-25 ms para clips de 2 segundos. El modelo se publica bajo licencia Apache-2.0 y en formato transformers con safetensors en FP4/FP8/BF16.

Es relevante ahora porque aborda un cuello de botella habitual en asistentes de voz y agentes de escritorio (errores de transcripción en nombres propios, comandos mixtos de idiomas y términos de dominio) sin sacrificar las capacidades de texto, código, razonamiento y visión del modelo base, cuyos pesos se mantienen sin cambios según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM DeepSeek-V4.1 con MoE FP4/FP8 + vision aligner + audio encoder AuT de 314M + proyector MLP de 36,73M) |
| Parametros totales | No disponible (el repo ocupa 511,0 GB; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (6,25 tokens de audio por segundo + 2 delimitadores) |
| Tipos de cuantizacion | FP4, FP8, BF16 (pesos mixtos en safetensors) |
| Idiomas soportados | de, en, fr, es, it, nl, pl, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (48 shards del LLM + `audio_tower.safetensors` + `audio_aligner.safetensors`) |

## Arquitectura y entrenamiento
El modelo es un merge de dos componentes: por un lado, `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated` (510,3 GB, con arquitectura DeepSeek-V4.1 que el autor describe con atención, Engram, mHC y MoE en FP4/FP8/BF16, más un vision aligner); por otro, el codificador acústico `audio_tower` de 314M extraído de `Qwen/Qwen3-ASR-1.7B`, sin su decodificador de texto Qwen. Entre ambos se inserta un proyector MLP de 36,73M de parámetros en BF16 (`audio_aligner.safetensors`, 73,5 MB) entrenado en dos fases (Phase 1 `step_005000` y Phase 2 `step_000300`).

El entrenamiento del proyector se realizó sobre datos de audio en los ocho idiomas europeos declarados. El autor afirma que los pesos del LLM, la visión y el MoE FP4 no se modificaron (0,000 % de deriva), de modo que las capacidades de texto, código, razonamiento y visión son idénticas al modelo base. El codificador de audio opera de forma no autorregresiva: una sola pasada convierte el audio en embeddings que se concatenan al prompt junto con el contexto visual y la historia de conversación. Se menciona también un adaptador "drop-in" independiente de 73,5 MB (`Piecrust/Spike-Audio-Adapter-V4.1-Flash`) para quien ya tenga el modelo base en local.

## Capacidades
- Generación de texto, razonamiento, código y matemáticas heredados del LLM DeepSeek-V4.1-Flash.
- Visión nativa (image-text-to-text) mediante el vision aligner del modelo base.
- Entrada de audio nativa (audio-text-to-text) en ocho idiomas europeos, sin paso intermedio de STT.
- Respuesta directa a preguntas habladas ("Omni Q&A") combinando audio, imagen y texto en el mismo prompt.
- Ventana de contexto de 1M tokens, con audio codificado a 6,25 tokens por segundo.
- Modelo "abliterated" / uncensored: sin las capas de rechazo habituales del modelo base.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Asistentes de voz en tiempo real: el frontend de audio de 15-25 ms permite comandos hablados con latencia baja, evitando el retardo del decodificado ASR autorregresivo.
- Agentes de escritorio y control por voz: comandos mixtos de idiomas y nombres de aplicaciones ("Mach mal Dark Mode an in den Settings") entran como embeddings acústicos y no se degradan por errores de transcripción.
- Atención al cliente multilingüe: con 1M de tokens de contexto y ocho idiomas europeos, puede mantener conversaciones largas con historial completo y audio del cliente.
- Análisis de reuniones y llamadas: transcripción implícita más resumen y extracción de acciones en una sola pasada, sin pipeline STT separado.
- Accesibilidad: interfaces que aceptan voz y devuelven texto o descripción de imágenes para usuarios con discapacidad visual.
- Evaluación de modelos sin censura: útil para investigación sobre comportamiento de modelos abliterated en tareas de seguridad y alineamiento.
- Procesamiento de contenido audiovisual: descripción de vídeos o clips combinando pistas de audio e imagen en el mismo contexto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER en comandos de voz zero-shot (global) | 2,38 % |
| WER en inglés | 0,0 % |
| WER en alemán | 4,55 % |
| Aciertos exactos en comandos (7 de 8 idiomas) | 7/8 |
| Pérdida de validación en EU-8 held-out | 0,2018 |
| Perplejidad en EU-8 held-out | 1,224 (PL 1,088 · ES 1,119 · DE 1,150 · EN 1,192) |
| Latencia del frontend de audio (clip de 2 s) | ~15-25 ms |
| Deriva de pesos del LLM respecto al base | 0,000 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma fiable; el repositorio ocupa 511 GB en safetensors FP4/FP8/BF16, por lo que la inferencia completa requiere múltiples GPUs de centro de datos.
- GPU recomendadas: clústeres con H100/A100 de 80 GB o superiores; no cabe en GPU de consumo.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se reporta la latencia del frontend de audio (15-25 ms por clip de 2 s); no hay datos de throughput del LLM.
- Existe un adaptador independiente de 73,5 MB para añadir audio a una instalación local del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Spike-Omni-V4.1-Flash | No disponible (~511 GB en disco) | 1M | Texto, visión, audio | Apache-2.0 | Merge de DeepSeek-V4.1-Flash abliterated + Qwen3-ASR-1.7B |
| DeepSeek-V4.1-Flash-1214-Abliterated | No disponible (510,3 GB) | 1M | Texto, visión | Apache-2.0 | Modelo base sin audio |
| Qwen3-ASR-1.7B | 1,7B | No disponible | Audio a texto | No disponible | Usado solo como codificador acústico (314M) |
| Qwen3-Omni | No disponible | No disponible | Texto, visión, audio | No disponible | Alternativa omni de la familia Qwen |

## Limitaciones y advertencias
- Modelo "abliterated" y uncensored: no aplica las salvaguardas habituales del modelo base, lo que supone un riesgo para despliegues en producción sin filtros adicionales.
- Riesgo de alucinación inherente al LLM base; no se documentan mitigaciones específicas.
- El rendimiento en audio solo se ha validado en ocho idiomas europeos; otros idiomas no están soportados oficialmente.
- El WER en alemán (4,55 %) es notablemente superior al de inglés (0,0 %), lo que sugiere variabilidad por idioma.
- El tamaño de 511 GB y la ausencia de documentación sobre cuantización GGUF o despliegue ligero limitan su uso fuera de infraestructura de centro de datos.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el estado "abliterated" puede implicar obligaciones de moderación adicionales según jurisdicción.
- El modelo se publicó el 17 de diciembre de 2026 con 0 descargas y 0 likes; no hay validación comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/Piecrust/Spike-Omni-V4.1-Flash
- Modelo base LLM: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Adaptador drop-in de audio: https://huggingface.co/Piecrust/Spike-Audio-Adapter-V4.1-Flash
- Colección Spike Omni & Audio: https://huggingface.co/collections/Piecrust/spike-omni-and-audio-6b22b08654927132396d5678
- Modelo de audio base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
