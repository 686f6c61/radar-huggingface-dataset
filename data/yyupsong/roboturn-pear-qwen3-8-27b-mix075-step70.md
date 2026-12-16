# yyupsong/roboturn-pear-qwen3.8-27b-mix075-step70

## Resumen

RoboTurn x PEAR: Qwen3.8-27B, v0.2 MIX 0.75, step 70 es un ajuste fino por refuerzo (RL) del modelo Qwen/Qwen3.8-27B (revisión base `1d4bf0f2`), publicado por el usuario yyupsong. El modelo se entrena como agente de código RoboTurn: en cada turno genera código Python que controla un brazo robótico simulado, siguiendo un bucle de agente con API de herramientas. El entrenamiento emplea PEAR, un framework de RL construido sobre verl con entrenamiento FSDP2 y rollouts con vLLM.

La receta concreta es v0.2 MIX 0.75 (cbal mix0.75, lambda 0.075), que combina GRPO con entrenamiento PE (predicted-effect) y balanceo de clases: aproximadamente el 75 % de los rollouts se ejecutan en modo PE, donde el modelo predice el efecto de cada acción, con un peso de pérdida PE de lambda = 0,075. El checkpoint corresponde al paso global 70 de la ejecución `pewm_code_sim_cbalmix075_l0075_8k_gb300_20261201`, bajo la configuración tb8192 (t30).

Su relevancia es acotada pero específica: es un artefacto de investigación en el cruce entre modelos de lenguaje, razonamiento multimodal y control robótico mediante código, con métricas de éxito publicadas por configuración de evaluación. No obstante, el repositorio presenta un tamaño de 0,0 GB, cero descargas y cero likes, y varias configuraciones de evaluación registran una tasa de éxito de 0,0, lo que aconseja tratarlo como un checkpoint experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo image-text-to-text, heredada de Qwen/Qwen3.8-27B (tag `qwen3_5`) |
| Parametros totales | 27B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados están en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Hereda la licencia del modelo base; ver `LICENSE` en el repositorio (no se especifica en la información disponible) |
| Formato de pesos | safetensors (bf16), exportados por PEAR sin modificaciones |
| Libreria | transformers |
| Pipeline | reinforcement-learning |
| Modelo base | Qwen/Qwen3.8-27B (revisión `1d4bf0f2`) |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura, tokenizador y plantilla de chat de Qwen/Qwen3.8-27B, un modelo multimodal de 27B parámetros que procesa texto e imágenes (tag `image-text-to-text`). El ajuste no altera la arquitectura: se publican los pesos bf16 exportados por PEAR al final del entrenamiento, idénticos a los cargados en las evaluaciones, omitiendo únicamente el marcador de finalización de la exportación y el README original.

El entrenamiento se realizó con PEAR, framework de RL construido sobre verl, con FSDP2 para el entrenamiento y vLLM para los rollouts. La receta v0.2 MIX 0.75 combina GRPO con entrenamiento PE (predicted-effect) y balanceo de clases: en torno al 75 % de los rollouts operan en modo PE, donde el modelo predice el efecto de cada acción, con peso de pérdida lambda = 0,075. La ejecución es `pewm_code_sim_cbalmix075_l0075_8k_gb300_20261201` bajo configuración tb8192 (t30), y el checkpoint corresponde al paso global 70. El autor indica que el modelo espera el prompt de agente RoboTurn y la API de herramientas con los que fue entrenado, y remite a los rollouts de los logs para ver ejemplos.

## Capacidades

- Generación de código Python como política de control (code-as-policy): en cada turno produce código que actúa sobre un brazo robótico simulado.
- Razonamiento de agente multi-turno: opera en un bucle de agente con API de herramientas (llm-agent).
- Predicción de efectos de acción (modo PE): el modelo predice el efecto de cada acción como parte de la receta de entrenamiento.
- Entrada multimodal de imagen y texto (image-text-to-text), heredada del modelo base; las evaluaciones incluyen configuraciones con imágenes a 512.
- Ajuste por refuerzo con GRPO y balanceo de clases para mejorar la tasa de éxito en tareas de manipulación.
- Capacidades generales de lenguaje, razonamiento y matemáticas del modelo base: no verificadas de forma independiente en la información disponible.
- Soporte de tool calling / function calling: implícito en el bucle de agente RoboTurn, sin documentación específica de la API en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en RL para control robótico: usar el checkpoint como punto de partida o referencia para reproducir la receta v0.2 MIX 0.75 (GRPO + PE con lambda = 0,075) y comparar curvas de éxito entre pasos (el paso 80 alcanzó 0,347 frente a 0,310 en el paso 70 en heldout33x9).
- Generación de políticas en código para brazos simulados: el modelo escribe Python que controla el brazo en entornos de simulación tipo LIBERO, donde registra tasas de éxito de 0,50 (goal), 0,72 (object) y 0,61 (spatial) en el paso 70.
- Evaluación de agentes multimodales: las configuraciones rct30img512 y rct30n1024 permiten medir cómo afecta la resolución de imagen y el número de pasos a la tasa de éxito (0,2917 en ambas con 48 episodios).
- Estudio de predicción de efectos (PE): los logs incluyen métricas `pe/*` de calidad de predicción, útiles para analizar si el modelo predice correctamente el efecto de sus acciones antes de ejecutarlas.
- Benchmarking de frameworks de RL: PEAR (verl + FSDP2 + vLLM) puede compararse con otras pilas de entrenamiento usando este checkpoint y su dataset de evaluaciones por episodio (`summary/exteval_episodes.csv`).
- Análisis de fallos en tareas de manipulación: las configuraciones rd49x10 y robolabt30 registran 0,0 de éxito en todos los episodios, lo que convierte al modelo en un caso de estudio de generalización fallida entre entornos.
- Despliegue experimental con vLLM: el autor indica que los pesos se sirven con vLLM igual que Qwen/Qwen3.8-27B, lo que permite integrarlos en un bucle de agente propio siempre que se respete el prompt y la API de herramientas de RoboTurn.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica métricas de éxito en tareas de robótica simulada, que se recogen a continuación.

Validación en logs de entrenamiento (paso 70):

| Evaluación | Resultado |
|---|---|
| heldout33x9 success | 0,310 (mejor 0,347 en el paso 80) |
| LIBERO direct goal | 0,50 |
| LIBERO direct object | 0,72 |
| LIBERO direct spatial | 0,61 |

Evaluaciones externas (recuento de episodios de `ended.jsonl`):

| Ejecución | Configuración | Finalizados | Éxitos | Tasa |
|---|---|---|---|---|
| exteval_b200_rct30 | rct30 | 11 | 8 | 0,7273 |
| exteval_b200_rct30img512 | rct30img512 | 48 | 14 | 0,2917 |
| exteval_b200_rct30img512c2 | rct30img512c2 | 48 | 8 | 0,1667 |
| exteval_b200_rct30n1024 | rct30n1024 | 48 | 14 | 0,2917 |
| exteval_b200_rct30n512 | rct30n512 | 48 | 11 | 0,2292 |
| exteval_b200_rct50n1024w200k | rct50n1024w200k | 48 | 23 | 0,4792 |
| exteval_b200_rct50n1024w200k_r2 | rct50n1024w200k | 48 | 17 | 0,3542 |
| exteval_b200_rct60262k | rct60262k | 46 | 10 | 0,2174 |
| exteval_b200_rd49x10e1a | rd49x10e1a | 40 | 0 | 0,0 |
| exteval_b200_rd49x10e1b | rd49x10e1b | 65 | 0 | 0,0 |
| exteval_b200_rd49x10e1c | rd49x10e1c | 65 | 0 | 0,0 |
| exteval_b200_rd49x10t30 | rd49x10t30 | 268 | 0 | 0,0 |
| exteval_b200_rd49x10t30 (4 ejecuciones) | rd49x10t30 | 43-44 cada una | 0 | 0,0 |
| exteval_b200_robolabt30 (2 ejecuciones) | robolabt30 | 168 y 84 | 0 | 0,0 |
| exteval_gb300_rct30n1024pe | rct30n1024pe | 48 | 13 | 0,2708 |
| exteval_gb300_robolabt30 | robolabt30 | 37 | 0 | 0,0 |

El autor advierte que las ejecuciones interrumpidas antes de tiempo informan de menos episodios finalizados de los previstos, por lo que solo deben compararse ejecuciones con recuentos de episodios coincidentes. Los resultados por episodio están en `summary/exteval_episodes.csv` del dataset de evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 27B en bf16, el peso de los parámetros ronda los 54 GB, por lo que no cabe en GPU de consumo sin cuantización.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (27B), el despliegue en bf16 requiere GPUs de clase数据中心 (A100/H100 de 80 GB) o reparto en varias GPU; no se especifican requisitos concretos.
- Cabe en GPU de consumo: no disponible; con cuantización a 4 bits podría situarse en torno a 14-16 GB de pesos, pero no se documentan tipos de cuantización soportados.
- Opciones de despliegue: `transformers` y vLLM, según indica el autor (cargar exactamente como Qwen/Qwen3.8-27B). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio declara un tamaño de 0,0 GB, por lo que los pesos podrían no estar realmente alojados o estar pendientes de subida; conviene verificarlo antes de planificar el despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTurn x PEAR Qwen3.8-27B (este) | 27B | no disponible | Éxito 0,310 en heldout33x9; 0,0 en varias configuraciones rd49x10 y robolabt30 | Heredada del base | 0 descargas, 0 likes, repo 0,0 GB |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | No disponible | No disponible | Modelo base referenciado |
| Otros fine-tunes de robótica sobre Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Tasa de éxito nula en varias configuraciones de evaluación: rd49x10 (todas sus variantes) y robolabt30 registran 0,0 de éxito en todos los episodios, lo que sugiere una generalización muy limitada fuera de los entornos de entrenamiento.
- Dependencia estricta del prompt y la API de herramientas de RoboTurn: el autor indica que el modelo espera ese formato concreto; usarlo con otro prompt o API puede degradar gravemente el comportamiento.
- Checkpoint intermedio: es el paso global 70 de una ejecución de RL, no el mejor checkpoint (el paso 80 alcanzó 0,347 en heldout33x9 frente a 0,310).
- Repositorio sin tracción ni verificación: 0 descargas, 0 likes, tamaño declarado de 0,0 GB y fecha de creación en 2026; no hay evidencia de uso independiente.
- Licencia no especificada en la información disponible: se indica que hereda la del modelo base, pero no se detalla cuál es ni si permite uso comercial.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al ser un ajuste de RL sobre un LLM, persiste el riesgo de generar código incorrecto o acciones no válidas para el brazo.
- Métricas con tamaños de muestra pequeños y desiguales: algunas ejecuciones tienen 11 episodios (rct30, 0,7273) frente a 48 en otras; el autor advierte de que solo deben compararse ejecuciones con el mismo número de episodios.
- Uso en producción no recomendado sin validación propia: el modelo está orientado a investigación en RL y control robótico simulado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyupsong/roboturn-pear-qwen3.8-27b-mix075-step70
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de resultados de evaluación: https://huggingface.co/datasets/yyupsong/roboturn-pear-rl-eval-results
- Dataset de logs de entrenamiento: https://huggingface.co/datasets/yyupsong/roboturn-pear-rl-training-logs/tree/main/runs/pewm_code_sim_cbalmix075_l0075_8k_gb300_20261201
- Paper, blog o demo: no disponible en la información proporcionada.
