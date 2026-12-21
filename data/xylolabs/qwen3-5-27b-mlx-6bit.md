# Xylolabs/Qwen3.5-27B-MLX-6bit

## Resumen

Qwen3.5-27B-MLX-6bit es una versión cuantizada a 6 bits del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs y optimizada para su uso con la librería MLX de Apple (destinada a chips de la serie M). El modelo base, desarrollado por Alibaba Qwen, es un modelo de lenguaje causal de 27.000 millones de parámetros con arquitectura híbrida que combina Gated DeltaNet (atención lineal) y atención con compuertas (Gated Attention) en un diseño de 64 capas, con una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta variante radica en que permite ejecutar un modelo de 27B en hardware Apple Silicon con una huella de disco de aproximadamente 23 GB, manteniendo una fidelidad muy alta respecto al modelo original en BF16: según la model card, la divergencia KL en WikiText-2 es de 0,003230 con un 97,97 % de coincidencia top-1. La cuantización se realizó con el método OBS y aplica una precisión mixta (8 bits en embeddings, lm_head y proyecciones de atención lineal; 6 bits en el resto de matrices de atención y MLP), lo que reduce el impacto de la cuantización en las capas más sensibles.

El modelo base Qwen3.5 incorpora además capacidades multimodales (visión y lenguaje con fusión temprana), soporte para 201 idiomas y un módulo MTP (Multi-Token Prediction) entrenado para decodificación especulativa. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con FFN; encoder de visión en el modelo base |
| Parámetros totales | 27B (modelo base); tamaño del repo cuantizado: 23,0 GB |
| Parámetros activos | no disponible (no se indica que el modelo base sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantización | 6 bits (afín, group_size=64) con capas seleccionadas en 8 bits; pesos norm y GatedDeltaNet en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye drafter MTP en `model-mtp.safetensors` (500 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura causal híbrida con 64 capas organizadas en un patrón de 16 bloques: cada bloque contiene 3 subcapas de Gated DeltaNet seguidas de FFN y 1 subcapa de Gated Attention seguida de FFN. La dimensión oculta es de 5120, el embedding de tokens de 248.320 (con padding) y la dimensión intermedia del FFN de 17.408. La Gated DeltaNet usa 48 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de 64 dimensiones. Este diseño híbrido busca alto rendimiento de inferencia con baja latencia.

El entrenamiento del modelo base se realizó en dos fases (pre-entrenamiento y post-entrenamiento), con fusión temprana de tokens multimodales para lograr paridad con modelos de visión-lenguaje dedicados, y escalado de RL en entornos de millones de agentes. El módulo MTP se entrenó con múltiples pasos para habilitar decodificación especulativa. La cuantización de esta variante se realizó con OBS sobre los pesos del modelo base (commit `81a287ca484a`), con un mapa de precisión que protege embeddings y proyecciones de atención lineal a 8 bits.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (capacidades heredadas del modelo base Qwen3.5).
- Generación de código y soporte de tool calling / function calling (según las capacidades declaradas del modelo base).
- Capacidades de agente y razonamiento multi-paso, reforzadas por el entrenamiento con RL en entornos multi-agente.
- Comprensión visual (el modelo base incluye encoder de visión; no se confirma en la información disponible si la cuantización MLX preserva el encoder de visión).
- Multilingüe: 201 idiomas y dialectos.
- Decodificación especulativa mediante MTP (drafter 8 bits de 500 MB) en oMLX >= 0.8.6rc1.
- Modo de razonamiento con etiquetas think (heredado del modelo base Qwen3.5).

## Casos de uso

- Asistentes conversacionales de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener conversaciones o procesar documentos extensos (informes, expedientes, código fuente completo) sin truncar el contexto, algo idóneo para atención al cliente o análisis documental en local.
- Generación de código en local sobre Apple Silicon: la cuantización 6 bits permite ejecutar un modelo de 27B en un Mac con chip M-series y memoria unificada de 32 GB o más, integrándolo en flujos de autocompletado o revisión de código sin enviar datos a la nube.
- Agentes autónomos y automatización de tareas: el soporte de tool calling y el entrenamiento con RL en entornos multi-agente lo hacen adecuado para pipelines de agentes que encadenan llamadas a herramientas y razonamiento multi-paso.
- Procesamiento de documentos multilingües: con 201 idiomas soportados, sirve para traducción, resumen y extracción de información en corpus multilingües desplegados en local.
- Investigación con privacidad de datos: al ejecutarse íntegramente en hardware local vía MLX, es apto para experimentos con datos sensibles que no pueden salir de la máquina.
- Evaluación y benchmarking de cuantizaciones: la model card proporciona métricas KL y top-1 frente a BF16, lo que lo convierte en un punto de referencia útil para estudiar el impacto de la cuantización 6 bits en modelos híbridos.
- Prototipado de aplicaciones de visión-lenguaje: si el encoder de visión se conserva en la conversión MLX (no confirmado), permitiría prototipar tareas de comprensión de imágenes en local.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización medidas en NVIDIA H200 con `mlx-lm` frente a BF16, no benchmarks de tareas:

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97 % | 0,001296 | 98,42 % | 0,001827 | 98,24 % | 7/7 |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41 % | 0,000775 | 98,69 % | 0,000902 | 98,64 % | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84 % | 0,013345 | 95,18 % | 0,019931 | 94,05 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 23,0 GB en disco; para inferencia en MLX se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon, más margen para el contexto KV y el drafter MTP (500 MB).
- GPU recomendadas: chips Apple M-series (M1/M2/M3/M4 Pro, Max o Ultra) con 32 GB o más de memoria unificada. La model card indica que las métricas se midieron en NVIDIA H200, aunque el formato MLX está orientado a Apple Silicon.
- ¿Cabe en GPU consumer? En GPUs NVIDIA consumer no es el objetivo (formato MLX); en Apple Silicon cabe en configuraciones de 32 GB o superiores.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa. El modelo base Qwen3.5-27B es compatible con Transformers, vLLM, SGLang y KTransformers, pero esta variante cuantizada está en formato MLX.
- Latencia y throughput: no disponible (no se publican cifras de latencia o tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad vs BF16 (WikiText-2 top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B (cuantizado 6 bits, 23,0 GB) | 262.144 | 97,97 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B (cuantizado 8 bits, 29,1 GB) | 262.144 | 98,41 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B (cuantizado 4 bits, 16,0 GB) | 262.144 | 93,84 % | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-27B (base) | 27B (BF16) | 262.144 | referencia | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: aunque la divergencia KL es baja (0,003230 en WikiText-2), no es cero y puede afectar a tareas sensibles a la precisión numérica o al razonamiento largo.
- El formato MLX limita el despliegue a ecosistema Apple; no es directamente utilizable en vLLM, TGI o llama.cpp sin reconversión.
- El modelo base puede alucinar; no se han publicado evaluaciones de tasas de alucinación en la información disponible.
- No se confirma si la conversión MLX preserva el encoder de visión del modelo base, por lo que las capacidades multimodales de esta variante no están garantizadas.
- El recuento de parámetros de la ficha de Hugging Face no está verificado; el tamaño del repo (23,0 GB) es el dato fiable de huella.
- El módulo MTP requiere oMLX >= 0.8.6rc1 y `mtp_enabled = true`; en otras herramientas de MLX la decodificación especulativa no estará disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-27B por si hubiera términos adicionales.
- Los idiomas soportados (201) corresponden al modelo base; no se ha verificado el rendimiento multilingüe tras la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
