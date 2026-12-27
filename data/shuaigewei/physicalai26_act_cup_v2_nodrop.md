# shuaigewei/physicalai26_act_cup_v2_nodrop

## Resumen

`shuaigewei/physicalai26_act_cup_v2_nodrop` es una política de robótica basada en Action Chunking Transformer (ACT) entrenada con LeRobot 0.4.4 para una tarea de apilado de vasos: un brazo Franka Panda recoge un vaso azul y lo coloca sobre un vaso rosa. El modelo pertenece a la categoría de "entry level" del proyecto de curso PhysicalAI26 y se publica bajo licencia MIT, con los pesos en formato safetensors y 51.673.736 parámetros completos según los metadatos del Hub. El repositorio ocupa 0,2 GB.

Se trata de un modelo de imitación (BC) que genera "chunks" de acciones a partir de observaciones visuales y de estado, no un modelo de lenguaje ni de visión-lenguaje. Su relevancia práctica está en servir como referencia verificada y reproducible para evaluar políticas robóticas en simulación (Isaac Sim), con un protocolo de evaluación publicado y resultados de éxito del 93/100 en la configuración oficial (semilla 42, 50 acciones por predicción).

El entrenamiento se realizó durante 60.000 pasos con precisión mixta (fp16) sobre una única Tesla T4, usando el dataset `shuaigewei/physicalai26_cup_v2`. No se indica la longitud de contexto para las observaciones, qué modalidades incluye exactamente la entrada ni la lista de idiomas soportados, por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT), LeRobot 0.4.4 |
| Parámetros totales | 51.673.736 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; entrenamiento en fp16) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea / pipeline | robotics (control de brazo Franka Panda en Isaac Sim) |
| Dataset de entrenamiento | `shuaigewei/physicalai26_cup_v2` |
| Pasos de entrenamiento | 60.000 |
| Hardware de entrenamiento | 1 × Tesla T4, precisión mixta (fp16) |
| Acciones por predicción (inferencia) | 50 (`n_action_steps`); `config.json` guarda 100 del entrenamiento |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de imitación que modela la distribución de chunks de acciones futuras en lugar de emitir una acción por paso. En este caso el agente controla un brazo Frankia Panda en Isaac Sim para una tarea de pick-and-place de dos vasos. El modelo actúa como una política de lenguaje natural, sin leer instrucciones: ACT no procesa texto de tarea, sino que predice acciones a partir de la observación actual.

El entrenamiento se hizo con 60.000 pasos en una única Tesla T4 con precisión mixta fp16 sobre el dataset `shuaigewei/physicalai26_cup_v2`. Los parámetros de configuración están en `train_config.json` y las pérdidas en `metrics.csv`. No se documenta el número de episodios del dataset, la composición de las observaciones, el uso de RLHF/DPO (no aplicable en este tipo de modelo) ni innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de chunks de acciones discretas/continuas para control robotizado (50 acciones por predicción en inferencia).
- Tarea específica: apilado de un vaso azul sobre un vaso rosa con Franka Panda.
- Operación en simulación sobre Isaac Sim mediante el script de evaluación `eval/cup_stacking_eval.py`.
- Integración con el ecosistema LeRobot (librería declarada `lerobot`).
- No procesa instrucciones en lenguaje natural ("ACT does not read the instruction").
- No dispone de soporte de tool calling, función calling, agentes multi-paso, visión general, audio ni capacidades multilingües.
- No hay modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación reproducible de políticas ACT: usar el modelo como baseline verificado con la semilla 42 y 50 acciones por predicción para comparar nuevas políticas en el mismo entorno Isaac Sim; su protocolo de evaluación (100 episodios, intervalo del 95 %) está documentado en la model card.
- Reproducción de experimentos de aprendizaje por imitación en robótica: sirve para validar pipelines de LeRobot 0.4.4 y del repositorio `physicalai26-verified-demonstrations` sin reentrenar desde cero.
- Pruebas de integración de LeRobot en CI: el modelo puede cargarse con `scripts/experiments/evaluate_policy.py` y usarse para comprobar que el entorno de simulación y las dependencias de LeRobot funcionan correctamente.
- Docencia y formación en robótica: como ejemplo "entry level" de ACT con dataset asociado, configuraciones y métricas de entrenamiento publicadas (`train_config.json`, `metrics.csv`) para explicar el flujo completo de una tarea de pick-and-place.
- Estudio de sensibilidad al número de acciones por predicción: el repo documenta cómo `n_action_steps` altera sustancialmente el éxito (7/25 con 100, 17/25 con 25 y 44/50 con 50 en la semilla 7), lo que lo convierte en un caso útil para analizar compromisos de horizonte de acción.
- Prototipado de políticas de manipulación en simulación antes de validarlas en hardware real: aunque el modelo es solo de simulación, puede servir como punto de partida conceptual para diseñar políticas de apilado de objetos con un brazo Panda.

## Benchmarks y rendimiento

| Evaluación | Fichero | Semilla | Acciones por predicción | Éxitos | Intervalo del 95 % |
|---|---|---|---|---|---|
| official | `eval/cup_stacking_eval.py` | 42 | 50 | 93 / 100 | 86 a 97 % |
| validation | `eval/cup_stacking_eval.py` | 7 | 100 | 7 / 25 | 14 a 48 % |
| validation_h25 | `eval/cup_stacking_eval.py` | 7 | 25 | 17 / 25 | 48 a 83 % |
| validation_h50 | `eval/cup_stacking_eval.py` | 7 | 50 | 44 / 50 | 76 a 94 % |

La semilla 7 se usó para selección de configuración y la semilla 42 para el reporte oficial. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros en fp16 el peso ronda los 0,1 GB, por lo que el grueso de los 0,2 GB del repo corresponde a otros ficheros y la VRAM depende sobre todo de la simulación Isaac Sim y del entorno de renderizado, no del modelo.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó en 1 × Tesla T4 con fp16.
- ¿Cabe en GPU consumer? No hay dato explícito; por tamaño del modelo es viable, pero Isaac Sim y el renderizado pueden requerir GPUs dedicadas (RTX o superiores) sin que el autor especifique modelo concreto.
- Opciones de despliegue: LeRobot 0.4.4 con `scripts/experiments/evaluate_policy.py` del repositorio `physicalai26-verified-demonstrations`; evaluación en Isaac Sim con `eval/cup_stacking_eval.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se proporcionan modelos comparables en la información de la búsqueda. Se puede indicar únicamente que este modelo comparte familia (ACT en LeRobot) con otras políticas ACT publicadas para LeRobot, pero no hay datos de esas alternativas en el material disponible.

## Limitaciones y advertencias

- Solo simulación: la política fue entrenada y evaluada exclusivamente en Isaac Sim; no hay validación en hardware real.
- Entrenado una sola vez con una sola semilla, lo que limita la generalización y la robustez de los resultados.
- ACT no lee la instrucción de la tarea: no es adaptable a otras tareas sin reentrenamiento.
- Divergencia entre `config.json` (100 acciones por predicción del entrenamiento) y la inferencia recomendada (50): usar 100 en evaluación degrada drásticamente el éxito (7/25 en la semilla 7).
- Tarea muy acotada (apilado de un vaso azul sobre uno rosa) y dataset único `shuaigewei/physicalai26_cup_v2`, lo que reduce la variabilidad de escenas y objetos.
- Licencia MIT permite uso comercial sin restricciones adicionales documentadas, siempre que se conserve el aviso de licencia; no se han publicado análisis de sesgos ni de riesgos de alucinación (no aplican en el sentido habitual, aunque sí el riesgo de fallos de manipulación).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- No hay información sobre cuantizaciones alternativas ni sobre requisitos de memoria específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shuaigewei/physicalai26_act_cup_v2_nodrop
- Dataset: https://huggingface.co/datasets/shuaigewei/physicalai26_cup_v2
- Repositorio de código de evaluación: https://github.com/kevinlin000/physicalai26-verified-demonstrations
- Ficheros internos citados en la model card: `train_config.json`, `metrics.csv`, `eval/cup_stacking_eval.py`, `config.json`, `scripts/experiments/evaluate_policy.py`.
