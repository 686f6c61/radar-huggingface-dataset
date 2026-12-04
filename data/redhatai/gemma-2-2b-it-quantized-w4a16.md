# RedHatAI/gemma-2-2b-it-quantized.w4a16

## Resumen

RedHatAI/gemma-2-2b-it-quantized.w4a16 es una versión cuantizada a INT4 (esquema W4A16, pesos a 4 bits y activaciones a 16 bits) del modelo instructivo google/gemma-2-2b-it, desarrollada por Neural Magic (publicada bajo la organización RedHatAI). Su objetivo es reducir el coste de despliegue del modelo original: al pasar de 16 a 4 bits por parámetro, el tamaño en disco y los requisitos de memoria GPU se reducen aproximadamente un 75%, manteniendo una calidad cercana al modelo sin cuantizar (57,75 frente a 58,8 de media en OpenLLM v1).

El modelo conserva la arquitectura Gemma-2 de Google, con 3.204.165.888 parámetros totales (2,6B efectivos en el transformer más el embedding ligado a la salida), y está pensado para uso conversacional tipo asistente en inglés, tanto comercial como de investigación. La cuantización se realizó con el algoritmo GPTQ implementado en la librería llm-compressor, con grupo de 128, damping del 10% y 512 secuencias de calibración.

Es relevante para quienes necesitan ejecutar un modelo de chat de calidad razonable en hardware modesto (una única GPU consumer con 8-12 GB de VRAM) o servir muchas instancias en paralelo con vLLM, aprovechando el soporte nativo de compressed-tensors para kernels INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-2), pesos lineales cuantizados INT4 |
| Parametros totales | 3.204.165.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma-2 soporta 8.192 tokens; la calibracion se hizo con max_seq_len 4.096) |
| Tipos de cuantizacion | W4A16 (pesos INT4 simetricos group-wise, group-size 128; activaciones FP16/BF16); GPTQ con damping 0,1 |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 (terminos Gemma de Google) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es Gemma-2-2b-it, un transformer decoder-only de Google con atención multi-cabeza y las innovaciones propias de la familia Gemma-2 (normalización RMSNorm, activación GeGLU y atención con ventana deslizante alternada). Sobre ese modelo, Neural Magic aplicó cuantización post-entrenamiento GPTQ únicamente a las capas lineales de los bloques transformer, excluyendo `lm_head`. La cuantización es simétrica y por grupos de 128 elementos, con una escala lineal por grupo que mapea la representación INT4 a coma flotante.

El proceso de calibración usó 512 secuencias del dataset Open-Platypus (o el dataset de calibración de Neural Magic derivado de él), con longitud máxima de 4.096 tokens, damping del 10% y la receta `GPTQModifier` de llm-compressor con esquema `W4A16`. No se realizó ningún entrenamiento adicional ni ajuste fino: es una compresión pura del modelo instructivo original, por lo que hereda su alineamiento (RLHF/DPO) y sus sesgos. La innovación técnica principal es la integración con compressed-tensors, que permite a vLLM cargar los pesos cuantizados y usar kernels INT4 eficientes sin conversión previa.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (roles system/user/assistant mediante `apply_chat_template`).
- Razonamiento básico y respuesta a instrucciones, heredado del ajuste instructivo de Gemma-2-2b-it.
- Generación de código y resolución de problemas matemáticos sencillos, limitada por el tamaño del modelo (2,6B).
- Soporte de conversaciones multi-turno dentro de la ventana de contexto del modelo base.
- No se documenta soporte nativo de tool calling ni function calling en la model card.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- Capacidades multilingües muy limitadas: el autor declara explícitamente el inglés como único idioma de uso previsto y excluye otros idiomas del alcance.

## Casos de uso

- Chat de asistente en inglés embebido en aplicaciones: el modelo puede gestionar conversaciones multi-turno con plantilla de chat y desplegarse con vLLM o Transformers en una sola GPU, lo que lo hace adecuado para asistentes locales en portátiles o estaciones de trabajo.
- Servicio de atención al cliente de bajo coste: al ocupar aproximadamente 2 GB en INT4, permite ejecutar varias réplicas en paralelo en una GPU de 24 GB (RTX 4090, L4, A10) para atender picos de tráfico con latencia baja.
- Prototipado rápido de aplicaciones LLM: sirve como modelo de desarrollo para validar prompts, plantillas de chat y pipelines de generación antes de migrar a modelos mayores, con un coste de infraestructura mínimo.
- Generación de texto asistida en herramientas ofimáticas: resúmenes, reescritura y respuestas cortas en inglés dentro de plugins o extensiones, donde el tamaño reducido permite inferencia local sin depender de la nube.
- Investigación en cuantización y eficiencia: útil como referencia para comparar la pérdida de calidad de W4A16 frente al modelo original en tareas de OpenLLM, o para estudiar el comportamiento de kernels INT4 en vLLM.
- Despliegue en entornos con memoria limitada: aplicaciones edge o contenedores con cuotas estrictas de VRAM donde un modelo de 2,6B en FP16 no cabría pero la versión INT4 sí, manteniendo calidad conversacional aceptable.
- Evaluación comparativa de modelos pequeños: base para benchmarks internos de calidad en inglés frente a otros modelos de 2-3B, aprovechando su integración con lm-evaluation-harness y vLLM.

## Benchmarks y rendimiento

| Benchmark | gemma-2-2b-it-quantized.w4a16 | gemma-2-2b-it (sin cuantizar) |
|---|---|---|
| OpenLLM v1 (media) | 57,75 | 58,8 |

No se han publicado en la informacion disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K, ARC, HellaSwag) para esta versión cuantizada. La model card solo reporta la media agregada de OpenLLM v1 medida con lm-evaluation-harness (commit 383bbd54) sobre el motor vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB solo para pesos en INT4; en la práctica, entre 3 y 5 GB contando caché KV y overhead del runtime para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; ideal en RTX 3060/4060, RTX 4090, L4, A10, L40S, A100 y H100 para despliegues multi-réplica.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en Apple Silicon con suficiente memoria unificada mediante llama.cpp (si se dispone de una conversión GGUF, no incluida en este repo).
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors, incluido servidor compatible con OpenAI), Transformers con `AutoModelForCausalLM`, y TGI si soporta el formato compressed-tensors. La model card no documenta soporte directo en llama.cpp u Ollama para estos pesos safetensors INT4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ejemplo de la model card usa `tensor_parallel_size=2`, lo que sugiere que el autor contempla despliegues multi-GPU, aunque para un modelo de este tamaño no es necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/gemma-2-2b-it-quantized.w4a16 | 3,2B | no disponible (base: 8.192) | W4A16 GPTQ | llama2 (terminos Gemma) | Hugging Face, safetensors |
| google/gemma-2-2b-it | 2,6B efectivos | 8.192 | FP16/BF16 | terminos Gemma | Hugging Face, gated |
| neuralmagic/gemma-2-2b-it-quantized.w4a16 | 3,2B | no disponible | W4A16 GPTQ | llama2 | Hugging Face (mismo modelo, organizacion previa) |
| Meta Llama 3.2 1B/3B Instruct | 1,2B / 3,2B | 128K | FP16/BF16, GGUF disponible | Llama 3.2 Community License | Hugging Face, amplia comunidad |

La comparación directa más relevante es con el modelo base sin cuantizar: la versión W4A16 pierde aproximadamente 1,05 puntos en la media de OpenLLM v1 a cambio de reducir el tamaño en disco de unos 5,2 GB a aproximadamente 2 GB. Frente a Llama 3.2 3B, este modelo ofrece menor contexto documentado y solo inglés, pero su licencia y formato están orientados a despliegue con vLLM. No se dispone de datos de benchmarks comparativos directos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el autor restringe explícitamente el uso al inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Contexto: la model card no declara la longitud de contexto soportada; la calibración se hizo a 4.096 tokens, por lo que contextos muy largos pueden degradar la calidad de forma más acusada que en el modelo base.
- Alucinaciones: al ser un modelo de 2,6B parámetros, la tasa de alucinación es mayor que en modelos de mayor tamaño; no es adecuado para tareas que requieran alta fidelidad factual sin verificación.
- Cuantización: la pérdida de calidad es pequeña en media (1,05 puntos en OpenLLM v1) pero puede concentrarse en tareas específicas como matemáticas o código; conviene evaluar en el dominio concreto antes de producción.
- Licencia: se rige por los términos de Gemma de Google (etiquetados como llama2 en el repo). Es necesario revisar y aceptar dichos términos para uso comercial, que incluyen restricciones de uso aceptable.
- Tool calling: no se documenta soporte nativo de function calling, por lo que integraciones agénticas requerirían prompting manual y parseo propio.
- Mantenimiento: el repositorio apunta a la organización RedHatAI pero el código de ejemplo usa el identificador `neuralmagic/...`; conviene verificar qué identificador está activo antes de integrarlo en pipelines.
- Sin garantías: la model card no incluye evaluación de sesgos ni de seguridad, y el modelo hereda los sesgos del dataset de entrenamiento original de Gemma-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/gemma-2-2b-it-quantized.w4a16
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset Open-Platypus: https://huggingface.co/datasets/garage-bAInd/Open-Platypus
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
