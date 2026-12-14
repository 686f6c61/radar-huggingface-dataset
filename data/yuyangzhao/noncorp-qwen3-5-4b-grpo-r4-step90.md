# YuyangZhao/NonCorp-Qwen3.5-4B-GRPO-R4-Step90

## Resumen

NonCorp-Qwen3.5-4B-GRPO-R4-Step90 es un ajuste fino del modelo multimodal Qwen3.5-4B desarrollado por el usuario YuyangZhao, entrenado mediante aprendizaje por refuerzo con el algoritmo GRPO (Group Relative Policy Optimization) para tareas de negociacion simulada. El modelo actua como "comprador" en un escenario de regateo contra un vendedor fijo implementado con Qwen3.5-27B, y aprende a cerrar acuerdos bajo un limite presupuestario estricto sin supervision auxiliar sobre los costes o las intenciones del vendedor.

El checkpoint corresponde al paso 90 del optimizador dentro del experimento denominado NonCorp GRPO R4. Se inicializa desde Qwen3.5-4B, un transformer multimodal con capacidad image-text-to-text, y conserva su tokenizador y plantilla de chat. El interes de este modelo es acotado: no es un modelo de proposito general, sino una pieza de investigacion sobre conducta emergente en negociacion multi-turno mediante RL, publicada bajo licencia Apache 2.0.

Con 5.174.964.736 parametros segun los metadatos del Hub y un repositorio de 10,4 GB en safetensors, el modelo esta pensado para reproducir y analizar el comportamiento de un agente negociador entrenado con rollouts sincronos y recompensas que penalizan terminar sin acuerdo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), variante image-text-to-text |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion posterior con herramientas estandar (no verificada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. Sobre esa base se aplica un ajuste fino con GRPO, un algoritmo de aprendizaje por refuerzo sin critico que compara grupos de respuestas completas para estimar la ventaja relativa de cada trayectoria. En este caso, cada grupo GRPO compara ocho negociaciones completas dentro del mismo escenario, con rollouts sincronos contra un vendedor fijo basado en Qwen3.5-27B.

La funcion de recompensa incorpora una penalizacion explicita por terminar la negociacion sin acuerdo, lo que empuja al modelo hacia el cierre de tratos dentro de un limite presupuestario duro. El autor indica que el comprador no recibio supervision auxiliar para predecir el coste del vendedor ni su siguiente movimiento, de modo que cualquier conducta de modelado del oponente es emergente. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Negociacion multi-turno simulada: el modelo esta entrenado para conducir un regateo completo con un vendedor, emitiendo acciones en formato JSON segun el prompt NonCorp.
- Razonamiento bajo restricciones: opera con un limite presupuestario duro y una penalizacion por no alcanzar acuerdo.
- Procesamiento image-text-to-text heredado de la base Qwen3.5-4B (segun los tags del Hub), aunque el entrenamiento GRPO se centra en texto y accion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: si, en el dominio acotado de la negociacion por turnos.
- Capacidades multilingues: no disponibles.
- Modo thinking: el autor recomienda desactivar las etiquetas think para la evaluacion original, lo que implica que la base soporta dicho modo pero el ajuste se realizo con el pensamiento desactivado.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: reproducir el experimento NonCorp GRPO R4 y analizar como evoluciona la politica del comprador en el paso 90 frente a checkpoints anteriores.
- Estudio de conducta emergente en negociacion: examinar si el modelo desarrolla heuristicas de estimacion del coste del vendedor sin supervision explicita, usando el prompt NonCorp y el formato JSON de acciones.
- Simulacion de escenarios de compraventa: emplear el modelo como contraparte compradora en entornos sinteticos de regateo con presupuesto fijo, util para generar trayectorias de entrenamiento o evaluacion.
- Evaluacion de algoritmos GRPO: servir como referencia de un ajuste con ocho rollouts por grupo y recompensa con penalizacion por falta de acuerdo, para comparar variantes del algoritmo.
- Analisis de robustez frente a oponentes mas capaces: al haberse entrenado contra un vendedor Qwen3.5-27B, permite estudiar el comportamiento de un modelo de 4B frente a un oponente de mayor tamano.
- Docencia y divulgacion: ilustrar en cursos o articulos como un modelo pequeno puede especializarse en una tarea acotada mediante RL, con un checkpoint reproducible y licencia permisiva.
- Base para nuevos ajustes: partir de este checkpoint para experimentos de RL con otras funciones de recompensa o escenarios de negociacion distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de tasa de acuerdo, beneficio medio, numero de turnos ni comparaciones cuantitativas con otros checkpoints del experimento.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 5.174.964.736 parametros requieren aproximadamente 10,3 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 5-6 GB; en 4 bits, alrededor de 3 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para inferencia en bf16 con contexto amplio; RTX 4090 (24 GB) suficiente para bf16 en contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria indicada en el Hub); vLLM, TGI, llama.cpp u Ollama no estan confirmados por el autor, aunque al ser safetensors estandar pueden ser viables previa conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-GRPO-R4-Step90 | 5.174.964.736 | no disponible | GRPO sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | no disponible en la informacion | no disponible | preentrenamiento y alineamiento general | no disponible en la informacion | Hugging Face |
| Qwen3.5-27B (vendedor del experimento) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste GRPO esta orientado a negociacion simulada con el prompt NonCorp y el formato JSON de acciones; fuera de ese protocolo el comportamiento no esta validado.
- Evaluacion con thinking desactivado: el autor recomienda desactivar las etiquetas think para la evaluacion original, por lo que el rendimiento con razonamiento explicito no esta caracterizado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 4B especializado, es previsible que genere acciones o justificaciones inconsistentes fuera de distribucion.
- Sesgos: no documentados; el entrenamiento contra un unico vendedor fijo puede inducir sobreajuste a ese oponente concreto y pobre generalizacion a otros estilos de negociacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se publica como material de investigacion y no como producto listo para produccion.
- Estado del checkpoint: es el paso 90 de un experimento, sin garantia de ser el punto optimo de la curva de entrenamiento; no se incluyen estados del optimizador ni registros de entrenamiento.
- Idiomas y contexto: no especificados, lo que impide garantizar un comportamiento multilingue o ventanas de contexto largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-GRPO-R4-Step90
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
