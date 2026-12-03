# TahiraAbbas/qwen2.5-0.5b-customer-support-assistant

## Resumen

TahiraAbbas/qwen2.5-0.5b-customer-support-assistant es un ajuste fino (fine-tuning) supervisado del modelo Qwen/Qwen2.5-0.5B-Instruct, desarrollado por la usuaria TahiraAbbas y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en la generación de respuestas de atención al cliente: cancelaciones de pedidos, reembolsos, facturación y gestión de cuentas. Se entrenó sobre el dataset Bitext-customer-support-llm-chatbot-training-dataset con un esquema de instrucción-respuesta sencillo.

Con 494 millones de parámetros (0,5B), es un modelo decoder-only de la familia Qwen2.5, diseñado para tareas de generación de texto causal. Su reducido tamaño lo hace apto para despliegues con recursos limitados, CPU o GPU de gama de entrada, aunque su ventana de contexto efectiva en el ajuste fino se limitó a 256 tokens. La relevancia actual radica en su utilidad como componente ligero de primera línea en sistemas de soporte automatizado, donde puede generar borradores de respuesta o clasificar intenciones antes de derivar a un modelo mayor o a un agente humano.

El modelo está orientado exclusivamente al inglés y no incorpora datos de entrenamiento multilingües adicionales más allá de los del modelo base. Su licencia permisiva y su compatibilidad con text-generation-inference y endpoints lo convierten en una opción práctica para prototipos y despliegues de bajo coste en dominios de atención al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, AutoModelForCausalLM) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento se realizó con max sequence length de 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, pero no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5, con 494 millones de parámetros, ajustado mediante Causal Language Modeling (CLM) sobre pares instrucción-respuesta de atención al cliente. El entrenamiento se realizó durante 2 épocas con un batch efectivo de 16 (per_device_train_batch_size=4, gradient_accumulation_steps=4), learning rate de 2e-5 con warmup lineal (warmup_ratio=0.05) y weight decay de 0.01. La longitud máxima de secuencia durante el ajuste fue de 256 tokens, lo que limita la ventana práctica de entrenamiento aunque el modelo base Qwen2.5 soporta contextos mayores.

El dataset utilizado es bitext/Bitext-customer-support-llm-chatbot-training-dataset, dividido en 90% entrenamiento y 10% validación. La plantilla de prompt empleada es `### Instruction:\n{instruction}\n\n### Response:\n{response}` seguida de la etiqueta de fin de turno del modelo base. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales más allá del ajuste supervisado sobre el modelo Instruct de partida. Tampoco se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen en Bitext.

## Capacidades

- Generación de texto conversacional orientado a atención al cliente: respuestas a consultas sobre cancelaciones, reembolsos, facturación y gestión de cuentas.
- Generación de borradores de respuesta estructurados siguiendo la plantilla instrucción-respuesta.
- Comprensión de instrucciones en inglés dentro del dominio de soporte al cliente.
- Compatibilidad con pipelines de transformers y text-generation-inference.
- No se documenta soporte de tool calling ni function calling específico en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Generación de borradores de respuesta en atención al cliente: el modelo puede producir respuestas iniciales a consultas frecuentes (reembolsos, cancelaciones, facturación) que un agente humano revisa y envía, reduciendo el tiempo de primera respuesta.
- Clasificación y enrutamiento de intenciones: dado su tamaño reducido, puede desplegarse como primer filtro para identificar el tipo de consulta (pedido, pago, cuenta) antes de derivar a un modelo mayor o a un agente especializado.
- Asistente de autoservicio en portales web: integrado en un chat de soporte, puede resolver consultas de bajo riesgo con respuestas estructuradas y derivar casos complejos a un humano.
- Generación de respuestas en correo electrónico de soporte: el modelo puede redactar borradores de correo para consultas repetitivas, con revisión humana antes del envío.
- Prototipado rápido de sistemas de soporte: su licencia Apache 2.0 y su tamaño permiten experimentar en local o en CPU sin costes de infraestructura elevados.
- Aumento de datos para entrenamiento: puede generar variaciones de respuestas de soporte para ampliar datasets de entrenamiento de modelos mayores, siempre con revisión y filtrado.
- Despliegue en entornos con recursos limitados: al tener menos de 500M de parámetros, puede ejecutarse en GPU de gama de entrada o incluso en CPU para volúmenes bajos de peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes), más overhead de activaciones y caché KV, lo que sitúa el consumo típico en torno a 1,5-2,5 GB según longitud de secuencia y batch.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,5-1 GB para los pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con batches pequeños; RTX 3060, RTX 4060, RTX 4090, A100, H100 son válidas. También puede ejecutarse en CPU para volúmenes bajos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference (TGI, según tags del repo), endpoints compatibles de Hugging Face. No se documentan variantes GGUF para llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TahiraAbbas/qwen2.5-0.5b-customer-support-assistant | 494M | Entrenado a 256 tokens; contexto base no documentado | Apache 2.0 | Hugging Face | Fine-tuning específico para soporte al cliente en inglés |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 tokens (según especificaciones de Qwen2.5) | Apache 2.0 | Hugging Face | Modelo generalista; no especializado en soporte |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según especificaciones de Qwen2.5) | Apache 2.0 | Hugging Face | Mayor capacidad general, más recursos necesarios |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face | Alternativa generalista de tamaño similar, no especializada |

## Limitaciones y advertencias

- Sesgos: las respuestas reflejan los patrones del dataset Bitext de atención al cliente, que puede contener sesgos de dominio, estilo y cobertura limitada a ciertos tipos de consultas.
- Riesgo de alucinación: el modelo puede inventar políticas específicas de empresa (ventanas de devolución exactas, números de teléfono, condiciones) si no se le proporciona contexto mediante RAG o reglas de sistema, tal como advierte la propia model card.
- Limitación de contexto: el ajuste fino se realizó con secuencias de 256 tokens, lo que puede degradar el rendimiento en conversaciones multi-turno largas aunque el modelo base soporte contextos mayores.
- Idioma: solo se documenta inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache 2.0, por lo que no hay restricciones adicionales documentadas.
- Alto riesgo: no apto para tareas médicas, legales o financieras, ni para acciones autónomas de alto impacto sin revisión humana, según la model card.
- Datos de entrenamiento limitados: solo 2 épocas sobre un dataset específico, sin documentación de número de tokens ni de técnicas de alineación adicionales; el rendimiento en dominios fuera del soporte al cliente puede ser pobre.
- Sin benchmarks publicados: no hay métricas objetivas de calidad que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TahiraAbbas/qwen2.5-0.5b-customer-support-assistant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
