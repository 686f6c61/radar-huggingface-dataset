# Xylolabs/Qwen3.5-9B-Base-MLX-6bit

## Resumen

Qwen3.5-9B-Base-MLX-6bit es una cuantización de 6 bits del modelo base Qwen3.5-9B-Base de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo original es un transformer causal híbrido de 9.000 millones de parámetros que combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas, e incorpora un codificador de visión, lo que lo convierte en un modelo multimodal de lenguaje y visión. Esta versión concreta aplica cuantización OBS/GPTQ sobre los pesos originales en BF16, manteniendo una precisión mixta por grupos de capas para preservar la fidelidad respecto al modelo de referencia.

La relevancia de esta ficha radica en que ofrece un punto de entrada práctico para desarrolladores que trabajan en Mac con chip Apple: el repositorio ocupa 7,8 GB y se ejecuta mediante `mlx-lm`, sin necesidad de GPU dedicada. Frente a la versión de 4 bits del mismo autor, la variante de 6 bits reduce la divergencia KL en más de un orden de magnitud (0,001747 frente a 0,026754 en WikiText-2), lo que la sitúa como un compromiso razonable entre tamaño y fidelidad para experimentación e inferencia local.

El modelo base admite 262.144 tokens de contexto nativo, soporta 201 idiomas y está pensado por el autor original para fine-tuning, aprendizaje en contexto e investigación, no para interacción directa. La licencia Apache 2.0 del modelo base se mantiene en esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal) y Gated Attention, más codificador de visión; MTP (multi-token prediction) |
| Parametros totales | 9B (según model card del modelo base; recuento no verificado por el autor de la cuantización) |
| Parametros activos | no disponible (la model card describe FFN densa con dimensión intermedia 12288, no un MoE) |
| Longitud de contexto | 262.144 tokens nativos (ampliable, valor final truncado en la información disponible) |
| Tipos de cuantizacion | 6 bits affine con group_size=64 en atención y MLP; 8 bits affine en embeddings, lm_head y proyecciones in_proj_a/in_proj_b; BF16/FP32 en normas y parámetros de GatedDeltaNet |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx; tamaño del repo 7,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura híbrida poco convencional: 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). Las capas Gated DeltaNet usan atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 4 para KV, dimensión de cabeza 256 y RoPE de dimensión 64. La dimensión oculta es 4096, la dimensión intermedia del FFN es 12288 y el vocabulario está acolchado a 248.320 tokens. El modelo se entrenó con multi-token prediction (MTP) en varios pasos y, según la model card, incluye un codificador de visión con fusión temprana de tokens multimodales.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con escalado de aprendizaje por refuerzo en entornos multiagente y una infraestructura que, según el autor, alcanza cerca del 100 % de eficiencia en entrenamiento multimodal respecto al entrenamiento solo de texto. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO específicos. La cuantización de Xylolabs aplica OBS/GPTQ con un mapa de precisión por grupos de capas: embeddings y lm_head sin atar a 8 bits, proyecciones de atención y MLP a 6 bits, y normas y parámetros internos de GatedDeltaNet en BF16/FP32.

## Capacidades

- Generación de texto causal en 201 idiomas y dialectos, según la model card del modelo base.
- Razonamiento, código, matemáticas y comprensión visual, ya que el modelo base integra un codificador de visión con fusión temprana.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante aprendizaje por refuerzo escalado en entornos multiagente.
- Soporte de tool calling y function calling: la model card del modelo base menciona tokens de control (`<|im_start|>` y `<|im_end|>`) entrenados para permitir PEFT estilo LoRA con la plantilla de chat oficial.
- Modo de razonamiento con etiquetas think: la información disponible no lo confirma explícitamente para esta variante base.
- Aprendizaje en contexto y fine-tuning: el autor original declara estos como usos previstos del modelo base.
- Multimodalidad texto-imagen: el modelo base es de tipo "Causal Language Model with Vision Encoder".

## Casos de uso

- Experimentación local en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` en un Mac con memoria unificada suficiente permite probar generación de texto sin GPU dedicada, gracias al formato MLX y a los 7,8 GB del repositorio.
- Fine-tuning con LoRA sobre la plantilla de chat oficial: los tokens de control entrenados permiten adaptar el modelo a dominios concretos sin reentrenar los embeddings, lo que reduce el coste computacional dado el vocabulario de 248.320 tokens.
- Investigación en eficiencia de cuantización: el mapa de precisión mixta y las métricas KL publicadas permiten estudiar el impacto de distintas precisiones por capa en la fidelidad del modelo.
- Evaluación de arquitecturas híbridas: las capas Gated DeltaNet combinadas con Gated Attention hacen del modelo un banco de pruebas para medir latencia y throughput de atención lineal frente a atención completa en contexto largo.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo, el modelo puede abordar tareas de resumen o extracción sobre corpus extensos, siempre que la memoria del dispositivo lo permita.
- Prototipado de asistentes multilingües: la cobertura de 201 idiomas permite construir demos de atención al cliente o traducción en entornos de desarrollo antes de desplegar en infraestructura mayor.
- Base para pipelines de generación de código en local: al ser un modelo base, requiere ajuste o prompting cuidadoso, pero sirve para validar flujos de autocompletado en entornos sin conexión.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente a la referencia PyTorch BF16 (evaluada en fp16), medidas sobre WikiText-2 (80×512) y prosa reservada (40×512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 7,786 | 0,001747 | 97,87 % | 0,001935 | 97,92 % | 7/7 |
| Xylolabs MLX 8-bit | 9,515 | 0,000765 | 97,94 % | 0,000736 | 98,19 % | no disponible |
| Xylolabs MLX 4-bit | 5,038 | 0,026754 | 90,88 % | 0,032558 | 90,96 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 7,8 GB, por lo que se recomienda al menos 10-12 GB de memoria unificada para cargar los pesos y mantener margen para el contexto y el estado de atención.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 y superiores). No es directamente compatible con CUDA; para GPU NVIDIA habría que recurrir a la versión original en Transformers o a otras cuantizaciones.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 16 GB o más; en GPUs NVIDIA de consumo requeriría convertir los pesos a otro formato, no incluido en este repositorio.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y en el ecosistema MLX las utilidades de generación y servidor de la librería. Para vLLM, SGLang o TGI habría que usar los pesos originales del modelo base en formato Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-6bit | 9B | 262.144 | MLX safetensors 6 bits | Apache 2.0 | Hugging Face, 48 descargas |
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 9B | 262.144 | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 9B | 262.144 | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9B | 262.144 | Transformers safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor, ya que la información disponible no incluye modelos de otros fabricantes con especificaciones verificables para contrastar.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para diálogo: el autor original indica que los usos previstos son fine-tuning, aprendizaje en contexto e investigación, no interacción directa. Sin ajuste, las respuestas pueden ser incoherentes en formato conversacional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad en la información disponible.
- La cuantización de 6 bits introduce una divergencia KL de 0,001747 en WikiText-2 frente a BF16; aunque pequeña, puede acumularse en tareas de razonamiento largo o generación extensa.
- El recuento de parámetros de 9B procede de la model card del modelo base y no ha sido verificado por el autor de la cuantización.
- La longitud de contexto ampliable aparece truncada en la información disponible; el valor nativo es 262.144 tokens, pero el máximo efectivo tras extensión no se detalla.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los datos de entrenamiento originales, no detallados aquí.
- No se especifican sesgos conocidos ni evaluación de idiomas concretos más allá de la cobertura declarada de 201 idiomas.

## Enlaces

- Hugging Face (cuantización 6 bits): https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Hugging Face (cuantización 8 bits): https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Hugging Face (cuantización 4 bits): https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
