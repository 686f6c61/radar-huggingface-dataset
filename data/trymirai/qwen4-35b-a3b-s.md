# trymirai/Qwen4-35B-A3B-S

## Resumen

Qwen4-35B-A3B-S es una cuantización de alta compresión del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por trymirai (Mirai Labs). El objetivo es reducir drásticamente el espacio en GPU necesario para servir un modelo de gran tamaño: según la model card, los pesos que generan tokens ocupan 11,8 GB en GPU (2,70 bits por peso) frente a los 69 GB del modelo original en BF16. El checkpoint forma parte de la línea "Mirai Small" de cuantizaciones agresivas orientadas a inferencia local y en servidores con VRAM limitada.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parámetros nominales y 3B activos por token, aunque el dato real de safetensors del repositorio cuantizado reporta 1.770.325.923 parámetros almacenados, lo que refleja la compresión extrema y la separación de la tabla de embeddings n-gram en RAM del host. La cuantización se ha preparado con QTIP (trellis-coded quantization), rotaciones de Hadamard aleatorias para mitigar valores atípicos y destilación consciente de cuantización, con asignación de bits por experto guiada por la divergencia KL medida en el modelo completo.

La relevancia actual radica en que permite desplegar un modelo de la familia Qwen4 en GPUs profesionales (probado en B200 y B300) con vLLM 0.34.0 y el plugin `qwen4_s`, manteniendo una calidad cercana al BF16: KL de 0,108 y 90,5% de acuerdo top-1 en 20 conversaciones de evaluación. Es una opción interesante para quien necesite el rendimiento de un MoE grande con un presupuesto de memoria muy ajustado, a costa de depender de un stack de inferencia específico y de la memoria del host para la tabla de embeddings.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen4-35B-A3B; cuantización QTIP con trellis-coded quantization |
| Parámetros totales | 35B nominales (modelo base); 1.770.325.923 parámetros almacenados en safetensors del checkpoint cuantizado |
| Parámetros activos | 3B (modelo base, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos generadores de tokens a 2,70 bits/peso (11,8 GB); tabla de embeddings n-gram a 4 bits por fila (10,6 GB, en RAM del host); token embedding en BF16 (1,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con plugin vLLM `qwen4_s` (wheel `qwen4_s-0.1.0-py3-none-any.whl`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts de 35B parámetros totales y 3B activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de 3B. La model card del checkpoint cuantizado no detalla la composición del dataset de entrenamiento original ni el número de tokens, y remite a la model card del modelo base para esos datos. Tampoco se especifica si el modelo original empleó RLHF o DPO.

La innovación técnica del checkpoint reside en el proceso de cuantización: se aplica QTIP (trellis-coded quantization) con asignación de bits por experto basada en la KL medida dentro del modelo completo cuantizado, rotaciones de Hadamard aleatorias para reducir valores atípicos en los pesos, y una tabla de embeddings n-gram almacenada como filas enteras de 4 bits que se mantiene en memoria del host (pinned host memory) y se lee mediante `cpu_offload`. El checkpoint se preparó con cuantización post-entrenamiento seguida de destilación consciente de cuantización. El encoder de visión no está incluido en esta versión.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento y matemáticas: el modelo base está orientado a tareas de razonamiento; el parser de razonamiento se activa con `--reasoning-parser qwen3` en vLLM.
- Generación de código: capacidad heredada del modelo base, aunque la cuantización agresiva puede degradar tareas de código de alta precisión.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card del checkpoint; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: el uso de `--reasoning-parser qwen3` sugiere soporte de etiquetas think en el modelo base.
- Visión: no incluida en este checkpoint (el encoder de visión está excluido).

## Casos de uso

- Despliegue en GPUs con VRAM limitada: el checkpoint ocupa 13,3 GiB de memoria GPU antes del KV cache, lo que permite servir un MoE de 35B en GPUs profesionales de una sola unidad donde el BF16 (69 GB) no cabría. Adecuado para entornos con B200 o B300 y presupuesto de memoria ajustado.
- Inferencia local en estaciones de trabajo con mucha RAM: la tabla de embeddings n-gram (10,6 GB) reside en RAM del host, por lo que un equipo con suficiente memoria del sistema y una GPU de gama alta puede ejecutar el modelo con vLLM y `cpu_offload`.
- Servicio de chat conversacional: el modelo está etiquetado como text-generation y conversational, y su evaluación con 20 conversaciones frente al BF16 (90,5% de acuerdo top-1) lo hace apto para asistentes conversacionales donde se tolera una ligera pérdida de fidelidad.
- Razonamiento y resolución de problemas: gracias al parser de razonamiento qwen3 y a las capacidades del modelo base, puede emplearse en pipelines de razonamiento multi-paso con coste de memoria reducido.
- Prototipado e investigación: útil para investigadores que quieran experimentar con Qwen4-35B-A3B en hardware asequible sin renunciar a la arquitectura MoE completa.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia práctica de QTIP con asignación de bits por experto y destilación consciente de cuantización, útil para comparar metodologías de compresión.
- Backend de generación de texto en producción con vLLM: integrable en servicios que ya usan vLLM 0.34.0 mediante el plugin `qwen4_s`, con la ventaja de un footprint de GPU muy inferior al BF16.

## Benchmarks y rendimiento

La model card solo reporta métricas de fidelidad de la cuantización frente al modelo BF16, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Valor |
|---|---|
| Divergencia KL (vs BF16, 20 conversaciones romakl) | 0,108 |
| Acuerdo top-1 (vs BF16) | 90,5% |
| Bits por peso (pesos generadores de tokens) | 2,70 |
| Memoria GPU antes de KV cache | 13,3 GiB |
| Pesos generadores de tokens | 11,8 GB |
| Tabla de embeddings n-gram | 10,6 GB (4 bits por fila, en RAM del host) |
| Token embedding | 1,0 GB (BF16) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,3 GiB de memoria GPU antes del KV cache, más el espacio necesario para el KV cache (no especificado).
- GPU recomendadas: NVIDIA B200 y B300 (probadas por el autor). No se confirma soporte en otras GPU.
- Cabe en GPU de consumo: no confirmado; el stack requiere vLLM 0.34.0 y el plugin `qwen4_s`, y el autor solo menciona B200/B300.
- Memoria del host: se requiere RAM suficiente para la tabla de embeddings n-gram (10,6 GB) en pinned host memory; `cpu_offload` es obligatorio.
- Opciones de despliegue: vLLM 0.34.0 con el plugin `qwen4_s` (wheel incluido en el repositorio). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-S (este) | 35B (1,77B almacenados) | 3B | no disponible | Apache 2.0 | Hugging Face, vLLM con plugin |
| Qwen/Qwen4-35B-A3B (BF16) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face, vLLM estándar |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | 3B | no disponible | según autor | no disponible |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad respecto al BF16: KL de 0,108 y 90,5% de acuerdo top-1 implican que aproximadamente 1 de cada 10 tokens puede diferir del modelo original; inaceptable para tareas de alta precisión como código crítico o matemáticas exactas.
- Dependencia de un stack específico: requiere vLLM 0.34.0 y el plugin `qwen4_s`; no es compatible con llama.cpp, Ollama u otros runners sin adaptación.
- Requiere `cpu_offload`: la tabla de embeddings n-gram debe residir en RAM del host, lo que añade latencia y requisitos de memoria del sistema.
- Sin encoder de visión: las capacidades multimodales del modelo base no están disponibles en este checkpoint.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingüe.
- Contexto no documentado: se desconoce la longitud de contexto efectiva tras la cuantización.
- Sesgos y alucinaciones: heredados del modelo base; la cuantización agresiva puede amplificar errores en dominios poco representados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones del plugin.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Logo de Mirai Labs: https://assets.trymirai.com/images/logo/ml_small_logo.svg
