# Xylolabs/Qwen3.5-27B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer híbrido de 27.000 millones de parámetros que combina capas de Gated DeltaNet (atención lineal) con capas de Gated Attention clásica, además de un codificador de visión, y soporta un contexto nativo de 262.144 tokens extensible hasta 1.010.000.

La relevancia de esta ficha radica en que ofrece una versión extremadamente comprimida (11,5 GB de pesos, por debajo de 4,5 bits por peso) del modelo original, pensada para entornos con memoria limitada. La cuantización se realizó con el método OBS y emplea un mapa de precisión mixto: 3 bits para la mayoría de proyecciones, 4 bits para embeddings y `lm_head`, y 8 bits para las proyecciones `in_proj_a` e `in_proj_b` de la atención lineal. El modelo base está licenciado bajo Apache 2.0 y declara soporte para 201 idiomas y dialectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con Vision Encoder: 16 bloques de (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27B (modelo base); el recuento de parámetros del repo cuantizado no está verificado |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit affine (group_size=64 y 128), 4-bit affine (group_size=128), 8-bit affine (group_size=64), BF16/FP32 para normas y parámetros de GatedDeltaNet |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`, compatible con `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura híbrida con dimensión oculta de 5120, 64 capas y una disposición de 16 bloques que alternan tres subbloques de Gated DeltaNet con FFN y un subbloque de Gated Attention con FFN. La Gated DeltaNet usa 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. El FFN tiene dimensión intermedia 17408, el vocabulario es de 248.320 tokens (padded) y el modelo incluye MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento con fusión temprana multimodal (vision-language), RL escalado en entornos de millones de agentes y una infraestructura de entrenamiento asíncrono. La model card del modelo base menciona paridad con Qwen3 y superación de Qwen3-VL en razonamiento, código, agentes y comprensión visual. La cuantización de Xylolabs se aplicó con el método OBS sobre los pesos en BF16 del checkpoint `81a287ca484a`, con un mapa de precisión mixto detallado en la tabla de especificaciones.

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (hasta 262.144 tokens nativos).
- Razonamiento, código, matemáticas y tareas de agentes según las capacidades declaradas del modelo base.
- Comprensión visual: el modelo base incorpora un Vision Encoder con fusión temprana multimodal.
- Soporte multilingüe amplio: 201 idiomas y dialectos según la model card del modelo base.
- Capacidad de multi-token prediction (MTP) entrenada con múltiples pasos en el modelo base.
- Compatibilidad con `mlx-lm` para generación local en Apple Silicon.
- No se documenta en la información proporcionada soporte explícito de tool calling, function calling ni modo thinking; debe verificarse en la documentación del modelo base.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: la cuantización de 3 bits reduce el tamaño de pesos a 11,5 GB, permitiendo ejecutar un modelo de 27B en equipos Apple Silicon con 16-24 GB de memoria unificada mediante `mlx-lm`.
- Procesamiento de documentos largos: el contexto nativo de 262.144 tokens permite analizar contratos, informes o bases de código extensas en una sola pasada sin fragmentación agresiva.
- Asistentes conversacionales multilingües: los 201 idiomas declarados del modelo base lo hacen adecuado para atención al usuario en mercados con diversidad lingüística.
- Análisis de imágenes con texto asociado: el Vision Encoder del modelo base permite tareas de comprensión visual combinadas con razonamiento textual.
- Prototipado de agentes y flujos multi-paso: el modelo base declara entrenamiento con RL en entornos de agentes, lo que lo hace candidato para experimentación en pipelines de razonamiento multi-paso.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de la cuantización a 3 bits frente a las versiones de 4, 6 y 8 bits del mismo autor usando las métricas KL y top-1 publicadas.
- Generación de código en entornos locales sin GPU dedicada: al ejecutarse en MLX sobre Apple Silicon, permite desarrollo asistido sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card del repo cuantizado publica métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto held-out:

| Cuantización | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 11,490 | 0,072723 | 88,45% | 0,059633 | 90,39% | 0,089828 | 88,05% | 7/7 |
| Xylolabs MLX 4-bit | 15,495 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% | 7/7 |
| Xylolabs MLX 6-bit | 22,498 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% | 7/7 |
| Xylolabs MLX 8-bit | 28,580 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% | 7/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base ni para la versión cuantizada; la model card del modelo base referencia una imagen de resultados de benchmarks sin valores numéricos extraíbles.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 11,5 GB de pesos en 3 bits, más overhead de contexto KV y activaciones; con contexto largo la memoria adicional puede ser significativa.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (M1/M2/M3/M4 con memoria unificada); las métricas de la model card se midieron en NVIDIA H200 con `mlx-lm`, pero el despliegue típico es en Mac.
- Cabe en consumer GPU: en Apple Silicon con 16 GB o más de memoria unificada es viable con contexto moderado; en GPUs NVIDIA consumer no es el formato nativo (requeriría conversión).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-3bit --prompt "Hello"`); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta versión cuantizada está en formato MLX.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B (base) | 262.144 nativos / 1.010.000 extensible | 3-bit MLX (11,5 GB) | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B (base) | 262.144 nativos / 1.010.000 extensible | 4-bit MLX (15,5 GB) | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B (base) | 262.144 nativos / 1.010.000 extensible | 6-bit MLX (22,5 GB) | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B (base) | 262.144 nativos / 1.010.000 extensible | 8-bit MLX (28,6 GB) | Apache 2.0 | Hugging Face, `mlx-lm` |
| Qwen/Qwen3.5-27B (original) | 27B | 262.144 nativos / 1.010.000 extensible | BF16 | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang |

La comparativa se limita a las variantes del mismo modelo y al modelo base, ya que no se dispone de información sobre modelos alternativos de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación medible: el top-1 en WikiText-2 baja al 88,45% frente al 98,41% de la versión de 8 bits, y la KL aumenta de 0,002319 a 0,072723.
- El recuento de parámetros del repo cuantizado no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El formato MLX limita el despliegue a entornos Apple Silicon o a herramientas que soporten MLX; para GPUs NVIDIA sería necesario usar el modelo base o convertirlo.
- No se documentan en la información proporcionada sesgos conocidos, riesgos de alucinación específicos ni restricciones adicionales de licencia más allá de Apache 2.0.
- El soporte de tool calling, function calling y modo thinking no está confirmado en la información disponible para esta versión cuantizada.
- El contexto extensible hasta 1.010.000 tokens puede requerir memoria adicional considerable y no está claro si la cuantización de 3 bits mantiene la calidad en contextos muy largos.
- La model card del modelo base menciona 201 idiomas, pero no se detalla el rendimiento por idioma ni posibles sesgos culturales o regionales.

## Enlaces

- Hugging Face (versión 3-bit): https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Versión 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Versión 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Versión 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwen.ai
