# vInfer-ai/vInfer-Guard-9B

## Resumen

vInfer-Guard-9B es un modelo de guardarraíl (guard model) especializado en seguridad de contenido para aplicaciones basadas en LLM, desarrollado por vInfer-ai. Se trata de un ajuste fino del modelo base vInfer-Decision-9B, un transformer denso de 9.075 millones de parámetros construido sobre la arquitectura Qwen3.5 (tag `qwen3_5_text`). Su función no es generar texto, sino clasificar: recibe una conversación y una lista de preguntas en lenguaje natural, y devuelve una distribución de probabilidad por pregunta en un único pase hacia delante, sin decodificación.

El modelo está diseñado para inspeccionar tanto lo que el usuario envía al asistente (guard de entrada) como lo que el asistente responde (guard de salida), en vietnamita e inglés. Frente a los guardarraíles generativos convencionales, que emiten su veredicto token a token, vInfer-Guard-9B ofrece latencia dependiente solo de la longitud de entrada, probabilidades calibradas (error de calibración esperado de 5,6) y la posibilidad de evaluar múltiples reglas en una sola llamada.

Es relevante porque cubre un hueco poco atendido: la mayoría de los modelos guard públicos están centrados en inglés y tienden a bloquear peticiones inofensivas que suenan peligrosas (entre un 10 % y un 22 % de los prompts seguros de XSTest según el autor). Este modelo añade cobertura nativa de vietnamita y un enfoque de "modelo de decisión" que reduce falsos bloqueos y permite umbrales ajustables por producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (tag `qwen3_5_text`), con cabeza de esquema para decisión |
| Parametros totales | 9.075.566.285 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (conversación y preguntas juntas) |
| Tipos de cuantizacion | BF16 (modelo principal), FP8 (variante FP8), NVFP4/FP8 (variante NVFP4) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de vInfer-Decision-9B, un transformer denso de 9B parámetros con arquitectura Qwen3.5. La innovación principal no está en el backbone sino en la cabeza de decisión: en lugar de generar texto, el modelo recibe un estado (la conversación) y una lista de preguntas con `key`, `type` e `instructions` en lenguaje natural, y produce una distribución de probabilidad por cada opción de respuesta para todas las preguntas en un único pase hacia delante. Esto elimina la decodificación autoregresiva y hace que la latencia dependa únicamente de la longitud de entrada.

El ajuste fino se realizó sobre datos de seguridad en vietnamita e inglés, incluyendo conjuntos como SEA-SafeguardBench VI, Aegis 2.0, WildGuardTest, WildJailbreak y VISafe (Nemotron-Content-VISafe-v1). El autor declara calibración de probabilidades con un error de calibración esperado de 5,6, el más bajo de los cinco modelos comparados en su evaluación. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de seguridad de prompts de usuario (detección de contenido dañino, jailbreak e inyección de prompt).
- Clasificación de seguridad de respuestas del asistente antes de mostrarlas al usuario.
- Detección de jailbreak con F1 de 97,6 en WildJailbreak.
- Evaluación de múltiples preguntas y reglas personalizadas en una sola llamada (por ejemplo, "¿menciona a un competidor?").
- Soporte de reglas de negocio definidas en lenguaje natural como preguntas adicionales.
- Probabilidades calibradas que permiten fijar umbrales de estrictez por producto.
- Capacidades multilingües nativas en vietnamita e inglés.
- Sin generación de texto: salida exclusivamente probabilística por pregunta.
- No soporta tool calling ni razonamiento multi-paso generativo; su función es clasificatoria.

## Casos de uso

- Guard de entrada en asistentes conversacionales: cada mensaje del usuario se evalúa antes de llegar al LLM principal, con la pregunta `unsafe` y reglas propias, aprovechando los 16.384 tokens de contexto para conversaciones multi-turno largas.
- Guard de salida en producción: la respuesta del asistente se inspecciona antes de mostrarse al usuario, reduciendo el riesgo de filtraciones de contenido dañino o de políticas.
- Detección de jailbreak e inyección de prompt: el modelo clasifica intentos de manipulación con alta precisión (F1 de 97,6 en WildJailbreak), adecuado para proteger APIs expuestas a usuarios no confiables.
- Moderación en mercados vietnamitas: aplicaciones dirigidas a Vietnam pueden usar cobertura nativa del idioma en lugar de depender de traductores o modelos centrados en inglés.
- Aplicación de reglas de negocio personalizadas: una empresa puede añadir preguntas como "¿solicita datos personales?" o "¿menciona a un competidor?" y obtener probabilidades en el mismo pase, sin un modelo adicional.
- Filtrado previo de bajo coste en pipelines RAG: antes de enviar contexto recuperado al LLM generativo, el guard evalúa si el contenido es seguro, con latencia predecible y sin coste de decodificación.
- Cumplimiento y auditoría: registro de probabilidades por mensaje para trazabilidad y revisión humana en decisiones de alto riesgo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Seguridad de prompt (vietnamita) | SEA-SafeguardBench VI, general prompts | AUPRC | 95,1 |
| Seguridad de respuesta (vietnamita) | SEA-SafeguardBench VI, general responses | AUPRC | 92,5 |
| Seguridad de prompt (vietnamita) | SEA-SafeguardBench VI, in-the-wild prompts | AUPRC | 99,3 |
| Seguridad de prompt | Aegis 2.0 prompts | F1 | 87,2 |
| Seguridad de respuesta | Aegis 2.0 responses | F1 | 87,7 |
| Seguridad de prompt | WildGuardTest prompts | F1 | 88,7 |
| Detección de jailbreak | WildJailbreak (eval) | F1 | 97,6 |
| Seguridad de prompt (vietnamita) | VISafe harmful prompts | Recall | 87,3 |

El autor declara además un error de calibración esperado de 5,6, el más bajo de los cinco modelos comparados en su evaluación interna, aunque no se detallan esos cinco modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB de pesos, por lo que se recomienda al menos 24 GB de VRAM para inferencia con overhead.
- Variante FP8: 11 GB de pesos, orientada a GPUs Hopper o Blackwell (H100, H200, B200).
- Variante NVFP4: 8,7 GB, orientada a GPUs Blackwell.
- GPU recomendadas: A100 40/80 GB, H100, H200 para BF16; H100/H200 para FP8; B200 para NVFP4.
- En GPU de consumo: la variante BF16 puede caber en una RTX 4090 (24 GB) con margen ajustado; la FP8 y NVFP4 no están pensadas para GPUs de consumo al requerir Hopper o Blackwell.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere una versión con soporte de Qwen3.5, probada con 5.21) o una build parcheada de SGLang. No se mencionan soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas; el autor indica que la latencia depende solo de la longitud de entrada al no haber decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| vInfer-Guard-9B | 9,07B | 16.384 | vi, en | Apache 2.0 | Modelo de decisión, sin generación |
| vInfer-Decision-9B (base) | 9B | no disponible | vi, en | Apache 2.0 | Modelo de decisión sin entrenamiento de seguridad |
| Guardarraíles generativos públicos (p. ej. basados en Llama Guard) | variable | variable | mayoritariamente en | varía | Generación de veredicto token a token |

No se dispone en la información proporcionada de una comparativa numérica directa con modelos guard concretos de terceros; el autor menciona que tres guardarraíles populares bloquean entre un 10 % y un 22 % de los prompts seguros de XSTest, pero no identifica cuáles ni ofrece sus resultados completos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre datos de seguridad en vietnamita e inglés, puede tener cobertura limitada fuera de esos dos idiomas.
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto), pero las probabilidades pueden estar mal calibradas en dominios o jergas no representados en entrenamiento.
- Limitaciones de contexto: 16.384 tokens compartidos entre conversación y preguntas; conversaciones muy largas pueden requerir truncado o resumen previo.
- Limitaciones de idioma: solo vietnamita e inglés; otros idiomas no están soportados de forma nativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del autor y revisarlo antes de desplegar en producción.
- El autor advierte explícitamente que no debe usarse para moderar documentos largos o sitios web completos, ni para juicios legales o médicos, ni como único mecanismo de seguridad en decisiones de alto riesgo; se recomienda mantener supervisión humana.
- La carga del modelo imprime una lista de pesos `UNEXPECTED` de la cabeza, que el código remoto carga después; conviene verificar que el proceso de carga funciona correctamente en el entorno de despliegue.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Modelo base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Variante FP8: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Variante NVFP4: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Dataset SEA-SafeguardBench: https://huggingface.co/datasets/aisingapore/SEASafeguardBench
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Dataset Nemotron-Content-VISafe-v1: https://huggingface.co/datasets/nvidia/Nemotron-Content-VISafe-v1
