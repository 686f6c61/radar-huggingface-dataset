# shankuriakose/qwen25-7b_gptq_w4a16_multi

## Resumen

`shankuriakose/qwen25-7b_gptq_w4a16_multi` es una cuantización GPTQ de solo pesos en esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) del modelo `Qwen/Qwen2.5-7B-Instruct`, publicada por el usuario shankuriakose. Se trata de un artefacto de investigación, no de un modelo ajustado ni evaluado para producción, creado como una celda de una rejilla experimental que estudia si la cuantización afecta de forma distinta a entradas con alternancia de código hindi-inglés frente a hindi monolingüe.

El proceso de cuantización se realizó con `llm-compressor` (versión 0.14.0.1) mediante el modificador `GPTQModifier` y el esquema W4A16, calibrando sobre texto de dominio general multilingüe (inglés, hindi, bengalí y suajili en proporciones iguales). El modelo base es un transformer de 7.000 millones de parámetros con la licencia Apache 2.0 y una ventana de contexto de 128.000 tokens (según las especificaciones públicas de Qwen2.5-7B-Instruct).

Su relevancia es metodológica: proporciona un punto de comparación reproducible para investigar el impacto de la cuantización de 4 bits en modelos multilingües y en fenómenos de code-switching, un área poco cubierta en la literatura de compresión de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct; recuento no verificado en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | GPTQ W4A16 (pesos 4 bits, activaciones 16 bits), solo pesos |
| Idiomas soportados | No disponibles en la model card; calibrado con inglés, hindi, bengalí y suajili |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repo | 5,6 GB |
| Libreria | transformers, llm-compressor, compressed-tensors |
| Dtype de carga | torch.bfloat16 |
| Muestras de calibracion | 512 x hasta 2048 tokens |
| Capas objetivo / ignoradas | Linear / `['lm_head']` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen2.5-7B-Instruct`: un transformer decoder-only con atención de tipo GQA (grouped-query attention), normalización RMSNorm y embeddings rotatorios (RoPE). No se ha realizado ningún ajuste adicional sobre el modelo base; el único proceso aplicado es la cuantización post-entrenamiento.

La cuantización se llevó a cabo con `llm-compressor` 0.14.0.1 aplicando `GPTQModifier` en esquema W4A16, con 512 muestras de calibración de hasta 2048 tokens cada una, procedentes de un corpus multilingüe de dominio general con partes iguales de inglés, hindi, bengalí y suajili. Las capas lineales se cuantizaron a 4 bits mientras que `lm_head` se excluyó de la cuantización. El modelo se cargó en `torch.bfloat16` durante el proceso. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá del propio procedimiento de cuantización.

## Capacidades

- Generación de texto en el modelo base Qwen2.5-7B-Instruct (capacidades heredadas, no reevaluadas en esta cuantización).
- Razonamiento, generación de código y matemáticas (capacidades del modelo base).
- Soporte de tool calling / function calling (heredado del modelo base Instruct).
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base Instruct).
- Capacidades multilingües: el modelo base soporta más de 29 idiomas; esta cuantización fue calibrada específicamente con inglés, hindi, bengalí y suajili.
- Fenómeno de code-switching hindi-inglés: objeto de estudio del artefacto, no una capacidad garantizada.
- Ventana de contexto larga de 128.000 tokens (heredada del modelo base).

## Casos de uso

- Investigación sobre cuantización multilingüe: comparar el rendimiento de esta versión W4A16 frente al modelo base en tareas de hindi monolingüe y hindi-inglés code-switched, usando el mismo conjunto de evaluación para aislar el efecto de la compresión.
- Reproducción de experimentos de compresión: servir como celda reproducible de una rejilla experimental con receta documentada (GPTQModifier, W4A16, 512 muestras de calibración), permitiendo a otros investigadores replicar o variar condiciones.
- Evaluación de calidad de cuantización en lenguas de bajos recursos: medir la degradación en bengalí y suajili, idiomas con menos representación en corpus de calibración típicos.
- Despliegue experimental con vLLM: la model card incluye un ejemplo mínimo de carga con `vllm.LLM`, útil para probar el artefacto en entornos de inferencia de alto rendimiento.
- Análisis de sensibilidad de capas: al excluir `lm_head` de la cuantización, el artefacto permite estudiar el impacto de esa decisión en la perplejidad y en la generación.
- Base para experimentos de ajuste posterior: al estar en formato compressed-tensors y licencia Apache 2.0, puede servir como punto de partida para estudiar técnicas de recuperación de calidad (por ejemplo, QAT o corrección de sesgos de cuantización).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,6 GB en safetensors; en la práctica se requiere algo más de VRAM por el KV cache y los buffers de activación. Con contexto corto, cabe en GPUs de 8-12 GB; con contexto largo (hasta 128.000 tokens) la VRAM necesaria crece de forma significativa.
- GPU recomendadas: A100, H100 o L40S para servir con contexto largo y throughput alto; RTX 4090 (24 GB) para desarrollo y pruebas con contexto moderado.
- Cabe en consumer GPU: sí, en GPUs con 8 GB o más para contexto corto (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); el contexto largo exige más memoria.
- Opciones de despliegue: vLLM (documentado en la model card), transformers con `compressed-tensors`, y TGI (etiqueta `text-generation-inference` presente). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/qwen25-7b_gptq_w4a16_multi` | ~7,6 B (base) | 128.000 | GPTQ W4A16 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-7B-Instruct` (base sin cuantizar) | ~7,6 B | 128.000 | Ninguna (bf16/fp16) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4` (oficial) | ~7,6 B | 128.000 | GPTQ Int4 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-7B-Instruct-AWQ` (oficial) | ~7,6 B | 128.000 | AWQ 4 bits | Apache 2.0 | Hugging Face |

La diferencia clave de esta versión frente a las cuantizaciones oficiales de Qwen es el corpus de calibración: multilingüe con hindi, bengalí y suajili en lugar de un corpus predominantemente inglés, y su propósito declarado como artefacto de investigación.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no está ajustado ni evaluado para uso en producción.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan estimar la degradación frente al modelo base.
- Riesgo de alucinación: heredado del modelo base Instruct; la cuantización de 4 bits puede incrementarlo, aunque no se ha medido.
- Sesgos conocidos: no documentados en la model card; los del modelo base Qwen2.5-7B-Instruct aplican.
- Idiomas: la model card no lista idiomas soportados; el corpus de calibración cubre inglés, hindi, bengalí y suajili, pero no hay garantía de calidad en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de idoneidad.
- Compatibilidad: requiere `compressed-tensors` y versiones recientes de `transformers` (5.17.0 en la receta); puede no cargar en versiones antiguas.
- Contexto largo: aunque el modelo base soporta 128.000 tokens, el comportamiento con contexto muy largo tras la cuantización no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_gptq_w4a16_multi
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- Librería compressed-tensors: https://github.com/vllm-project/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
