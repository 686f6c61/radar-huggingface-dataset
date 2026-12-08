# WithinUsAI/GT-Qwen3-8B-Base-MATH

## Resumen

GT-Qwen3-8B-Base-MATH es un ajuste fino del modelo base Qwen3-8B desarrollado por WithinUsAI (con origen en el grupo TMLR-Group-HF) mediante el método GRPO Ground Truth sobre el conjunto de datos MATH. El modelo parte de la arquitectura transformer de Qwen3 con 8.190.735.360 parámetros y se distribuye en formato safetensors bajo licencia MIT, lo que facilita su uso comercial sin restricciones adicionales.

La relevancia del modelo radica en su proceso de entrenamiento: aplica la técnica Co-rewarding descrita en el artículo "Co-rewarding: Stable Self-supervised RL for Eliciting Reasoning in Large Language Models", un método de aprendizaje por refuerzo auto-supervisado diseñado para estabilizar el entrenamiento y potenciar las capacidades de razonamiento matemático. El modelo está especializado en tareas de matemáticas y razonamiento paso a paso, lo que lo hace útil para investigación en RL aplicado a LLM y para aplicaciones donde se requiere resolución de problemas matemáticos.

Al ser un ajuste sobre Qwen3-8B-Base (no sobre la variante instruct), hereda las capacidades del modelo base pero está optimizado para generación de razonamiento matemático. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3-8B-Base, con 8.190.735.360 parámetros totales. Sobre esta base, WithinUsAI aplicó el método GRPO Ground Truth utilizando el conjunto de datos MATH como corpus de entrenamiento. Este proceso se enmarca en la técnica Co-rewarding, un esquema de aprendizaje por refuerzo auto-supervisado que busca estabilizar el entrenamiento de razonamiento en modelos de lenguaje grandes, según se describe en el artículo arXiv:2508.00410.

El entrenamiento se centra en elicitar capacidades de razonamiento matemático mediante recompensas derivadas de ground truth (soluciones correctas del dataset MATH). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá del conjunto MATH, ni sobre si se aplicaron fases adicionales de RLHF o DPO. La innovación principal es el uso del método Co-rewarding para estabilizar el RL auto-supervisado, aunque no se proporcionan detalles técnicos adicionales sobre la implementación.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, entrenado específicamente sobre el dataset MATH.
- Resolución de problemas matemáticos de nivel competitivo (aritmética, álgebra, geometría, teoría de números, etc., según la composición de MATH).
- Razonamiento multi-paso orientado a la obtención de soluciones correctas.
- Capacidades heredadas del modelo base Qwen3-8B-Base (generación de texto general, aunque no está ajustado para instrucciones).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, multimodalidad, visión, audio ni modo thinking explícito en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a LLM: el modelo sirve como referencia reproducible para estudiar el método Co-rewarding y comparar su estabilidad frente a otros esquemas de RL auto-supervisado en tareas de razonamiento.
- Resolución de problemas matemáticos en entornos educativos: puede emplearse para generar soluciones paso a paso a problemas de nivel secundaria y competición, aprovechando su entrenamiento específico sobre el dataset MATH.
- Generación de datos sintéticos de razonamiento matemático: útil para crear trazas de razonamiento que alimenten el entrenamiento de modelos más pequeños o para aumentar datasets de matemáticas.
- Evaluación de técnicas de RL: al ser un ajuste GRPO sobre un base conocido, permite aislar el efecto del método de entrenamiento en comparación con el Qwen3-8B-Base original.
- Fine-tuning posterior especializado: al distribuirse en safetensors y con licencia MIT, puede servir como punto de partida para ajustes adicionales en dominios matemáticos o científicos.
- Experimentación en pipelines de generación de texto con transformers y TGI: el modelo es compatible con text-generation-inference y endpoints, lo que facilita su despliegue en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 18-22 GB para contexto moderado).
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S para FP16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo en FP16 con contexto limitado o en cuantización 8 bits con mayor holgura.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 con contexto moderado, o en GPUs de 12-16 GB mediante cuantización (no se confirman formatos GGUF disponibles en el repo).
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; no se confirma disponibilidad de GGUF para llama.cpp/Ollama en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GT-Qwen3-8B-Base-MATH | 8,19 B | no disponible | Razonamiento matematico (GRPO/Co-rewarding sobre MATH) | MIT | Hugging Face |
| Qwen3-8B-Base | 8,19 B | no disponible | Modelo base generalista | Apache 2.0 (segun Qwen3) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | ~7,6 B | no disponible | Razonamiento (destilado de R1) | MIT | Hugging Face |

La comparativa se limita a alternativas de tamaño similar orientadas a razonamiento; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Al derivar de un modelo base (no instruct), puede no seguir instrucciones conversacionales de forma fiable sin un ajuste adicional o prompting adecuado.
- Especializado en matemáticas: su rendimiento en tareas generales de lenguaje puede degradarse respecto al base original.
- Riesgo de alucinación en razonamientos matemáticos complejos, especialmente fuera de la distribución del dataset MATH.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y el autor no proporciona documentación sobre limitaciones específicas.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación comunitaria; conviene evaluar su comportamiento antes de usarlo en producción.
- No se confirma la disponibilidad de cuantizaciones GGUF ni de versiones optimizadas para despliegue en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WithinUsAI/GT-Qwen3-8B-Base-MATH
- Paper Co-rewarding (arXiv:2508.00410): https://huggingface.co/papers/2508.00410
- Repositorio GitHub Co-rewarding: https://github.com/tmlr-group/Co-rewarding
