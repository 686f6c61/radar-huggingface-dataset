# xiongwilee/context-or-weights-qwen3-8b-mlx-4bit

## Resumen

`context-or-weights-qwen3-8b-mlx-4bit` es una conversión a 4 bits (MLX, group size 64) de un ajuste fino con LoRA sobre Qwen/Qwen3-8B, publicado por el usuario xiongwilee. Forma parte del trabajo de investigación *Context, Weights, or Both? How Fine-Tuned Tool Agents Handle Unseen Business Rules*, cuyo objetivo es estudiar si un agente de herramientas ajustado fino debe memorizar reglas de negocio en los pesos o leerlas desde el prompt.

El modelo está entrenado para el siguiente flujo: consultar un registro, leer la regla en un manual proporcionado en el prompt, aplicarla y escribir solo cuando el usuario ha dado su consentimiento. Las tareas son sintéticas, en chino, y cubren un asistente de compras, un asistente de aprendizaje y tareas sencillas de programación.

Es relevante porque aborda de forma empírica la generalización a reglas nunca vistas: con el manual en el prompt, el modelo pasa de un 23,4% a un 52,1% de tareas resueltas frente al Qwen3-8B sin entrenar. Ahora bien, el autor advierte de que los pesos convertidos a 4 bits no se han evaluado en tareas y que las puntuaciones publicadas corresponden al LoRA en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), adaptado con LoRA sobre Qwen/Qwen3-8B; inferencia en MLX |
| Parametros totales | 8B (modelo base Qwen3-8B); recuento de la conversión no verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX); tambien disponibles LoRA y modelo merged en otros repositorios |
| Idiomas soportados | Chino (zh); otros idiomas no probados |
| Licencia | Apache 2.0 (heredada de Qwen3-8B) |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El punto de partida es Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`). Sobre él se aplicó un LoRA de rango 16 y escala 20 en 7 proyecciones de las 36 capas. El entrenamiento usó 300 episodios sintéticos por dominio (900 en total) con reglas constantes y el manual incluido en el prompt, a una tasa de aprendizaje de 1e-5, batch size 4 y 2 épocas (450 pasos), con la pérdida calculada solo sobre los tokens propios del modelo. Todo se ejecutó con MLX en un único Apple M5 Pro. Las tareas fueron redactadas por un asistente de IA y no consta revisión humana de muestras.

Esta versión es una conversión a 4 bits del modelo merged para Apple Silicon. El autor indica que los tensores convertidos se han comparado con el modelo merged en una muestra, pero no se han ejecutado en tareas, y que la cuantización modifica las salidas. Las puntuaciones publicadas se midieron con el LoRA sobre pesos bf16, no con esta cuantización.

## Capacidades

- Generación de texto conversacional en chino, orientada a agentes con uso de herramientas.
- Tool calling mediante un protocolo JSON específico del entrenamiento (`bank/env.py` y `bank/arms.py` del repositorio del proyecto).
- Aplicación de reglas de negocio leídas de un manual incluido en el prompt, manteniendo las reglas fuera de los pesos.
- Flujo de escritura condicionada: solo escribe cuando el usuario ha dado consentimiento.
- Dominios cubiertos en entrenamiento: asistente de compras, asistente de aprendizaje y tareas pequeñas de código.
- Operación en modo no-thinking (los modelos Qwen3 distinguen modos con etiquetas think; este ajuste espera el modo sin razonamiento explícito).
- No se ha medido capacidad general tras el ajuste ni comportamiento fuera de las tareas entrenadas.

## Casos de uso

- Asistente de compras con reglas de negocio en el prompt: el modelo consulta el registro del pedido, lee en el manual la política aplicable (devoluciones, descuentos) y responde sin necesidad de reentrenar cuando cambia la política; adecuado porque las reglas se actualizan en el prompt.
- Automatización de flujos de atención al cliente sujetos a consentimiento: el modelo aplica una regla y solo ejecuta la escritura cuando el usuario acepta, lo que reduce acciones no autorizadas (0 escrituras sin consentimiento en reglas no vistas, frente al 8,3% del modelo base).
- Asistente de aprendizaje con políticas de calificación: lee la rúbrica del manual y genera orientación; los datos publicados muestran un 43,8% de acierto en reglas no vistas en este dominio.
- Tareas pequeñas de programación con reglas internas de estilo o revisión: el modelo lee la guía proporcionada en el prompt y aplica reglas nuevas; 54,7% en reglas no vistas en el dominio de código.
- Prototipado de agentes de herramientas en Apple Silicon: la cuantización 4-bit permite ejecutar el modelo con MLX en un Mac local usando `mlx_lm.chat`, útil para pruebas de concepto.
- Entorno de investigación para estudiar contexto frente a pesos: permite comparar el comportamiento con reglas en el prompt frente a reglas fijadas en el ajuste, base del artículo asociado.
- Evaluación supervisada de escritura correcta: el modelo mejora la tasa de escalado (92,4% con reglas conocidas y manual nuevo) aunque comete más escrituras erróneas en reglas no vistas, por lo que encaja en escenarios con revisión humana.

## Benchmarks y rendimiento

Resultados publicados por el autor (medidos con el LoRA en bf16, no con esta cuantización 4-bit), frente a Qwen3-8B sin entrenar con el mismo prompt:

| Prueba | Sin entrenar | Este ajuste |
|---|---|---|
| Reglas nunca vistas en entrenamiento (192 tareas) | 23,4% | 52,1% |
| Reglas entrenadas sin cambios (288 tareas) | 29,9% | 94,1% |
| Reglas entrenadas con contenido cambiado y manual nuevo (288 tareas) | 28,5% | 92,4% |

Desglose de reglas no vistas por dominio: compras 57,8%, aprendizaje 43,8%, código 54,7%. Cinco semillas de entrenamiento de esta configuración obtuvieron entre 45,8% y 58,9% (media 53,0%); la semilla publicada es la 1001, designada antes de ejecutar las pruebas. No hay datos de rendimiento de esta conversión 4-bit ni benchmarks generales (MMLU, HumanEval, GSM8K no disponibles).

## Requisitos de hardware

- VRAM (o memoria unificada en Apple Silicon) estimada: aproximadamente 4,6-5 GB por el tamaño del repositorio (4,6 GB) en pesos MLX 4-bit.
- Plataforma objetivo: Apple Silicon; el entrenamiento se realizó en un Apple M5 Pro y la librería es MLX.
- GPU compatibles: Apple Silicon (serie M). No hay soporte publicado para GPU NVIDIA con este formato; requeriría otra conversión (por ejemplo, LoRA o merged en bf16).
- Cab en GPU de consumidor: sí, en Mac con memoria unificada suficiente (16 GB o más recomendable por el contexto y el sistema operativo).
- Despliegue: `mlx_lm.chat --model xiongwilee/context-or-weights-qwen3-8b-mlx-4bit`, o carga con la librería MLX-LM; el autor enlaza también versiones LoRA y merged.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas del estudio | Licencia |
|---|---|---|---|---|
| context-or-weights-qwen3-8b-mlx-4bit | 8B (4-bit) | No disponible | 52,1% en reglas no vistas; 94,1% en reglas entrenadas (medido en bf16) | Apache 2.0 |
| Qwen/Qwen3-8B (sin entrenar) | 8B | No disponible en esta ficha | 23,4% en reglas no vistas; 29,9% en reglas entrenadas | Apache 2.0 |
| context-or-weights-qwen3-8b-lora / merged | 8B | No disponible | Misma base que el ajuste; bf16 | Apache 2.0 |

Otras alternativas comparables en tamaño y tarea (agentes de uso de herramientas ajustados con LoRA sobre modelos de 8B) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Falla casi la mitad de las tareas con reglas nuevas (52,1% de acierto); no debe usarse sin supervisión.
- Escribe contenido incorrecto más a menudo que el modelo sin entrenar en reglas no vistas (16,1% frente a 9,9%), en parte porque escribe más.
- No se ha medido la capacidad general tras el ajuste; puede ser peor que el modelo base fuera de las tareas entrenadas.
- Espera el protocolo JSON de herramientas y el system prompt del entrenamiento, y el modo no-thinking; otros conjuntos de herramientas, idiomas y documentos largos de políticas no se han probado.
- Las tareas de entrenamiento las redactó un asistente de IA sin registro de revisión humana.
- Los pesos 4-bit no se han evaluado en tareas y la cuantización cambia las salidas; las puntuaciones publicadas son del LoRA en bf16.
- Entrenamiento exclusivamente en chino; el multilingüismo no está validado.
- Licencia Apache 2.0 permitida para uso comercial según la licencia del modelo base Qwen3-8B, pero el autor recomienda no desplegarlo en producción sin supervisión dado el rendimiento en reglas no vistas.

## Enlaces

- Hugging Face: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-mlx-4bit
- Version LoRA: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-lora
- Version merged: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-merged
- Repositorio del proyecto (privado, según el autor): https://github.com/xiongwilee/context-or-weights
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Contacto del autor: xiongwilee@foxmail.com
