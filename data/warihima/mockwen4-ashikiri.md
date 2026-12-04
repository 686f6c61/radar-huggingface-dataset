# WariHima/Mockwen4-ashikiri

## Resumen

Mockwen4-ashikiri (足切) es un modelo de investigación publicado por el usuario WariHima en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de un experimento de arquitectura que combina módulos de memoria y mecanismos de atención de distintos modelos open source para construir un "mock" (prototipo funcional) orientado a anticipar las características que el autor espera ver en una futura generación de modelos Qwen. El repositorio incluye tanto el modelo resultante como definiciones de clases de variantes descartadas.

El modelo efectivo del repositorio es una variante multimodal (VL) construida sobre openbmb/MiniCPM-V-4.7-1B, al que se le aplica una conversión a arquitectura MoE (mezcla de expertos) manteniendo el FFN original como shared expert y añadiendo dos expertos nuevos, junto con módulos adicionales: looped transformer, ngram embedding / engram memory, mobius, casual encoder-decoder (ced) y memT. El tamaño del repositorio es de 3,7 GB y los pesos están en formato safetensors.

La relevancia del proyecto es fundamentalmente metodológica: documenta un intento de añadir módulos de memoria y capacidades MoE a un modelo denso pequeño (1B) sin reentrenar desde cero, con resultados de evaluación que indican que las mejoras no se traducen en ganancias medibles en la tarea ELYZA. Es, por tanto, un artefacto de experimentación más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (conversión de MiniCPM-V-4.7-1B) con looped transformer, ngram embedding / engram memory, mobius, casual encoder-decoder y memT |
| Parámetros totales | no disponible (modelo base de 1B; el repo ocupa 3,7 GB) |
| Parámetros activos | no disponible (MoE con shared expert congelado + 2 expertos añadidos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (evaluado en japonés con ELYZA) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-V-4.7-1B y se convierte a MoE preservando el FFN original como shared expert (congelado durante el entrenamiento) y añadiendo dos expertos nuevos con router. Sobre esa base se incorporan varios módulos: un looped transformer inspirado en SenseNova-Loop-9B (aunque en esta evaluación el número de loops es 1, ya que no se realizó adaptación de loop), ngram embedding / engram memory inspirado en Qwen3.8-Flash-Next, mobius de Intern-S2-Mobius, casual encoder-decoder de DeepSeek-V4.1-Flash-1017 y memT de MemTensor/MemT-1.0-Nano. El autor indica que el módulo memT fue escrito por IA a partir de un paper.

El entrenamiento se realizó de forma simplificada: un checkpoint "know" entrenado sobre OmniAICreator/Japanese-Wikipedia-202506 y un checkpoint "sft" entrenado sobre el split self_chat_qwen3.nanochat_sft.chat_filtered.jsonl de tohoku-nlp/nanochat-jp-sft. El autor señala que los learning rates de router, expert, mhc, mobius, ced y ple se fijaron bajos para facilitar la incorporación posterior, y que router/expert/mhc se entrenaron por separado de mobius/ced/ple. No se documentan número de tokens, composición completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y conversación multimodal, heredadas del modelo base MiniCPM-V-4.7-1B.
- Conversión a MoE con expertos añadidos sobre un shared expert congelado.
- Módulo de memoria tipo engram (ngram embedding / ple) pensado para especialización de dominio (el autor menciona, por ejemplo, textos clásicos).
- Módulo mobius orientado a memoria.
- Casual encoder-decoder y mhc como componentes auxiliares de estabilidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (evaluación únicamente en japonés).
- Modo thinking: no disponible.

## Casos de uso

- Investigación sobre conversión de modelos densos a MoE: el repositorio sirve como referencia práctica de cómo añadir expertos a un FFN existente sin reentrenar desde cero, útil para grupos que experimenten con arquitecturas MoE de bajo coste.
- Estudio de módulos de memoria (engram / ngram embedding): permite analizar empíricamente el comportamiento de un módulo de memoria de tipo lookup con norm estática sobre un modelo de 1B, tal como documenta el autor.
- Reproducción de experimentos de arquitectura híbrida: los módulos looped transformer, mobius y ced pueden evaluarse de forma aislada para medir su impacto en estabilidad y calidad.
- Evaluación comparativa en japonés: el autor publica resultados en la tarea ELYZA, lo que permite usar el modelo como punto de comparación en benchmarks japoneses de modelos pequeños.
- Docencia y divulgación: el repositorio incluye definiciones de clases de variantes no usadas (Dense VL y MoE A), lo que lo convierte en material didáctico sobre diseño de arquitecturas LLM.
- Prototipado de especialización de dominio mediante engram-ple: el autor sugiere que el módulo de memoria puede usarse como alternativa ligera a LoRA-SFT para dirigir el modelo hacia dominios concretos.

## Benchmarks y rendimiento

El autor evalúa con la tarea ELYZA (100 muestras, puntuación de juez de 1 a 5) usando strata inkling-2-mini-sq-10 como juez. Los resultados son:

| Configuración | n | Media (1-5) | Distribución 1/2/3/4/5 |
|---|---|---|---|
| base | 100 | 2,19 | 37 / 29 / 20 / 6 / 8 |
| base + model1 (know) | 100 | 2,19 | 40 / 26 / 19 / 5 / 10 |
| base + model2 (sft) | 100 | 2,17 | 39 / 24 / 25 / 5 / 7 |
| base + model1 + model2 | 100 | 2,12 | 40 / 29 / 18 / 5 / 8 |

Conclusiones del autor: el modelo SFT se degrada ligeramente; el módulo engram, atenuado con norm fija, no cambia los resultados; la combinación SFT + engram degrada de forma apreciable; mhc, mobius y ced no tienen impacto significativo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 3,7 GB en safetensors, por lo que en fp16 el modelo base de 1B requeriría del orden de 2-3 GB más los módulos adicionales.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3060/4060/4090.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo base (1B) y el peso del repo (3,7 GB), aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible. Al ser una arquitectura modificada con módulos personalizados, es probable que requiera código específico del repositorio y no funcione directamente en vLLM, llama.cpp u Ollama sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mockwen4-ashikiri | ~1B (base) + módulos | no disponible | MoE experimental con memoria | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM-V-4.7-1B | 1B | no disponible | Multimodal denso | no disponible en la información | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | Denso | no disponible en la información | Hugging Face |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | Denso (base del prototipo MoE A) | no disponible en la información | Hugging Face |

La comparación directa de rendimiento no es posible porque los benchmarks publicados del modelo se limitan a ELYZA y no se aportan resultados de los modelos de referencia en la misma evaluación.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo describe explícitamente como un "mock" experimental, no como un modelo listo para producción.
- Rendimiento plano o degradado: en ELYZA, las variantes entrenadas no superan al modelo base (2,19 frente a 2,12-2,19), y la combinación SFT + engram empeora el resultado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 1B, la tasa de alucinación esperable es alta.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: la única evaluación publicada es en japonés; no hay datos sobre otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los módulos de los que deriva pueden tener condiciones propias que el autor no detalla.
- Arquitectura no estándar: los módulos personalizados (engram, mobius, ced, memT) probablemente impiden el uso con toolchains estándar sin código adaptado.
- La model card incluye una sección final de opinión personal del autor ajena al contenido técnico, que no debe interpretarse como información sobre el modelo.
- El módulo engram, según el propio autor, es propenso a sobreajuste y a filtrar datos de benchmark, por lo que sus resultados deben auditarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WariHima/Mockwen4-ashikiri
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Referencia Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- SenseNova-Loop-9B: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- MemT-1.0-Nano: https://huggingface.co/MemTensor/MemT-1.0-Nano
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Intern-S2-Mobius: https://huggingface.co/internlm/Intern-S2-Mobius
