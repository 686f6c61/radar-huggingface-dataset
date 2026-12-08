# YuyangZhao/NonCorp-Qwen3.5-4B-Multitask-SFT-SFT-Step80

## Resumen

NonCorp-Qwen3.5-4B-Multitask-SFT-SFT-Step80 es un checkpoint de ajuste fino completo (full-parameter fine-tuning) derivado de Qwen/Qwen3.5-4B, publicado por el usuario YuyangZhao. Forma parte de un experimento de investigación denominado NonCorp, centrado en el entrenamiento de agentes de negociación multitarea mediante aprendizaje por refuerzo. Concretamente, este checkpoint corresponde al paso 80 del optimizador del rol de comprador (buyer) dentro de un pipeline de negociación.

El modelo combina tres tareas supervisadas y de refuerzo: negociación completa entrenada con GRPO (Group Relative Policy Optimization) con una penalización temprana por abandono (early walk-away penalty), predicción de costes y predicción de la respuesta del vendedor. Las dos últimas se entrenan con objetivos supervisados provenientes de un banco de preguntas. El resultado es un modelo de 5.174.964.736 parámetros (aproximadamente 5,2 mil millones, coherente con la designación comercial "4B" del modelo base) con arquitectura qwen3_5 y capacidad image-text-to-text.

La relevancia de esta ficha es limitada pero específica: se trata de un artefacto de investigación reproducible (código fijado a un commit concreto, sumas de verificación SHA-256 publicadas) que documenta un enfoque de RL para negociación automatizada. No es un modelo de propósito general ni cuenta con descargas o validación comunitaria en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text) |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se inicializa desde una revisión fijada del modelo base Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) y se somete a un ajuste fino de parámetros completos. La arquitectura subyacente es la familia qwen3_5, etiquetada en Hugging Face como image-text-to-text, lo que implica capacidad de procesamiento conjunto de imagen y texto, aunque la model card no detalla la composición del dataset multimodal ni el número de tokens de entrenamiento.

El entrenamiento se estructura en tres tareas. La negociación completa se optimiza con GRPO sobre episodios completos, incorporando una penalización por abandono temprano que desincentiva que el agente comprador rompa la negociación antes de tiempo. La predicción de costes y la predicción de la respuesta del vendedor se entrenan con objetivos supervisados extraídos de un banco de preguntas. El código de entrenamiento está fijado al commit 329f34c5517d71c07fed7a42f1f60cd9fc7482d3, y el repositorio incluye un fichero SHA256SUMS con las sumas de verificación de los siete ficheros originales del checkpoint; el SHA-256 de model.safetensors es bb6df974cc02e83e223d360b6a89e8e2c0e27c92e78263aa13b7f7ea3a0f1f85. No se especifican innovaciones de decodificación ni detalles sobre atención lineal o decodificación especulativa.

## Capacidades

- Negociación multiturno en el rol de comprador, entrenada explícitamente con GRPO sobre episodios completos.
- Predicción de costes a partir del contexto de la negociación.
- Predicción de la respuesta del vendedor (modelado del interlocutor).
- Procesamiento image-text-to-text heredado del modelo base qwen3_5, aunque no se documenta su uso en este checkpoint.
- Generación de texto y razonamiento conversacional propios del modelo base Qwen3.5-4B.
- No se documenta soporte explícito de tool calling ni de function calling en la model card.
- No se documenta modo thinking ni capacidades de audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en negociación automática: el checkpoint sirve como referencia reproducible (commit y checksums fijados) para replicar el experimento NonCorp y comparar variantes de entrenamiento GRPO frente a SFT puro.
- Simulación de agentes compradores en entornos de mercado: el modelo puede actuar como contraparte en simulaciones de compra-venta, aprovechando la penalización por abandono temprano para mantener conversaciones hasta la resolución.
- Modelado de interlocutor: la tarea de predicción de respuesta del vendedor permite construir estimadores del comportamiento de la contraparte para planificación estratégica en agentes.
- Predicción de costes en flujos de adquisición: la cabeza supervisada de predicción de costes puede integrarse en pipelines que estimen el coste esperado de una transacción a partir del diálogo.
- Evaluación de técnicas de RL: útil como caso de estudio de GRPO aplicado a tareas de diálogo con recompensas de episodio completo y penalizaciones por terminación prematura.
- Base para ajuste posterior en dominios específicos de negociación (por ejemplo, procurement o venta B2B), partiendo de un modelo ya expuesto a dinámicas de negociación multiturno.
- Docencia y experimentación con modelos multimodales pequeños: con ~5,2 mil millones de parámetros puede ejecutarse en hardware de gama alta de consumo para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 10,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 14-16 GB o más según longitud de contexto.
- Cuantización a 8 bits: ~5,2 GB de pesos; a 4 bits: ~2,6 GB de pesos, más overhead.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 12-16 GB con cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-Multitask-SFT-SFT-Step80 | 5.174.964.736 | no disponible | apache-2.0 | Hugging Face, 0 descargas | Checkpoint de investigación en negociación con GRPO |
| Qwen/Qwen3.5-4B (base) | ~4B (designación comercial) | no disponible | no disponible en la información | Hugging Face | Modelo base multimodal image-text-to-text; propósito general |
| Alternativas de negociación open source | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables directos documentados en la información proporcionada |

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta: no ha sido validado por la comunidad ni sometido a evaluación independiente.
- Es un checkpoint intermedio (paso 80 del optimizador), no necesariamente el estado final ni el mejor del experimento; su rendimiento puede no representar el del entrenamiento completo.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de predicción de costes o respuestas del vendedor, las salidas pueden ser incorrectas sin mecanismo de verificación documentado.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingüe o conversaciones largas.
- La licencia apache-2.0 permite uso comercial, pero el modelo está entrenado para un dominio muy específico (negociación) y no se recomienda su uso en producción fuera de ese ámbito sin evaluación previa.
- El repositorio ocupa 10,4 GB, lo que sugiere pesos en precisión completa; la conversión a cuantizaciones no está provista.
- No hay información sobre el dataset de entrenamiento, su procedencia ni posibles restricciones de uso derivadas de él.

## Enlaces

- Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-Multitask-SFT-SFT-Step80
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Código de entrenamiento (commit fijado): 329f34c5517d71c07fed7a42f1f60cd9fc7482d3 (no se proporciona URL del repositorio en la información disponible)
- Paper, blog o demo: no disponibles.
