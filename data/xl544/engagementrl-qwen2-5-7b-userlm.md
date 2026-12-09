# xl544/engagementrl-qwen2.5-7b-userlm

## Resumen

EngagementRL tutor es un ajuste fino de Qwen2.5-7B-Instruct orientado a la tutoría matemática multi-turno. Lo desarrolla el usuario xl544 y se entrena mediante aprendizaje por refuerzo con GRPO, donde el modelo actúa como tutor de un estudiante simulado (UserLM-8b) que puede perder el interés y abandonar la conversación. La recompensa combina el aprendizaje del estudiante evaluado turno a turno (anulada en los turnos donde el tutor revela la respuesta) con un término de engagement que mide la probabilidad de que el estudiante permanezca en la conversación, con un peso w = 0.25.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct y hereda su ventana de contexto y su tokenizador, además de su plantilla de chat estándar. Los problemas de entrenamiento provienen del dataset Big-Math. El checkpoint publicado corresponde al paso 260, seleccionado por mejor recompensa de validación.

Es relevante como ejemplo de aplicación de RL multi-turno a tareas pedagógicas: en lugar de optimizar solo la corrección de la respuesta final, el entrenamiento premia la calidad de la interacción sostenida y penaliza la revelación prematura de soluciones. El repositorio tiene un tamaño de 15,2 GB y un volumen de descargas muy bajo (1 descarga, 0 likes en el momento de la consulta), lo que indica que se trata de un artefacto de investigación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajustado con GRPO sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7B (aproximado, heredado del modelo base); el campo safetensors del repo indica 333.312, dato inconsistente con el modelo base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser compatible con transformers y vLLM, admite las cuantizaciones habituales de esos runtimes |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por RL de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención causal estándar y RoPE. No se introducen cambios arquitectónicos: el entrenamiento modifica únicamente los pesos mediante GRPO (Group Relative Policy Optimization), un algoritmo de RL sin modelo crítico que estima ventajas relativas dentro de grupos de respuestas muestreadas. El escenario es multi-turno: el tutor interactúa con UserLM-8b, un modelo que simula un estudiante con probabilidad de abandono, y la recompensa se calcula por turno.

La señal de recompensa tiene dos componentes. La primera mide el aprendizaje del estudiante y se anula en los turnos en los que el tutor entrega la respuesta directamente, lo que desincentiva el atajo de resolver el problema en lugar de guiar. La segunda es un término de engagement basado en la probabilidad de que el estudiante permanezca en la conversación, ponderado con w = 0.25. Los problemas proceden de Big-Math. El checkpoint publicado es el paso 260, elegido por mejor recompensa de validación. El prompt de sistema usado en entrenamiento se distribuye en el archivo `teacher_prompt.jinja`, con campos `problem` y, opcionalmente, `reference_solution`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Qwen2.5.
- Tutoría matemática guiada: descompone problemas y conduce al estudiante sin revelar la solución de forma prematura.
- Razonamiento matemático paso a paso sobre problemas de nivel variable (dataset Big-Math).
- Mantenimiento del engagement: el entrenamiento optimiza explícitamente la probabilidad de que el interlocutor continúe la conversación.
- Adaptación a un rol de sistema configurable mediante `teacher_prompt.jinja` con problema y solución de referencia opcional.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (aunque el modelo base lo soporta, no se confirma que se conserve tras el ajuste).
- Capacidades de agente multi-paso: no documentadas de forma específica; el comportamiento multi-turno está orientado a diálogo tutor-estudiante.
- Capacidades multilingües: no disponibles en la informacion proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Tutoría matemática interactiva: el modelo conduce sesiones multi-turno con un estudiante humano o simulado, planteando preguntas guía y evitando dar la respuesta final, gracias al entrenamiento con recompensa que penaliza la revelación directa.
- Evaluación de sistemas pedagógicos: sirve como tutor de referencia para comparar estrategias de andamiaje y medir retención del estudiante en experimentos de investigación educativa.
- Generación de diálogos sintéticos de tutoría: puede producir conversaciones etiquetadas para entrenar o evaluar otros modelos educativos, usando `teacher_prompt.jinja` para fijar el problema y la solución de referencia.
- Simulación de aulas para investigación en RL: al estar entrenado contra un estudiante simulado, encaja en pipelines que estudian recompensas compuestas (aprendizaje más engagement) en entornos multi-turno.
- Asistente de refuerzo en plataformas de aprendizaje: integrado vía vLLM o TGI, puede ofrecer pistas graduadas en lugar de soluciones, reduciendo la dependencia del estudiante de la respuesta directa.
- Prototipado de agentes conversacionales con recompensa de retención: el término de engagement es reutilizable como referencia para diseñar métricas de permanencia en productos conversacionales.
- Fine-tuning posterior: al ser un checkpoint transformers estándar sobre Qwen2.5-7B-Instruct, sirve como punto de partida para ajustes con SFT o DPO en dominios educativos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el criterio de selección del checkpoint (mejor recompensa de validación en el paso 260) y el peso del término de engagement (w = 0.25), sin métricas como MMLU, GSM8K o HumanEval.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 14-15 GB para los pesos de 7B, más overhead de KV cache; en la práctica, 16-24 GB según longitud de contexto y batch.
- Cuantización a 8 bits: en torno a 7-8 GB de pesos; a 4 bits (GGUF/AWQ/GPTQ), en torno a 4-5 GB.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S o A10G para despliegue con concurrencia; una RTX 4090 (24 GB) es suficiente para inferencia en fp16 con batch pequeño.
- Consumer GPU: cabe en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización a 4 u 8 bits.
- Despliegue: transformers (librería declarada), vLLM (indicado en la model card), text-generation-inference (tag del repo) y, previsiblemente, llama.cpp/Ollama tras conversión a GGUF, aunque no se distribuyen pesos GGUF en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EngagementRL tutor (este modelo) | 7B | No disponible | Tutoría matemática multi-turno con RL (GRPO) | No disponible | Hugging Face, 1 descarga |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | Instrucción generalista | No disponible en esta ficha | Hugging Face, ampliamente distribuido |
| UserLM-8b | 8B | No disponible | Simulación de estudiante en el entrenamiento | No disponible | Referenciado en la model card |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para este checkpoint ni métricas comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor; el modelo base Qwen2.5 tiene sus propios términos que conviene verificar por separado.
- Idiomas no declarados: el comportamiento fuera del inglés (idioma presumible del dataset Big-Math) no está documentado.
- Riesgo de alucinación matemática: al ser un ajuste por RL sobre un modelo de 7B, puede producir pasos incorrectos o soluciones plausibles pero falsas, especialmente en problemas fuera de la distribución de Big-Math.
- Sesgos del dataset: los problemas de Big-Math y el estudiante simulado UserLM-8b condicionan el estilo de tutoría; el modelo puede comportarse de forma poco natural con estudiantes reales con ritmos o niveles distintos.
- Dependencia del prompt de sistema: el rendimiento esperado asume el uso de `teacher_prompt.jinja` con los campos `problem` y `reference_solution`; otros prompts pueden degradar el comportamiento entrenado.
- Dato inconsistente en safetensors: el campo de parámetros totales del repo (333.312) no concuerda con un modelo de 7B, lo que sugiere un problema de metadatos o de conversión; conviene validar la integridad de los pesos antes de desplegar.
- Madurez baja: 1 descarga y 0 likes indican ausencia de validación comunitaria; no se recomienda para producción sin evaluación propia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en tareas estándar de matemáticas o tutoría.
- Contexto no documentado: aunque herede la ventana de Qwen2.5-7B-Instruct, no se especifica en la información disponible ni se ha validado tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xl544/engagementrl-qwen2.5-7b-userlm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset Big-Math: no disponible en la informacion proporcionada (sin enlace directo en la model card)
- UserLM-8b (estudiante simulado): no disponible en la informacion proporcionada (sin enlace directo en la model card)
- Paper o blog del método EngagementRL: no disponible en la informacion proporcionada
