# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700 es una conversión cuantizada del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos) publicado por NeuralNotwerk en formato Radiance, un motor de inferencia orientado a GPUs AMD RDNA4. El modelo parte de la variante sin censura "Heretic-v2" de OS-Software y añade el drafter especulativo DFlash2 de RadixArk, con el objetivo de servir una ventana de contexto de 1.048.576 tokens en una única tarjeta de 32 GB (AMD Radeon AI PRO R9700, gfx1201) manteniendo cargados el tower de visión y el drafter.

La innovación principal es la cuantización de todos los expertos enrutados en 3 bits con formato trellis GPTQ, que reduce la huella de los expertos a 11,44 GiB en VRAM frente a los 15,21 GiB del build de 4 bits. El resto de componentes (tronco int8, tabla n-gram en BF16, tower de visión y drafter) se mantiene idéntico al build de 4 bits. El resultado es un modelo de 35B-A3B con capacidad multimodal y contexto de 1M tokens ejecutable en un solo acelerador de consumo profesional.

La relevancia actual radica en que demuestra que es posible combinar contexto extremo, razonamiento MoE y visión en hardware AMD de gama única, algo inusual en el ecosistema dominado por CUDA. La contrapartida es una pérdida de precisión medible (MMLU 74,08 % frente a 75,90 % del build de 4 bits) que solo compensa cuando la restricción es una sola tarjeta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas DeltaNet (atención lineal) y atención estándar; cuantización trellis GPTQ en expertos |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (1M) en una R9700 con 4 secuencias; ~786.000 en el build de 4 bits |
| Tipos de cuantización | Expertos enrutados en 3 bits trellis (u3, 40 capas); tronco int8 (atención, DeltaNet, experto compartido, lm_head); query-gate y entrada DeltaNet en 8 bits; tabla n-gram (engram) en BF16; tower de visión en BF16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (Radiance 2.5.0+); repositorio de 59,6 GB; fichero principal de 55,5 GiB |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parámetros totales con 3B activos por token, construido sobre Qwen4 y adaptado en dos pasos: primero la variante "Uncensored-Heretic-v2" de OS-Software (que elimina los mecanismos de rechazo del modelo base) y después la cuantización trellis de NeuralNotwerk. La arquitectura combina capas de atención estándar con capas DeltaNet (atención lineal recurrente), lo que explica que la KV cache ocupe solo 10,70 KiB por token en int8 y que el estado recurrente fijo reserve unos 125 MiB por slot de secuencia. Los 40 expertos enrutados por capa se almacenan en 3 bits trellis GPTQ, mientras que el tronco (atención, DeltaNet, experto compartido y lm_head) permanece en int8 y la tabla n-gram (engram) en BF16.

El entrenamiento original del modelo base no está documentado en la información disponible (no se especifican número de tokens, composición del dataset ni si hubo RLHF/DPO). Sí se documenta la innovación de inferencia: decodificación especulativa con el drafter DFlash2 de RadixArk (ventana adaptativa, profundidad 7), que multiplica el throughput de decodificación entre 2 y 2,5 veces respecto a la inferencia sin especulación (por ejemplo, 354-368 tok/s frente a 136,3 tok/s con prompts cortos). El build incluye además un tower de visión en BF16 que permite peticiones multimodales en la misma tarjeta.

## Capacidades

- Generación de texto y razonamiento en modo MoE con 3B parámetros activos por token.
- Capacidad multimodal de visión: el tower de visión en BF16 se carga junto al modelo y responde a peticiones de imagen (la model card documenta una descripción correcta de una imagen de prueba rojo/azul).
- Recuperación de información en contexto extremo: con 1.040.155 tokens de prompt, el modelo recuperó exactamente un código aleatorio insertado al 40 % del prompt como primera línea de su respuesta.
- Decodificación especulativa mediante drafter DFlash2 con ventana adaptativa, que acelera la generación cuando el texto es predecible.
- Soporte de múltiples secuencias concurrentes: 4 secuencias en una tarjeta a 1M de contexto, 16 secuencias a 524.288 tokens, 16 secuencias en configuración TP2 de dos tarjetas.
- Modo "thinking" desactivable: los benchmarks MMLU se reportan con thinking off.
- Tool calling / function calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de repositorios y bases de código completas: con 1.048.576 tokens de contexto, el modelo puede ingerir un repositorio entero o una colección de documentos técnicos y responder preguntas sobre ellos sin fragmentación. La prueba documentada de recuperación de un código aleatorio a 1M tokens respalda este uso.
- Asistente de documentación técnica de largo alcance: sesiones de 1M tokens permiten mantener el historial completo de una conversación técnica o un manual extenso, con 4 slots que comparten un pool de ~1,13M tokens (una sesión larga más tres cortas).
- Procesamiento de imágenes con contexto largo: el tower de visión permite analizar capturas de pantalla, diagramas o documentos escaneados junto a texto extenso en la misma petición.
- Servicio de inferencia en hardware AMD de gama única: el modelo está optimizado para ROCm y RDNA4 (gfx1201), lo que lo hace adecuado para despliegues donde no hay GPUs NVIDIA disponibles.
- Generación especulativa en producción: el drafter DFlash2 integrado ofrece 300-370 tok/s de decodificación con prompts cortos y 422-448 tok/s agregados con 4 streams paralelos, útil para aplicaciones interactivas.
- Evaluación de modelos sin censura en investigación: la variante "Heretic" elimina los rechazos del modelo base, lo que permite estudiar comportamientos en dominios sensibles bajo licencia Apache 2.0.
- Batch de resúmenes y extracción de información sobre corpus largos: con 16 secuencias en TP2 y ~4.890 tokens de entrada por stream, el modelo sostiene 1.660 tok/s agregados, adecuado para pipelines de procesamiento documental.

## Benchmarks y rendimiento

| Benchmark | Este build (3-bit experts) | Build de 4 bits (IQ4R-V4) |
|---|---|---|
| MMLU (14.042, thinking off) | 74,08 % (75,3 % de respondidas) | 75,90 % (76,2 % de respondidas) |
| GSM8K 5-shot (250) | 86,4 / 88,0 | 85,6 / 87,6 |
| HumanEval | 153/164 | 151-154/164 |
| KL medio vs BF16 (138.688 posiciones) | 0,0579 | 0,0318 |
| Acuerdo top-1 con BF16 | 89,9 % | 92,6 % |

Rendimiento de inferencia en una R9700 con contexto de 1M y 4 secuencias (1.024 tokens de salida):

| Tokens de prompt | Prefill (tok/s) | Decode con DFlash2 (tok/s) | Decode sin especulación (tok/s) |
|---:|---:|---:|---:|
| 868 | 9.100-9.300 | 354-368 | 136,3 |
| 5.306 | 9.400 | 305-317 | 133,0 |
| 51.525 | 8.890-8.910 | 267-311 | 130,6 |
| 230.870 | 8.530 | 302 | no disponible |
| 1.040.155 | 6.309 (165 s hasta el primer token) | 99 | no disponible |

Con 4 streams paralelos (10k de entrada, 2.048 de salida cada uno): 422-448 tok/s agregados con DFlash2 (163-186 tok/s por stream) y 282-286 tok/s sin especulación. En TP2 con 16 streams a 1M: 1.660 tok/s agregados (104 tok/s por stream), prácticamente idéntico al build de 4 bits (1.657 tok/s).

## Requisitos de hardware

- VRAM estimada: 55,5 GiB de fichero de pesos; en una R9700 de 32 GB, tras driver, colas y 768 MiB de margen, quedan ~27,10 GiB reclamables. Pesos estáticos (tronco, tower de visión, drafter): 3,71 GiB. Arena de activación: 2,77 GiB con 16 slots. Expertos enrutados residentes: 11,44 GiB. KV cache a 1M: 12,74 GiB para una secuencia (10,70 KiB/token en int8).
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, gfx1201, RDNA4) para el modo de una tarjeta; dos R9700 en TP2 para 16 secuencias a 1M.
- Cabe en GPU de consumo: sí, en la R9700 de 32 GB; no se documentan otros modelos de consumo.
- Opciones de despliegue: Radiance 2.5.0+ (motor `stilldeadcode/radiance`), con ROCm. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: prefill de 6.309 a 9.400 tok/s según longitud del prompt; 165 s hasta el primer token con 1.040.155 tokens de prompt; decode de 99 a 368 tok/s con DFlash2; 422-448 tok/s agregados con 4 streams; 1.660 tok/s agregados en TP2 con 16 streams.
- Restricción de slots: con `max-model-len: 1048576` el motor no arranca con 16 secuencias (se queda sin memoria por 0,79 GiB); hay que usar 4 secuencias o bajar `max-model-len` a 524.288.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Este build (3-bit experts, R9700) | 35B totales / 3B activos | 1.048.576 en 1 tarjeta | Apache 2.0 | Hugging Face, formato `.rad` | MMLU 74,08 %; GSM8K 86,4; HumanEval 153/164 |
| Build de 4 bits (IQ4R-V4, R9700) | 35B / 3B | ~786.000 en 1 tarjeta; 1M en TP2 | Apache 2.0 | Hugging Face, formato `.rad` | MMLU 75,90 %; GSM8K 85,6; HumanEval 151-154/164 |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 (base, OS-Software) | 35B / 3B | No disponible | Apache 2.0 | Hugging Face | No disponible |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B / 3B | No disponible | No disponible | Hugging Face | No disponible |

La comparativa directa más relevante es con el build de 4 bits del mismo autor: el de 3 bits sacrifica ~1,8 puntos de MMLU y ~2,7 puntos de acuerdo top-1 con BF16 a cambio de ampliar el contexto máximo en una tarjeta de ~786.000 a 1.048.576 tokens. En TP2 ambos rinden igual y el de 4 bits es más preciso, por lo que la model card recomienda el de 4 bits cuando hay dos tarjetas.

## Limitaciones y advertencias

- Pérdida de precisión por cuantización: KL medio de 0,0579 frente a BF16 (casi el doble que el build de 4 bits) y 89,9 % de acuerdo top-1; puede degradar tareas sensibles a matices.
- Modelo "uncensored": la variante Heretic elimina los rechazos del modelo base, lo que implica ausencia de salvaguardas de contenido y riesgo de generar material inapropiado o dañino sin filtros.
- Riesgo de alucinación: no se documentan tasas de alucinación; el contexto de 1M no elimina el riesgo y la cuantización de expertos puede aumentarlo.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni calidad por idioma.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el modelo base "Uncensored-Heretic-v2" y el drafter DFlash2 tienen condiciones propias no detalladas en la información disponible; conviene verificar antes de producción.
- Dependencia de hardware: el formato `.rad` y el motor Radiance solo funcionan en ROCm/RDNA4; no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- Límite de concurrencia: a 1M de contexto solo caben 4 secuencias en una tarjeta; 16 secuencias requieren bajar a 524.288 tokens o usar dos tarjetas.
- Latencia en prompts muy largos: 165 s hasta el primer token con 1.040.155 tokens de entrada, inviable para aplicaciones interactivas con prompts de ese tamaño.
- Rendimiento del drafter variable: la model card advierte que el decode con DFlash2 depende de la predecibilidad del texto y varía entre ejecuciones (por ejemplo, 492 tok/s en texto repetitivo frente a 99 tok/s a 1M).
- Sin datos de benchmarks de tool calling, agentes ni visión cuantitativos: solo se documenta cualitativamente una petición de visión correcta.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700
- Modelo base (Heretic-v2): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build de 4 bits del mismo autor: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Papers citados en los tags: arxiv:2604.18556, arxiv:2605.00649 (no se dispone de título ni contenido en la información proporcionada)
