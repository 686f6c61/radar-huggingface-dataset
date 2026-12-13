# RedHatAI/Qwen3-235B-A22B-Thinking-2507-INT8

## Resumen

RedHatAI/Qwen3-235B-A22B-Thinking-2507-INT8 es una versión cuantizada a INT8 del modelo Qwen3-235B-A22B-Thinking-2507 de Alibaba Qwen, publicada por Red Hat (Neural Magic) mediante la librería llm-compressor. Se trata de un transformer MoE (mixture of experts) de gran escala con 235.093.634.560 parámetros totales y aproximadamente 22.000 millones de parámetros activos por token, orientado a tareas de razonamiento, function calling, instrucciones multilingües y traducción.

La optimización principal consiste en reducir pesos y activaciones de 16 a 8 bits, lo que disminuye los requisitos de VRAM en torno al 50 %, reduce el tamaño en disco aproximadamente a la mitad y duplica el throughput de las multiplicaciones matriciales. La cuantización se aplica solo a los operadores lineales de los bloques transformer, con esquema simétrico estático por canal para pesos y simétrico dinámico por token para activaciones, combinando SmoothQuant y GPTQ.

El modelo es relevante porque permite desplegar un MoE de 235B con ventana de contexto de 262.144 tokens en infraestructura más asequible que la versión en BF16, manteniendo licencia Apache 2.0 y compatibilidad con vLLM y endpoints OpenAI. La fecha de publicación indicada en la model card es el 15/05/2025 (versión 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer MoE) |
| Parametros totales | 235.093.634.560 |
| Parametros activos | aproximadamente 22.000 millones (A22B) |
| Longitud de contexto | 262.144 tokens (max-model-len en vLLM) |
| Tipos de cuantizacion | INT8 (W8A8), pesos simetricos estaticos por canal, activaciones simetricas dinamicas por token |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (INT8) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-235B-A22B-Thinking-2507, un transformer de tipo mixture of experts con 235.000 millones de parámetros totales y aproximadamente 22.000 millones activos por token. La variante Thinking incorpora un modo de razonamiento extendido (etiquetas think) que permite al modelo generar cadenas de pensamiento antes de la respuesta final. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base.

La contribución de Red Hat consiste en la cuantización post-entrenamiento W8A8 mediante llm-compressor. Se aplica SmoothQuant con fuerza de suavizado 0,9 sobre las proyecciones q/k/v respecto a input_layernorm, seguido de GPTQ con 1.024 muestras de calibración del dataset neuralmagic/LLM_compression_calibration y longitud máxima de secuencia de 8.192 tokens. Solo se cuantizan pesos y activaciones de los operadores lineales de los bloques transformer; la capa lm_head queda excluida. El resultado se guarda en formato compressed-tensors, que vLLM reconoce de forma nativa.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking (etiquetas think) para problemas complejos.
- Razonamiento matemático y resolución de problemas tipo GSM8K.
- Function calling y tool calling, con soporte de parser de razonamiento deepseek_r1 en vLLM.
- Seguimiento de instrucciones multilingüe y traducción, según los casos de uso declarados por el autor.
- Adecuado como base para fine-tuning de expertos de dominio.
- Ventana de contexto de 262.144 tokens para documentos largos y conversaciones multi-turno extensas.
- Capacidades de agente y razonamiento multi-paso derivadas del modelo base Qwen3 Thinking.
- No se declara soporte de visión ni audio en la información disponible.

## Casos de uso

- Razonamiento matemático y científico en producción: el modo thinking permite resolver problemas de varios pasos con contexto largo, útil en asistentes de investigación o tutoría técnica.
- Function calling en pipelines de automatización: el modelo puede emitir llamadas estructuradas a herramientas, integrándose en orquestadores de agentes con vLLM y endpoints compatibles con OpenAI.
- Atención al cliente con contexto largo: la ventana de 262.144 tokens permite gestionar historiales de conversación extensos y documentación de producto en una sola pasada.
- Traducción y seguimiento de instrucciones multilingüe: indicado por el autor para tareas de traducción y cumplimiento de instrucciones en varios idiomas.
- Análisis de documentación técnica extensa: resumen y extracción de información sobre contratos, manuales o bases de código que superan la ventana de modelos más pequeños.
- Fine-tuning de expertos de dominio: al ser Apache 2.0 y estar cuantizado, sirve como base para adaptar a sectores verticales con menor coste de VRAM que la versión BF16.
- Evaluación de calidad de instrucciones (IFEval) y generación de respuestas verificables en entornos de QA.

## Benchmarks y rendimiento

La model card menciona evaluaciones sobre ifeval, mmlu_pro y gsm8k_platinum con lm-evaluation-harness y lighteval, pero no se incluyen los valores numéricos en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 236,6 GB en INT8; para inferencia se necesita al menos esa cantidad de VRAM distribuida entre GPUs, más overhead de KV cache.
- Con contexto de 262.144 tokens la KV cache es considerable; el ejemplo oficial usa tensor-parallel-size 8.
- GPUs recomendadas: 8x H100 80 GB, 8x A100 80 GB o configuraciones equivalentes con suficiente memoria agregada.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB para el modelo completo.
- Despliegue recomendado con vLLM; el ejemplo oficial usa `vllm serve ... --max-model-len 262144 --reasoning-parser deepseek_r1 --tensor-parallel-size 8`.
- Compatible con serving OpenAI en vLLM; no se documenta soporte de llama.cpp u Ollama para este formato compressed-tensors.
- Latencia y throughput estimados: no disponible en la información proporcionada; la model card indica que la cuantización INT8 duplica aproximadamente el throughput de matmul respecto a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen3-235B-A22B-Thinking-2507-INT8 | 235B totales, ~22B activos | 262.144 | INT8 W8A8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-235B-A22B-Thinking-2507 | 235B totales, ~22B activos | 262.144 | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Thinking (referencia de la receta) | 30B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa directa con otros modelos de la misma categoría (por ejemplo, variantes MoE de otros fabricantes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de razonamiento de gran escala; el modo thinking puede producir cadenas de pensamiento plausibles pero incorrectas.
- La cuantización INT8 introduce una pérdida de precisión respecto al modelo BF16; no se documentan métricas de degradación en la información disponible.
- Idiomas soportados no declarados explícitamente; la cobertura multilingüe debe validarse empíricamente.
- Requiere infraestructura multi-GPU de gama alta; no apto para despliegue en hardware de consumo.
- Uso prohibido para actividades que violen leyes o regulaciones aplicables, incluida la normativa de control de exportaciones, según la model card.
- El ejemplo de creación de la model card referencia Qwen3-30B-A3B-Thinking en lugar del modelo base de 235B, lo que puede inducir a confusión sobre la receta exacta aplicada.
- La fecha de creación del repositorio (2026-12-13) y la fecha de release declarada (15/05/2025) no coinciden; conviene verificar la versión efectiva antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3-235B-A22B-Thinking-2507-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507
- Paper SmoothQuant: https://arxiv.org/abs/2211.10438
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentación vLLM: https://docs.vllm.ai/en/latest/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval (fork Neural Magic): https://github.com/neuralmagic/lighteval/tree/reasoning
