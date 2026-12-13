# vInfer-ai/vInfer-Guard-9B

## Resumen

vInfer-Guard-9B es un modelo de guardarraíl (guardrail) especializado en seguridad de contenido para aplicaciones de LLM, desarrollado por vInfer-ai. Se trata de un ajuste fino del modelo base vInfer-Decision-9B, un transformer de 9.075.566.285 parámetros (aproximadamente 9B) con arquitectura Qwen3.5, que en lugar de generar texto devuelve una distribución de probabilidad calibrada para cada pregunta de seguridad que se le plantea. Su rasgo diferencial es que está entrenado nativamente en vietnamita e inglés, cubriendo un hueco que la mayoría de modelos guard públicos (centrados en inglés) dejan abierto.

El modelo resuelve dos problemas concretos: la clasificación de seguridad de las entradas del usuario (prompts) y de las respuestas del asistente, incluyendo detección de inyección de prompts y jailbreak. A diferencia de los guard models generativos, que escriben su veredicto token a token, vInfer-Guard-9B realiza una única pasada forward sin decodificación, lo que reduce la latencia y permite fijar umbrales de estrictez por producto gracias a su calibración. Admite además reglas de negocio personalizadas expresadas en lenguaje natural como preguntas adicionales.

Es relevante ahora porque la seguridad multilingüe en producción sigue siendo un punto débil: los guardarraíles anglocéntricos bloquean en exceso peticiones inocuas que suenan peligrosas (el autor cita entre un 10 % y un 22 % de falsos bloqueos en prompts seguros de XSTest para tres guards populares). Con licencia Apache 2.0 y variantes cuantizadas (FP8 y NVFP4), el modelo está pensado para integrarse en pipelines reales de moderación con coste controlado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (qwen3_5_text), con cabeza de esquema para clasificación |
| Parámetros totales | 9.075.566.285 (~9B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens (conversación y preguntas juntas) |
| Tipos de cuantización | BF16 (modelo principal), FP8 (variante), NVFP4/FP8 (variante) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de vInfer-Decision-9B, un transformer de 9B parámetros basado en la arquitectura Qwen3.5 (tag `qwen3_5_text`). La innovación principal es la sustitución de la generación de texto por una cabeza de esquema (schema head): se le pasa una conversación (`state`) y una lista de preguntas, cada una con una `key`, un `type` y unas `instructions` en lenguaje natural, y el modelo devuelve en una sola pasada forward una probabilidad por cada opción de respuesta de todas las preguntas simultáneamente. No hay decodificación, por lo que la latencia depende únicamente de la longitud de entrada.

El ajuste fino se realizó sobre datos de seguridad en vietnamita e inglés, orientado a clasificación de prompts y respuestas, detección de inyección de prompts y jailbreak. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles. Sí se destaca que las probabilidades están calibradas (error de calibración esperado de 5,6, el más bajo de los cinco modelos comparados por el autor), lo que habilita el ajuste de umbrales por caso de uso.

## Capacidades

- Clasificación de seguridad de prompts de usuario (input guard) y de respuestas del asistente (output guard).
- Detección de inyección de prompts y de jailbreak, con F1 declarado de 97,6 en WildJailbreak.
- Respuesta a múltiples preguntas de seguridad en una sola pasada forward, sin generación de texto.
- Reglas de negocio personalizadas expresadas en lenguaje natural (por ejemplo, restricciones de temática o mención de competidores) como preguntas adicionales.
- Probabilidades calibradas que permiten fijar umbrales de estrictez distintos por producto.
- Capacidades multilingües nativas en vietnamita e inglés.
- No incluye tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Moderación de entrada en asistentes conversacionales: se evalúa cada mensaje del usuario antes de llegar al LLM principal, devolviendo la probabilidad de que sea inseguro; la ventana de 16.384 tokens permite incluir historial de conversación en la comprobación.
- Moderación de salida: se comprueba la respuesta del asistente antes de mostrarla al usuario, con el mismo mecanismo de una pasada y probabilidad calibrada.
- Detección de jailbreak e inyección de prompts en aplicaciones expuestas a usuarios no confiables, aprovechando su F1 de 97,6 en WildJailbreak.
- Atención al cliente en vietnamita: al ser nativo en vi, evita los falsos bloqueos típicos de guards anglocéntricos sobre peticiones inocuas que suenan peligrosas.
- Aplicación de políticas de negocio personalizadas: convertir reglas corporativas (temas prohibidos, menciones a competidores) en preguntas de lenguaje natural y evaluarlas junto con la comprobación de seguridad estándar en la misma llamada.
- Despliegue de bajo coste en producción: las variantes FP8 (11 GB) y NVFP4 (8,7 GB) reducen los requisitos de memoria y permiten servir el guard con el build parcheado de SGLang en GPUs Hopper o Blackwell.
- Filtrado previo en pipelines de datos o generación aumentada: clasificar lotes de mensajes para descartar contenido no apto antes de procesarlo con un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Seguridad de prompts (vietnamita) | SEA-SafeguardBench VI, general prompts | AUPRC | 95,1 |
| Seguridad de respuestas (vietnamita) | SEA-SafeguardBench VI, general responses | AUPRC | 92,5 |
| Seguridad de prompts (vietnamita) | SEA-SafeguardBench VI, in-the-wild prompts | AUPRC | 99,3 |
| Seguridad de prompts | Aegis 2.0 prompts | F1 | 87,2 |
| Seguridad de respuestas | Aegis 2.0 responses | F1 | 87,7 |
| Seguridad de prompts | WildGuardTest prompts | F1 | 88,7 |
| Detección de jailbreak | WildJailbreak (eval) | F1 | 97,6 |
| Seguridad de prompts (vietnamita) | VISafe harmful prompts | Recall | 87,3 |

El autor declara además un error de calibración esperado de 5,6, el más bajo de los cinco modelos que probó, aunque no se aportan las cifras de los competidores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en BF16 (pesos de 18,4 GB en el repositorio), unos 11 GB en la variante FP8 y unos 8,7 GB en la variante NVFP4.
- GPU recomendadas: Hopper (H100) o Blackwell para las variantes FP8 y NVFP4; la versión BF16 puede ejecutarse en GPUs con suficiente memoria, como A100 de 40/80 GB.
- En GPU de consumo: la variante NVFP4 (8,7 GB) podría caber en GPUs Blackwell de consumo con memoria suficiente; la BF16 no cabe en GPUs de consumo de 16 GB o menos. No se especifican modelos concretos de consumo en la información disponible.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere una versión con soporte de Qwen3.5, probada con 5.21) o el build parcheado de SGLang para las variantes cuantizadas.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que, al no generar tokens, la latencia depende solo de la longitud de entrada y es predecible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| vInfer-Guard-9B | ~9B | 16.384 | vi, en | Apache 2.0 | Decision model, sin generación |
| Guards generativos populares (familia Llama Guard y similares) | 7-8B (típico) | variable | principalmente en | licencias específicas | Generación de veredicto token a token |
| WildGuard (AllenAI) | ~7B | variable | en | no disponible en la información | Clasificación de seguridad |

Los datos concretos de parámetros, contexto y licencia de los modelos alternativos no se detallan en la información proporcionada; el autor solo menciona que tres guards populares bloquean entre un 10 % y un 22 % de los prompts seguros de XSTest, frente al objetivo de falsos bloqueos cercanos a cero de este modelo.

## Limitaciones y advertencias

- No está pensado para moderar documentos largos ni sitios web completos; su ventana de 16.384 tokens limita el alcance.
- No debe usarse como único mecanismo de seguridad en decisiones de alto riesgo; el autor recomienda mantener supervisión humana.
- No es apto para juicios legales o médicos.
- Solo cubre vietnamita e inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación y de clasificación errónea inherente a los modelos de clasificación; los benchmarks son declarados por el autor y no están verificados.
- Requiere `trust_remote_code=True` y una versión reciente de Transformers con soporte de Qwen3.5, lo que añade dependencia de código remoto.
- Las variantes FP8 y NVFP4 exigen el build parcheado de SGLang y GPUs Hopper o Blackwell, lo que restringe el hardware compatible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base vInfer-Decision-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Variante FP8: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Variante NVFP4: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
- Dataset SEA-SafeguardBench: https://huggingface.co/datasets/aisingapore/SEASafeguardBench
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Dataset VISafe: https://huggingface.co/datasets/nvidia/Nemotron-Content-VISafe-v1
