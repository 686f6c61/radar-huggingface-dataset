# Xinxi-Zhang/pear_movement_only_stage1

## Resumen

PEAR movement-only stage 1 es un conjunto de checkpoints de Qwen/Qwen3.8-27B afinado mediante aprendizaje por refuerzo (RL) en el marco PEAR, orientado a robótica y control de movimiento. El autor, Xinxi-Zhang, publica siete instantáneas intermedias del entrenamiento (pasos 5 a 35, cada cinco pasos) sobre el conjunto de tareas LIBERO (suites Goal, Spatial y Object), empleando únicamente acciones de movimiento y sin herramienta espacial. El objetivo declarado es poder representar la curva de rendimiento frente al número de pasos de entrenamiento.

El repositorio tiene un tamaño de 55,7 GB y cada carpeta de paso contiene un directorio de modelo completo (configuración, tokenizador, procesador y pesos en safetensors de unos 56 GB por paso); no se incluye el estado del optimizador. La relevancia es metodológica: sirve como línea base reproducible para estudiar cómo evoluciona el comportamiento motor de un modelo de lenguaje grande de 27B cuando se somete a RL sobre tareas de manipulación robótica.

No hay datos publicados de licencia, idiomas, cuantizaciones ni benchmarks en la información disponible, por lo que las secciones correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.8-27B (detalle de capas y atención no disponible) |
| Parametros totales | Modelo base Qwen3.8-27B (27B nominales; recuento exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (aprox. 56 GB por checkpoint) |
| Modelo base | Qwen/Qwen3.8-27B |
| Tipo de pipeline | reinforcement-learning |
| Checkpoints publicados | step_05, step_10, step_15, step_20, step_25, step_30, step_35 |
| Tarea de entrenamiento | LIBERO (Goal, Spatial, Object), solo acciones de movimiento, sin herramienta espacial |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parámetros, y se ajusta con la etapa 1 de PEAR mediante aprendizaje por refuerzo sobre los entornos de simulación LIBERO en sus suites Goal, Spatial y Object. La configuración experimental restringe la acción a movimientos (movement actions only) y elimina la herramienta espacial, de modo que el agente debe aprender a controlar el robot únicamente con comandos de movimiento.

Los checkpoints se guardan cada cinco pasos de entrenamiento hasta el paso 35, lo que permite trazar curvas de rendimiento por paso. No se especifican en la información disponible el número de tokens vistos, la composición del conjunto de datos, el algoritmo de RL concreto (PPO, GRPO u otro), ni si hubo fases de RLHF o DPO adicionales. Tampoco se describen innovaciones técnicas específicas más allá del propio protocolo PEAR de entrenamiento por refuerzo.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B (capacidades exactas del base no verificadas en la información disponible).
- Control de movimiento robótico en entornos LIBERO: emisión de acciones de movimiento para tareas de manipulación en las suites Goal, Spatial y Object.
- Aprendizaje por refuerzo aplicado a tareas secuenciales de manipulación (multi-step reasoning motor).
- Capacidad de servir como línea base experimental: los checkpoints intermedios permiten analizar la evolución del rendimiento por paso de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Línea base de investigación en RL para robótica: usar los checkpoints step_05 a step_35 para reproducir la curva de aprendizaje de PEAR en LIBERO y comparar contra variantes con herramienta espacial o con acciones completas.
- Estudio de ablación de acciones: al restringir a movimiento y eliminar la herramienta espacial, el modelo sirve para medir cuánto aporta cada componente del espacio de acciones en tareas Goal, Spatial y Object.
- Evaluación de estabilidad del entrenamiento por RL: los checkpoints cada cinco pasos permiten detectar colapso, oscilación o mejora sostenida sin necesidad de reentrenar.
- Integración en pipelines de simulación: cargar un step concreto en transformers o vLLM y ejecutarlo como política dentro de un bucle de entorno LIBERO para evaluar tasas de éxito.
- Referencia para ajuste fino posterior: partir de un checkpoint intermedio (por ejemplo step_20 o step_25) como inicialización de una etapa 2 con acciones completas o con herramienta espacial.
- Reproducibilidad académica: publicar resultados comparables sobre LIBERO usando exactamente los mismos pesos y el mismo protocolo de evaluación.
- Desarrollo de métodos de RL para LLMs en dominios no textuales: el repositorio sirve como ejemplo de aplicación de RL sobre un modelo de 27B en un entorno de control continuo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que los checkpoints se guardan cada cinco pasos para poder representar el rendimiento frente al paso de entrenamiento, pero no incluye cifras de tasa de éxito en LIBERO ni métricas de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 27B en safetensors requiere del orden de 54 GB solo para pesos en precisión de 16 bits, más memoria para el contexto y el estado del entorno.
- GPU recomendadas: no especificadas por el autor; por tamaño, un modelo de 27B en 16 bits encaja en A100 80 GB, H100 80 GB o H200, y requiere cuantización para GPUs de 24-48 GB.
- Cabe en GPU de consumo: no en configuración sin cuantizar; con cuantización a 4 bits podría aproximarse a los 16-18 GB de pesos, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: la model card menciona explícitamente vLLM y transformers (`from_pretrained`), además de la descarga selectiva por patrón con `huggingface_hub.snapshot_download`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (checkpoints de RL sobre Qwen3.8-27B para LIBERO) ni datos de rendimiento que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xinxi-Zhang/pear_movement_only_stage1 | 27B (base Qwen3.8-27B) | No disponible | No disponible | No disponible | Hugging Face (7 checkpoints) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no hay garantía de cobertura multilingüe más allá de la del modelo base.
- Entrenamiento restringido: solo acciones de movimiento y sin herramienta espacial, por lo que no cubre tareas que requieran manipulación completa ni uso de herramientas.
- Dominio limitado a LIBERO (Goal, Spatial, Object): el rendimiento fuera de esos entornos de simulación no está validado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni comparación con líneas base.
- Checkpoints intermedios: los pasos 5 a 35 son instantáneas tempranas de entrenamiento; es probable que no representen el rendimiento final de PEAR.
- Tamaño del repositorio (55,7 GB) y de cada checkpoint (unos 56 GB): la descarga y el almacenamiento requieren planificación; se recomienda usar `allow_patterns` para bajar un único paso.
- No se incluye estado del optimizador: no es posible reanudar el entrenamiento exactamente desde estos checkpoints.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un ajuste por RL sobre un LLM, persisten los sesgos del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes de uso independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Xinxi-Zhang/pear_movement_only_stage1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog, repositorio de código o demos de PEAR: no disponibles en la información proporcionada.
