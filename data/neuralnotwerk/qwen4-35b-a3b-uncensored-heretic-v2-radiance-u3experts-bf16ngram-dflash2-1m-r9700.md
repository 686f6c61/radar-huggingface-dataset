# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700 es una conversión cuantizada del modelo Qwen4-35B-A3B en su variante Uncensored Heretic-v2, publicada por NeuralNotwerk. El objetivo no es otro que permitir servir el contexto completo de 1.048.576 tokens en una única tarjeta AMD Radeon AI PRO R9700 de 32 GB (arquitectura RDNA4, gfx1201), algo que el build de 4 bits del mismo autor no consigue en una sola tarjeta. Para ello, todos los expertos enrutados (40 capas) se almacenan en formato trellis GPTQ de 3 bits (u3), mientras el resto del modelo permanece en el build de 4 bits.

El modelo base es un MoE de 35.000 millones de parámetros totales con unos 3.000 millones activos por token (de ahí la nomenclatura A3B), derivado de la familia Qwen4 y afinado para eliminar restricciones de contenido (uncensored, heretic). Sobre esa base se añaden dos componentes: una tabla n-gram (engram) en BF16 para decodificación especulativa basada en n-gramas, y un drafter DFlash2 de RadixArk para especulación. La torre de visión también se incluye y permanece cargada.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible llevar un MoE de 35B con contexto de un millón de tokens a hardware de consumo profesional de una sola tarjeta mediante cuantización agresiva selectiva; por otro, documenta con detalle el compromiso entre precisión y capacidad (KL medio de 0,0579 frente a BF16, acuerdo top-1 del 89,9 %) que ese recorte de 3 bits impone. El motor de inferencia es Radiance 2.5.0, no vLLM ni llama.cpp, lo que condiciona su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención + DeltaNet), con torre de visión y drafter especulativo DFlash2 |
| Parametros totales | 35B (aproximado, según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | ~3B por token (según nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (hasta 4 secuencias en una R9700) |
| Tipos de cuantizacion | Expertos enrutados en 3-bit trellis GPTQ (u3); tronco int8 (atención, DeltaNet, shared expert, lm_head); atención query-gate y entrada DeltaNet en 8-bit; tabla n-gram en BF16; torre de visión en BF16; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (formato propietario de Radiance); repo de 59,6 GB, archivo principal de 55,5 GiB |

## Arquitectura y entrenamiento

La arquitectura es un MoE con atención clásica combinada con capas DeltaNet (atención lineal con estado recurrente), más una torre de visión y un drafter DFlash2 para decodificación especulativa. Los expertos enrutados ocupan 11,44 GiB en VRAM una vez cargados, mientras que los pesos estáticos (tronco, torre de visión, drafter) suman 3,71 GiB. El KV cache en int8 cuesta 10,70 KiB por token, de modo que un millón de tokens requiere unos 10,7 GiB. Cada slot de secuencia reserva además unos 125 MiB de estado recurrente fijo para las capas DeltaNet.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card solo documenta el proceso de conversión y cuantización: expertos en 3 bits en todas las 40 capas, resto byte a byte idéntico al build de 4 bits. La innovación técnica destacable es la combinación de cuantización selectiva (solo los expertos bajan a 3 bits) con decodificación especulativa DFlash2 de ventana adaptativa (profundidad 7) y una tabla n-gram BF16 (engram) que acelera la generación en textos predecibles.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la model card menciona modo thinking on/off en la evaluación MMLU).
- Razonamiento matemático: GSM8K 5-shot con 86,4 % de precisión.
- Generación de código: HumanEval con 153/164 resueltos.
- Visión: la torre de visión permanece cargada y se validó con una petición de imagen (descripción correcta de una imagen de prueba roja/azul).
- Contexto largo extremo: recuperación exacta de un código aleatorio insertado al 40 % de un prompt de 1.040.155 tokens.
- Decodificación especulativa con DFlash2 y tabla n-gram BF16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no disponible; la model card no detalla idiomas.
- Modelo sin censura (uncensored): eliminación de restricciones de contenido respecto al base.

## Casos de uso

- Análisis de repositorios completos en una sola tarjeta: con 1.048.576 tokens de contexto, se puede cargar un proyecto entero (código, tests, documentación) en un único prompt y pedir refactorizaciones o auditorías sin trocear. El prefill a 1M tokens tarda unos 165 s a 6.309 tok/s, asumible para tareas por lotes.
- Recuperación de información en documentos largos: la prueba de recuperación de un código al 40 % de un millón de tokens demuestra utilidad para búsqueda needle-in-a-haystack sobre contratos, expedientes o corpus técnicos.
- Asistencia de código en producción: HumanEval de 153/164 y decode de 300-370 tok/s con DFlash2 lo hacen viable para autocompletado y generación de funciones en pipelines de CI/CD, siempre que se integre con Radiance y no con vLLM.
- Procesamiento de imágenes con contexto textual largo: la torre de visión permite combinar una imagen con un prompt de cientos de miles de tokens (por ejemplo, un manual técnico ilustrado) en la misma sesión.
- Servicio multi-sesión en una sola GPU: con 4 slots que comparten el pool de ~1,13M tokens, se pueden atender una sesión larga y hasta tres cortas en paralelo, con 422-448 tok/s agregados en 4 streams.
- Evaluación de modelos sin censura: útil para investigadores que necesitan medir comportamiento del modelo sin filtros de contenido en tareas de red teaming o análisis de sesgos, con la advertencia de que la licencia Apache 2.0 no exime de responsabilidad sobre el uso.
- Despliegue en hardware AMD RDNA4: caso de uso específico para entornos con Radeon AI PRO R9700 donde no hay GPUs NVIDIA disponibles; el build está optimizado para ROCm y gfx1201.

## Benchmarks y rendimiento

| Benchmark | Este build (3-bit) | Build 4-bit (referencia) |
|---|---|---|
| MMLU (14.042, thinking off) | 74,08 % (75,3 % de respondidas) | 75,90 % (76,2 % de respondidas) |
| GSM8K 5-shot, 250 | 86,4 / 88,0 | 85,6 / 87,6 |
| HumanEval | 153/164 | 151-154/164 |
| KL medio vs BF16 (138.688 posiciones) | 0,0579 | 0,0318 |
| Acuerdo top-1 con BF16 | 89,9 % | 92,6 % |

Rendimiento de inferencia en una R9700 con contexto 1M y 4 secuencias (una petición a la vez, 1.024 tokens de salida):

| Tokens de prompt | Prefill tok/s | Decode tok/s (DFlash2) | Decode tok/s (sin especulación) |
|---:|---:|---:|---:|
| 868 | 9.100-9.300 | 354-368 | 136,3 |
| 5.306 | 9.400 | 305-317 | 133,0 |
| 51.525 | 8.890-8.910 | 267-311 | 130,6 |
| 230.870 | 8.530 | 302 | no disponible |
| 1.040.155 | 6.309 (165 s al primer token) | 99 | no disponible |

En 4 streams paralelos (10k de entrada, 2.048 de salida cada uno): 422-448 tok/s agregados con DFlash2 (163-186 por stream) y 282-286 tok/s sin especulación (88-96 por stream). En TP2 (dos tarjetas, 16 streams, contexto 1M): 1.660 tok/s agregados sostenidos, 104 tok/s por stream.

## Requisitos de hardware

- VRAM estimada: 27,10 GiB reclamables en una R9700 de 32 GB tras driver, colas y 768 MiB de headroom. Pesos estáticos 3,71 GiB + expertos 11,44 GiB + arena de activación 2,77 GiB + KV cache 12,02 GiB para 4 slots a 1M.
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB, RDNA4, gfx1201) para el modo de una tarjeta a 1M de contexto. Para TP2 se recomienda el build de 4 bits, que también alcanza 1M y es más preciso.
- Cabe en GPU de consumo: sí, en una R9700 de 32 GB; no se documenta compatibilidad con GPUs NVIDIA ni con otras AMD.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 o superior (repositorio en Codeberg, `stilldeadcode/radiance`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.rad` propietario.
- Latencia y throughput: prefill de 6.309 a 9.400 tok/s según longitud; decode de 99 tok/s a 1M de contexto y 354-368 tok/s con prompts cortos usando DFlash2; 136 tok/s sin especulación en prompts cortos. El tiempo al primer token a 1M de contexto es de 165 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (3-bit, R9700) | 35B totales / ~3B activos | 1.048.576 | 74,08 % | Apache 2.0 | Hugging Face, formato `.rad` |
| NeuralNotwerk 4-bit (IQ4R-V4) | 35B totales / ~3B activos | ~786.000 en una tarjeta; 1M en TP2 | 75,90 % | Apache 2.0 | Hugging Face, formato `.rad` |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 (base) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base del drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otras familias (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión medible: KL medio de 0,0579 frente a BF16 y acuerdo top-1 del 89,9 %, peor que el build de 4 bits (0,0318 y 92,6 %). Para tareas sensibles a la fidelidad, usar el build de 4 bits en TP2.
- Dependencia total de Radiance: el formato `.rad` no es compatible con el ecosistema estándar (vLLM, llama.cpp, TGI). Migrar o integrar requiere adaptar el stack.
- Contexto de 1M limitado a 4 secuencias concurrentes en una tarjeta; con 16 slots el motor se queda corto de VRAM por 0,79 GiB. Para más paralelismo hay que bajar `max-model-len` a 524.288 o usar dos tarjetas.
- Modelo uncensored: eliminación deliberada de restricciones de contenido, con el consiguiente riesgo de generar material dañino, sesgado o inexacto. La licencia Apache 2.0 no transfiere responsabilidad al autor.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad ni de calibración; los benchmarks disponibles (MMLU, GSM8K, HumanEval) no miden alucinación.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni calidad por idioma.
- Throughput de decode muy dependiente de la previsibilidad del texto cuando se usa DFlash2 (99 tok/s a 1M frente a 492 tok/s en texto repetitivo); las cifras varían entre ejecuciones.
- Sin datos de entrenamiento ni de alineación del modelo base: se desconoce la composición del dataset, el uso de RLHF/DPO y los sesgos heredados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build de 4 bits del mismo autor: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Paper referenciado (arXiv:2604.18556): no disponible como enlace directo en la información proporcionada
- Paper referenciado (arXiv:2605.00649): no disponible como enlace directo en la información proporcionada
