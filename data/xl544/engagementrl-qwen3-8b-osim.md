# xl544/engagementrl-qwen3-8b-osim

## Resumen

EngagementRL tutor es un ajuste fino de Qwen3-8B desarrollado por el usuario xl544, presentado en el paper "Optimizing Tutor LLMs for Pedagogy While Maintaining Student Engagement". El modelo está especializado en tutoría matemática multi-turno: durante el entrenamiento actuó como tutor de un estudiante simulado (OSIM-8b) con una persona desinteresada, capaz de perder el interés y abandonar la conversación. El objetivo es optimizar simultáneamente el aprendizaje del alumno y su permanencia en el diálogo.

El ajuste se realizó con aprendizaje por refuerzo multi-turno mediante GRPO, partiendo de Qwen3-8B. La recompensa combina una señal de aprendizaje evaluada turno a turno (anulada cuando el tutor revela directamente la solución) con un término de engagement basado en la probabilidad de que el estudiante simulado continúe la conversación, con un peso de engagement w = 1. Los problemas de entrenamiento provienen de OpenR1-Math y el checkpoint publicado corresponde al paso 160, el de mejor recompensa de validación.

Es relevante para quienes investigan alineación pedagógica de LLM y RL multi-turno con usuarios simulados, ya que propone una receta concreta (GRPO + estudiante simulado con persona + recompensa compuesta) para un problema poco tratado: que un tutor matemáticamente correcto mantenga enganchado al alumno sin regalarle la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con RL (GRPO) |
| Parametros totales | 8B (heredados de Qwen/Qwen3-8B; el dato de safetensors del repo, 308.224, no corresponde al recuento de parámetros del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Metodo de entrenamiento | RL multi-turno con GRPO, estudiante simulado OSIM-8b, peso de engagement w = 1 |
| Checkpoint | paso 160 (mejor recompensa de validación) |
| Dataset de problemas | OpenR1-Math |
| Thinking mode | desactivado en entrenamiento; usar `enable_thinking=False` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros, y se ajusta con GRPO en un entorno multi-turno. En cada episodio, el modelo tutora a un estudiante simulado (OSIM-8b) con persona desinteresada que puede abandonar la conversación. La recompensa tiene dos componentes: una señal de aprendizaje juzgada por turno, que se anula en los turnos donde el tutor entrega la respuesta directamente, y un término de engagement que estima la probabilidad de que el estudiante permanezca en el diálogo. El peso del término de engagement es w = 1.

Los problemas de entrenamiento se extraen de OpenR1-Math. El checkpoint publicado es el del paso 160, seleccionado por mejor recompensa de validación. El prompt de sistema empleado en entrenamiento se distribuye en el repositorio como `teacher_prompt.jinja`, con campos para `problem` y, opcionalmente, `reference_solution`. El razonamiento extendido (thinking) estuvo desactivado durante el entrenamiento, por lo que en inferencia debe pasarse `enable_thinking=False` a la plantilla de chat.

## Capacidades

- Tutoría matemática multi-turno: guía paso a paso en problemas de matemáticas manteniendo el diálogo a lo largo de varios turnos.
- Pedagogía orientada al engagement: el entrenamiento con recompensa de permanencia favorece estrategias que evitan que el alumno abandone.
- Restricción aprendida de no revelar la solución: la recompensa se anula cuando el tutor da la respuesta directamente, lo que moldea el comportamiento hacia pistas y preguntas guía.
- Generación de texto conversacional en formato chat mediante plantilla de Qwen3.
- Integración con `transformers` y vLLM, y compatibilidad con text-generation-inference y endpoints compatibles.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso autónomo: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Thinking mode: desactivado en entrenamiento; no se recomienda su uso en inferencia.

## Casos de uso

- Tutoría matemática conversacional: el modelo conduce diálogos de varios turnos sobre problemas de OpenR1-Math, ofreciendo pistas graduadas en lugar de la solución, gracias a la recompensa que penaliza revelar la respuesta.
- Plataformas de refuerzo educativo con retención: al haberse optimizado con un término de engagement, es adecuado para entornos donde el abandono del alumno es un coste relevante y se busca mantener la conversación activa.
- Evaluación de estrategias pedagógicas: sirve como referencia para comparar tácticas de tutoría (preguntas socráticas frente a explicaciones directas) en experimentos controlados con estudiantes simulados.
- Investigación en RL multi-turno: el checkpoint y la receta (GRPO, estudiante simulado, recompensa compuesta) son un punto de partida reproducible para estudiar pesos de engagement y señales de aprendizaje.
- Generación de diálogos sintéticos de tutoría: puede producir conversaciones etiquetadas como material de entrenamiento para otros modelos educativos, con control del prompt de sistema vía `teacher_prompt.jinja`.
- Asistente de estudio integrado en aplicaciones de chat: desplegable con vLLM o TGI detrás de una API compatible con endpoints, con thinking desactivado para respuestas directas y latencia controlada.
- Análisis de comportamiento de abandono: el modelo permite simular interacciones con perfiles de alumno desinteresado y estudiar en qué turnos se pierde el interés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el criterio de selección del checkpoint (mejor recompensa de validación en el paso 160) y el peso de engagement w = 1, sin cifras de MMLU, GSM8K, HumanEval ni métricas pedagógicas.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, aproximadamente 16 GB de pesos más caché KV y overhead, en torno a 20-24 GB para contexto moderado; en cuantización de 8 bits, unos 8-10 GB; en 4 bits, unos 5-6 GB (estimaciones a partir del tamaño de 8B, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB u 80 GB y H100 para servicio concurrente con contexto largo; L40S o RTX 6000 Ada para despliegue de una sola GPU; RTX 4090 (24 GB) viable en bf16 con contexto limitado o en cuantización.
- Consumer GPU: cabe en RTX 4090 y RTX 3090 en bf16 con contexto moderado; en GPUs de 12-16 GB requiere cuantización de 8 o 4 bits.
- Despliegue: `transformers` (con `enable_thinking=False` en la plantilla de chat), vLLM, text-generation-inference y endpoints compatibles; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no incluidas en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EngagementRL tutor (este) | 8B | no disponible | Tutoría matemática con RL multi-turno y engagement | no disponible | Hugging Face (132 descargas) |
| Qwen/Qwen3-8B | 8B | no disponible | Modelo generalista base | no disponible | Hugging Face |
| OSIM-8b (estudiante simulado) | 8B | no disponible | Estudiante simulado con persona desinteresada | no disponible | Referenciado en el paper |
| Modelos de tutoría matemática de propósito general | no disponible | no disponible | Tutoría sin RL específico de engagement | no disponible | no disponible |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado solo con problemas de OpenR1-Math y para tutoría matemática; el rendimiento fuera de ese dominio no está documentado.
- Thinking desactivado: usar la etiqueta de razonamiento o el modo thinking puede degradar el comportamiento, ya que no se entrenó con él.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Idiomas no declarados: no hay garantía de calidad fuera del idioma o idiomas usados en el entrenamiento.
- Riesgo de alucinación matemática: como todo LLM de 8B, puede producir pasos incorrectos; la recompensa pedagógica no garantiza corrección formal.
- Dependencia del prompt de sistema: el comportamiento esperado requiere usar `teacher_prompt.jinja` con `problem` y, opcionalmente, `reference_solution`; otros prompts pueden alterar la política aprendida.
- Sesgos: no documentados en la información disponible; el estudiante simulado incorpora una persona concreta (desinteresada), lo que puede sesgar el estilo de tutoría hacia ese perfil.
- Métricas ausentes: sin benchmarks públicos ni evaluación con estudiantes reales, la eficacia pedagógica no está cuantificada.
- Madurez y soporte: 132 descargas y 0 likes; proyecto de investigación sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xl544/engagementrl-qwen3-8b-osim
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper referenciado: "Optimizing Tutor LLMs for Pedagogy While Maintaining Student Engagement" (no se proporciona URL en la información disponible)
- Dataset de problemas: OpenR1-Math (no se proporciona URL en la información disponible)
- Estudiante simulado OSIM-8b: no se proporciona URL en la información disponible
