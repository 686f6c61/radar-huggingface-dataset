# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.53bpw-hb5-ng8

## Resumen

Qwen4-35B-A3B-AntiOverthink-Preview (EXL3, 3.53 bpw) es una cuantización en formato ExLlamaV3 del modelo TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16, publicada por TeamUNLa (Comunidad de Sistemas de la Universidad Nacional de Lanús). El modelo base es un ajuste fino sobre una variante de Qwen4 con arquitectura MoE cuyo objetivo es reducir drásticamente el exceso de razonamiento (overthinking) de la familia Qwen4, es decir, acortar los bloques de pensamiento innecesariamente largos para entregar respuestas equivalentes con menos cómputo.

La variante cuantizada emplea una asignación no uniforme de bits por tensor para preservar la capacidad de razonamiento con una huella muy reducida: 3,53 bits por peso y un tamaño de descarga de 38,8 GB, con un mínimo recomendado de 8 GB de VRAM usando offloading de capas y expertos a RAM. Incluye además una caché de embeddings n-gram de 20 000 millones de parámetros que puede leerse desde disco en tiempo de inferencia, siempre que resida en una SSD.

Es relevante ahora porque demuestra una estrategia práctica para desplegar modelos MoE de razonamiento de gran tamaño en hardware doméstico, combinando un ajuste específico anti-overthinking con una cuantización agresiva optimizada para velocidad de ejecución, y porque está pensada para integrarse como agente en entornos de desarrollo mediante TabbyAPI con API compatible con OpenAI. Se trata de una versión preliminar (preview); la versión final v1.0 está anunciada con mejoras en ajuste, plantilla de chat, cabezas MTP y un modelo borrador DFlash dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia qwen4_moe; incluye 20B parámetros de embeddings n-gram y 2B MTP |
| Parametros totales | 35B (MoE) + 20B de embeddings n-gram + 2B MTP (recuento del autor, no verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,53 bpw (receta hb5-ng8, asignación no uniforme de bits por tensor); el modelo base está en BF16 |
| Idiomas soportados | es, en (según la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con unos 35 000 millones de parámetros totales, de los cuales aproximadamente 3000 millones se activan por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. A los parámetros del transformer se suman 20 000 millones de parámetros correspondientes a una caché de embeddings n-gram, que el autor indica que puede transmitirse desde disco durante la inferencia, y 2 000 millones de parámetros en cabezas MTP (multi-token prediction), lo que permite técnicas de decodificación especulativa. La model card menciona además un modelo borrador DFlash previsto para la versión v1.0.

El ajuste fino anti-overthinking parte de un trabajo previo de harness-hub (Qwen4-35B-A3B-opencode-adapted-xhigh-preview) y se orienta a acortar los bloques de razonamiento (etiquetas think) del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La cuantización EXL3 se realizó con ExLlamaV3 aplicando una asignación de bits no uniforme por tensor, diseñada para conservar calidad de razonamiento con una huella de 3,53 bpw.

## Capacidades

- Generación de texto y conversación multilingüe en español e inglés (según tags y model card).
- Razonamiento con bloques de pensamiento (etiquetas think), rediseñados en este ajuste para ser más concisos y evitar divagaciones extensas.
- Uso previsto como agente en entornos de desarrollo: la model card recomienda TabbyAPI como servidor local compatible con la API de OpenAI, orientado a agentes en VS Code y otros IDE.
- Decodificación asistida mediante cabezas MTP (multi-token prediction), con la promesa de un borrador DFlash en la versión v1.0.
- Capacidad de alojar una caché de embeddings n-gram de 20B parámetros con lectura desde SSD en tiempo de ejecución.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación en IDE: el modelo puede servir como agente local vía TabbyAPI con API compatible con OpenAI, integrándose en VS Code y otros editores para autocompletado y tareas agénticas, gracias a sus ~3B parámetros activos por token que reducen la latencia frente a un modelo denso de 35B.
- Generación de respuestas en producción con modelos de razonamiento: el ajuste anti-overthinking reduce el tiempo dedicado a bloques de pensamiento innecesariamente largos, útil en pipelines de atención al cliente o resúmenes donde el coste de latencia importa más que la profundidad de razonamiento.
- Despliegue en hardware doméstico con offloading: con 8 GB de VRAM mínimos y 32 GB de memoria total (VRAM + RAM), el modelo permite ejecutar inferencias de un MoE de 35B en una RTX 3090 o similar repartiendo expertos y capas, con la caché de embeddings n-gram en SSD.
- Investigación en reducción de sobre-razonamiento: la model card documenta la receta de ajuste y la estrategia de cuantización, útil para reproducir experimentos de compresión del pensamiento en modelos MoE con etiquetas think.
- Evaluación de técnicas de cuantización EXL3: la variante a 3,53 bpw con asignación no uniforme de bits sirve como referencia para comparar la pérdida de calidad frente al modelo base BF16 de 38,9 GB de repositorio.
- Prototipado local de agentes conversacionales en español e inglés: el soporte de ambos idiomas y la compatibilidad con la API de OpenAI permiten sustituir llamadas a servicios en la nube en pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas tipo MMLU, HumanEval o GSM8K para este ajuste ni para el modelo base BF16; la única indicación de rendimiento es cualitativa: el autor afirma que el resultado equality o melhor que modelos comparables con menos tiempo de proceso.

## Requisitos de hardware

- VRAM mínima recomendada: 8 GB, repartiendo capas y expertos entre VRAM y RAM.
- Memoria total recomendada (VRAM + RAM): ~32 GB.
- Tamaño de descarga: 38,8 GB (el repositorio ocupa 38,9 GB).
- Caché de embeddings n-gram de 20B parámetros: debe residir en una SSD; los discos mecánicos no tienen latencia suficiente para búsquedas aleatorias en tiempo real.
- GPUs: cualquier GeForce GTX 10 o posterior con VRAM suficiente para CUDA; para ROCm, RX 7000 o posterior (RX 6800 y superiores de la serie 6000 deberían funcionar, no probadas). GPUs Intel no soportadas.
- Opciones de despliegue: ExLlamaV3 / TabbyAPI (solo APIs CUDA y ROCm). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ajuste anti-overthinking se presenta como una mejora de velocidad frente al modelo base, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.53bpw-hb5-ng8 | 35B totales + 20B n-gram + 2B MTP, ~3B activos | no disponible | no disponible | Apache 2.0 | EXL3 (safetensors) |
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | 35B totales + 20B n-gram + 2B MTP, ~3B activos | no disponible | no disponible | no disponible | BF16 (safetensors) |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base BF16 es la principal referencia directa: mismo número de parámetros pero sin cuantización, con mayor calidad potencial a cambio de más memoria. La variante de harness-hub es el punto de partida del ajuste anti-overthinking, pero no se dispone de sus especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Versión preliminar (preview): la model card advierte que la versión final v1.0 traerá mejoras en ajuste, plantilla de chat, cabezas MTP y un borrador DFlash dedicado; el comportamiento actual puede cambiar.
- Recuento de parámetros no verificado por el autor según la nota de Hugging Face; no se debe inferir el tamaño de los pesos ni la VRAM a partir de ese dato.
- Riesgo de alucinación: no evaluado ni documentado en la model card.
- Sesgos conocidos: no disponibles.
- Idiomas: soporte declarado solo para español e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto: no disponible.
- Dependencia de SSD para la caché n-gram: si la caché debe leerse desde disco, el rendimiento depende de la latencia de la unidad; HDD no es viable.
- Compatibilidad: el formato EXL3 requiere ExLlamaV3 y TabbyAPI, con soporte exclusivo CUDA y ROCm; las GPUs Intel no están soportadas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial en principio, pero no hay confirmación sobre las obligaciones de atribución derivadas de los trabajos previos (harness-hub) ni sobre la licencia del modelo base BF16.
- Muestreo recomendado por el autor: temperature 0.75, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.6; usar otros parámetros puede empeorar la calidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.53bpw-hb5-ng8
- Modelo base BF16: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Índice de modelos LLMs-UNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- Trabajo previo de harness-hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
- TabbyAPI (repositorio): https://github.com/theroyallab/tabbyAPI
