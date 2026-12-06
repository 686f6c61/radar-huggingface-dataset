# netprojects/Laplace-1-Vector-MLX-bf16

## Resumen

Laplace-1-Vector es un modelo de decisión de 4.112 millones de parámetros desarrollado por Juneo Lab, construido sobre la arquitectura Spark-X2.6-4B. Su función principal no es la generación de texto libre, sino la evaluación de candidatos: recibe un estado, una pregunta y un conjunto de opciones, y devuelve una distribución de probabilidad sobre cada candidato en un único pase forward. Está diseñado para tareas de toma de decisiones en agentes, como determinar quién debe poseer una tarea, quién puede ver qué información, si conviene actuar o preguntar primero, o si un resultado cumple el estándar requerido.

La versión aquí descrita es una conversión a MLX en precisión bf16 realizada por NetProjects (Internet Projects Ltd), no afiliada a Juneo Lab ni a XHToken. Esta build conserva los pesos completos en bf16 y sirve como referencia para el resto de cuantizaciones de la familia (4-bit, 6-bit y 8-bit). El modelo está pensado para ejecutarse en Apple Silicon, junto al agente, manteniendo los datos en la máquina local.

Con 4B parámetros y un tamaño de repositorio de 8,2 GB en bf16, el modelo es adecuado para despliegues on-device en Macs con memoria unificada suficiente. La librería mlx-lm 0.32 o superior soporta la arquitectura `spark2_5` de forma nativa, sin necesidad de `trust_remote_code`. El modelo también puede predecir el siguiente estado de un entorno descrito, lo que lo convierte en una pieza útil para planificación y simulación en sistemas agénticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark-X2.6-4B (transformer, identificador `spark2_5` en mlx-lm) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); existen builds 4-bit, 6-bit y 8-bit de la misma familia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Spark-X2.6-4B, identificada como `spark2_5` en mlx-lm, y es un transformer de 4.112 millones de parámetros. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

La innovación principal del modelo reside en su interfaz de decisión: en lugar de generar texto, el modelo lee los candidatos como letras (A, B, C...) y utiliza los logits del siguiente token correspondientes a esas letras para construir una distribución de probabilidad sobre las opciones. Esta operación se realiza en un único pase forward mediante el helper `score_candidates`, portado a mlx-lm con el mismo prompt que la versión original. El modelo también puede predecir la siguiente observación de un entorno cuando se le proporcionan las reglas del entorno como mensaje de sistema y el estado y la acción como JSON, con el modo thinking desactivado.

## Capacidades

- Evaluación de candidatos: devuelve una distribución de probabilidad sobre hasta 26 opciones etiquetadas por letra en un solo pase forward.
- Toma de decisiones agénticas: determina quién debe poseer una tarea, quién puede ver qué información, si conviene actuar o preguntar primero, o si un resultado cumple el estándar.
- Predicción del siguiente estado: dado un estado, un historial y una acción, predice la siguiente observación del entorno en formato JSON.
- Generación de texto conversacional: puede responder preguntas en lenguaje natural, como se muestra en el ejemplo de la model card sobre cuándo un agente debe devolver una decisión a una persona.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a decisiones dentro de bucles agénticos, aunque no se detalla soporte explícito de multi-step reasoning más allá de la predicción de estados.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo thinking desactivable mediante `enable_thinking=False`; ejecución on-device en Apple Silicon; API compatible con OpenAI a través de `mlx_lm.server`.

## Casos de uso

- Control de acceso y permisos en agentes: el modelo recibe el estado con los permisos del solicitante y la acción propuesta, y devuelve la probabilidad de permitir o denegar. Es adecuado porque evalúa reglas explícitas incluidas en el estado y ofrece una distribución interpretable sobre las opciones.
- Enrutamiento de tareas entre agentes o humanos: dado un estado con la tarea y los candidatos disponibles, el modelo puntúa quién debería poseerla. Útil en sistemas multi-agente donde la asignación debe basarse en reglas y contexto.
- Verificación de resultados contra estándares: el modelo evalúa si un resultado cumple el estándar requerido comparándolo con los criterios incluidos en el estado, lo que permite integrarlo en pipelines de validación automatizada.
- Predicción de transiciones de entorno para planificación: dado un estado y una acción, predice la siguiente observación en JSON. Adecuado para simulaciones ligeras y para que un agente anticipe consecuencias antes de actuar.
- Decisión de escalado a supervisión humana: el modelo puede incluir una opción de "devolver a una persona" o "solicitar más información" entre los candidatos, lo que permite implementar políticas de escalado cuando las apuestas son altas.
- Asistente local de decisiones sensibles a privacidad: al ejecutarse on-device en Apple Silicon con MLX, el modelo mantiene los datos en la máquina, lo que lo hace adecuado para decisiones sobre información que no debe salir del dispositivo.
- Evaluación de cumplimiento normativo en flujos internos: el modelo puede puntuar si una acción propuesta es conforme a las reglas incluidas en el estado, sirviendo como capa de verificación previa a la ejecución.

## Benchmarks y rendimiento

La model card proporciona resultados en JevBench (231 ítems públicos) para las distintas builds de la familia, comparadas con la referencia bf16:

| Build | Tamano | JevBench (231 items) | Misma respuesta top que bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 3,3 GB | 79,2% | 222 / 231 |
| MLX-8bit | 4,4 GB | 79,7% | 229 / 231 |
| MLX-4bit | 2,3 GB | 78,4% | 210 / 231 |
| MLX-bf16 (esta build) | 8,2 GB | 78,8% | referencia |

Además, se verificó la paridad con el modelo original ejecutando el código de Juneo en float32 sobre CPU (Transformers 4.57.1) en 11 prompts, incluido uno de 3.313 tokens. En modo teacher-forced, las builds eligen el mismo siguiente token que el original en el 99,6% (bf16), 98,9% (8-bit), 98,1% (6-bit) y 90,4% (4-bit) de 753 posiciones.

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,2 GB en bf16 (tamaño del repositorio); las builds cuantizadas reducen el requisito a 4,4 GB (8-bit), 3,3 GB (6-bit) y 2,3 GB (4-bit).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; la model card reporta pruebas en un MacBook Pro M5 Max con 128 GB. No se especifican GPUs NVIDIA ni AMD.
- Cabe en consumer GPU: el modelo está orientado a Apple Silicon; en GPUs de consumo NVIDIA no se indica soporte en la información disponible.
- Opciones de despliegue: mlx-lm 0.32 o superior (Python 3.11 o superior), `mlx_lm.generate` para CLI, `mlx_lm.server` para API compatible con OpenAI. Probado con mlx 0.32.4 y mlx-lm 0.32.2. No requiere `trust_remote_code`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laplace-1-Vector MLX-bf16 (esta build) | 4,112B | no disponible | 78,8% | Apache 2.0 | Hugging Face (MLX) |
| Laplace-1-Vector MLX-6bit | 4,112B | no disponible | 79,2% | Apache 2.0 | Hugging Face (MLX) |
| Laplace-1-Vector MLX-8bit | 4,112B | no disponible | 79,7% | Apache 2.0 | Hugging Face (MLX) |
| Laplace-1-Vector MLX-4bit | 4,112B | no disponible | 78,4% | Apache 2.0 | Hugging Face (MLX) |
| Laplace-1-Atlas MLX-6bit (miembro 27B de la familia) | 27B (según model card) | no disponible | no disponible | no disponible | Hugging Face (MLX) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Las probabilidades devueltas son relativas a los candidatos suministrados, no una probabilidad calibrada de ser correcta. No deben interpretarse como confianza absoluta.
- El modelo requiere que las reglas que gobiernan la decisión se incluyan explícitamente en el estado; no infiere políticas implícitas de forma fiable.
- Se recomienda incluir una opción de devolución a una persona o de solicitar más información cuando las apuestas sean altas.
- La build de 4 bits cambia la respuesta top en aproximadamente el 9% de los ítems de JevBench respecto a bf16; para tareas de scoring y ranking se recomiendan las builds de 6 u 8 bits.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación en generación libre, limitaciones de contexto o cobertura idiomática.
- La licencia Apache 2.0 permite uso comercial, pero NetProjects no está afiliada a Juneo Lab ni a XHToken; conviene verificar la licencia del modelo base en su repositorio original.
- El modelo está orientado a Apple Silicon y MLX; no se documenta soporte para otras plataformas de inferencia en la información disponible.
- No se especifican requisitos de contexto máximo ni comportamiento en conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Laplace-1-Vector-MLX-bf16
- Modelo base: https://huggingface.co/JuneoAI/Laplace-1-Vector
- Build 6-bit recomendada: https://huggingface.co/netprojects/Laplace-1-Vector-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Laplace-1-Vector-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Laplace-1-Vector-MLX-4bit
- Miembro 27B de la familia (Atlas MLX 6-bit): https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-6bit
- NetProjects: https://netprojects.com
