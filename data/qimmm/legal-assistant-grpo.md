# qimmm/legal-assistant-grpo

## Resumen

`qimmm/legal-assistant-grpo` es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B de Alibaba, publicado por el usuario qimmm (Aqim Try Kurnia) y orientado a asistencia jurídica en indonesio. El modelo parte de los pesos oficiales de Qwen2.5-0.5B (494 millones de parámetros totales) y se ha entrenado mediante GRPO (Group Relative Policy Optimization, la técnica usada en el entrenamiento de razonamiento de DeepSeek) durante 40 pasos de optimización, fusionando después los pesos LoRA al modelo base en precisión FP16.

El modelo está pensado como asistente legal en bahasa indonesio: la model card recomienda usar contexto documental y verificar las citas antes de confiar en las respuestas. Es relevante como ejemplo temprano de aplicación de GRPO a un modelo pequeño (0,5B) y dominio específico, aunque su tamaño reducido, el escaso número de pasos de entrenamiento y la falta de benchmarks publicados limitan su fiabilidad en producción. La ventana de contexto heredada del base Qwen2.5-0.5B es de 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2 (Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-0.5B; no confirmada en la ficha) |
| Tipos de cuantizacion | safetensors FP16 como pesos publicados; cuantizaciones GGUF/AWQ no disponibles en el repo |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-0.5B, un transformer decoder-only con RoPE, GQA (grouped query attention) y atención a ventana completa estándar de Qwen2. La arquitetura subyacente no se ha modificado: el ajuste se aplica parcialmente vía LoRA, que luego se fusiona en los pesos base en FP16, por lo que la inferencia es idéntica a la de un Qwen2.5-0.5B estándar.

El entrenamiento usa GRPO (Group Relative Policy Optimization) durante 40 optimizer steps, con el dataset `Ichsan2895/alpaca-gpt4-indonesian` como fuente de instrucciones. No se indica número de tokens de entrenamiento, composición del dataset más allá del nombre, hiperparámetros (learning rate, tamaño de batch, número de rollouts por prompt) ni si hubo recompensa basada en reglas o en un modelo juez. Tampoco se reporta si se aplicó DPO, RLHF adicional o verificación de citas legales. Las 40 iteraciones sugeridas son insuficientes para una adaptación robusta de dominio, por lo que el modelo debe considerarse un prototipo de investigación.

## Capacidades

- Generación de texto y respuesta a instrucciones en indonesio, heredada de Qwen2.5-0.5B.
- Asistencia jurídica básica en bahasa indonesio (la model card lo presenta como "Asisten Bahasa Indonesia PGABL").
- Soporte de contexto largo: hasta 32 768 tokens según la configuración del base Qwen2.5-0.5B, útil para incluir documentos legales en el prompt.
- Razonamiento de cadena de pensamiento limitado y no garantizado: no se documenta un modo "thinking" explícito ni etiquetas think en la model card.
- Tool calling y function calling: no documentados en este ajuste anuncian, aunque Qwen2.5 soporta función calling nativa en su versión base; no hay confirmación de que se haya preservado tras el entrenamiento.
- Capacidades multilingües: limitadas al indonesio según el tag de idioma; no se garantiza rendimiento en otros idiomas.
- Sin capacidades de visión ni audio (modelo solo de texto).

## Casos de uso

- Consulta jurídica inicial en indonesio: el modelo puede leer un documento legal incluido en el prompt de hasta 32 768 tokens y generar un resumen o responder preguntas generales sobre cláusulas; la model card insiste en verificar las citas generadas.
- Clasificación y extracción de información de contratos: para empresas en Indonesia que necesitan extraer partes, fechas y cláusulas de contratos en bahasa indonesio, el tamaño de 0,5B permite desplegarlo en hardware modesto con grandes volúmenes de documentos.
- Prototipado de asistentes legales en entornos con restricciones de hardware: al ser un modelo de 0,5B, se puede ejecutar en CPU o en una GPU básica y usarse como banco de pruebas antes de escalar a modelos mayores.
- Generación de borradores de cartas formales y notificaciones: como complemento a un flujo jurídico, el modelo redacta comunicaciones formales en indonesio que un profesional revisa.
- Filtrado previo en pipelines documentales: clasificar si un documento recibido es de tipo contractual, sentencia o normativa antes de enviarlo a revisión humana, usando la ventana de contexto larga.
- Investigación sobre GRPO en dominios específicos: replicar el experimento (LoRA + GRPO con 40 pasos sobre alpaca-gpt4-indonesian) sirve como referencia metodológica para estudiar cómo afecta el RL a modelos pequeños.
- Bases de conocimiento legales: integrar el modelo en un sistema RAG con retrieval sobre normativa indonesia para limitar el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de dominio legal, y no hay comparaciones frente a modelos similares en la ficha de Hugging Face.

## Requisitos de hardware

- VRAM para inferencia en FP16: aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes) más overhead de KV cache; con 32 768 tokens de contexto el KV cache crece notablemente y puede requerir varios GB adicionales, por lo que en la práctica se recomienda un contexto menor (por ejemplo 4K-8K tokens) para mantener la VRAM por debajo de 2-3 GB.
- Con cuantización a 4 bits (GGUF Q4), el modelo ocupa alrededor de 300 MB y cabe en cualquier GPU consumer, incluso integradas, y en CPU.
- GPU recomendadas: cualquier RTX 3060/4060 o superior permite FP16 sin problema; en A100/H100 el modelo es sobradamente pequeño y el cuello de botella será la ventana de contexto y el throughput.
- Cabe en GPUs consumer como RTX 4090, RTX 3090, RTX 3060 (12 GB) e incluso en Jetson Orin con cuantización.
- Opciones de despliegue: transformers + vLLM/TGI (precisión nativa), llama.cpp/Ollama para GGUF (requiere convertir a GGUF, no distribuido en el repo), y despliegue en CPU con ONNX o llama.cpp.
- Latencia y throughput: no disponibles; el tamaño de 0,5B sugiere decenas de tokens/segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qimmm/legal-assistant-grpo | 0,5B | 32 768 tokens (base) | Apache-2.0 | Hugging Face (repo de usuario) |
| Qwen/Qwen2.5-0.5B | 0,5B | 32 768 tokens | Apache-2.0 | Modelo base oficial |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens | Apache-2.0 | Oficial, con benchmarks publicados |
| SmolLM2-1.7B-Instruct | 1,7B | 8 000 tokens | Apache-2.0 | Oficial, con benchmarks publicados |

Este ajuste comparte arquitectura y tamaño con Qwen2.5-0.5B, del que se diferencia únicamente por el ajuste LoRA + GRPO en indonesio; frente a Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct, es más pequeño y carece de benchmarks, por lo que en tareas generales debería esperarse un rendimiento inferior. No hay comparaciones de rendimiento publicadas con modelos legales indonesios (como los basados en Llama 3 o SeaLLM), por lo que "no disponible" en esa categoría.

## Limitaciones y advertencias

- Riesgo alto de alucinación: el modelo es un ajuste de 40 pasos sobre un 0,5B, sin benchmarks ni evaluación; la propia model card advierte de verificar las citas antes de confiar en las respuestas legales.
- Sesgos desconocidos: no se documentan análisis de sesgo; el dataset alpaca-gpt4-indonesian está generado con GPT-4 y puede trasladar sesgos del modelo generador y del corpus indonesio subyacente.
- Idioma: el tag `id` indica indonesio; no se garantiza un funcionamiento coherente en castellano, inglés u otros idiomas, incluso aunque Qwen2.5 base sea multilingüe.
- Licencia Apache-2.0: permite uso comercial sin restricciones de atribución más allá de las del modelo base, pero no incluye garantías de calidad ni de aptitud legal.
- Uso legal: el modelo no sustituye a un abogado; la model card lo presenta como asistente y recomienda verificación humana.
- Entrenamiento insuficiente: 40 pasos de GRPO y fusionado de LoRA en FP16 pueden degradar capacidades generales del base; no hay evidencia de que preserve el razonamiento ni el tool calling.
- Contexto: aunque el base soporta 32 768 tokens, en este ajuste no se ha verificado el comportamiento en contextos largos.
- Repo con 0 descargas y 0 likes, creado el 2026-12-30: modelo muy reciente y sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qimmm/legal-assistant-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Ichsan2895/alpaca-gpt4-indonesian
