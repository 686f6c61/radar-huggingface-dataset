# s1ghhh/robotwin-corrective-pi05-random-corrective-reference-merged

## Resumen

El modelo `robotwin-corrective-pi05-random-corrective-reference-merged`, publicado por el usuario s1ghhh en Hugging Face, es un checkpoint de robótica basado en la arquitectura π0.5 (pi05) de Physical Intelligence, empaquetado en formato LeRobot. Se trata de un modelo de visión-lenguaje-acción (VLA) entrenado para resolver 10 tareas del benchmark RoboTwin 2.0, un conjunto de entornos simulados de manipulación bimanual. El checkpoint incorpora datos de demostración "correctivos" en los que cada episodio se presenta como una trayectoria fusionada: las acciones del propio modelo base desde el inicio hasta el punto de rebobinado, seguidas de la continuación del experto.

Con 4.143 millones de parámetros y un tamaño de repositorio de 9,4 GB, el modelo se distribuye en safetensors y está pensado para su uso con la librería LeRobot. No se trata de un modelo de lenguaje generalista, sino de una política de control robótico: recibe observaciones visuales y produce acciones motoras. Su relevancia es acotada al ámbito de la investigación en manipulación robótica y evaluación de estrategias de corrección de políticas, no al despliegue conversacional.

La model card reporta una tasa de éxito del 72,2% en escenas limpias y del 33,4% en escenas aleatorizadas (52,8% agregado) sobre una lista fija de 1000 episodios de test. No se especifican licencia ni idiomas soportados, y el autor no documenta el proceso completo de entrenamiento ni los hiperparámetros utilizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 (VLA, vision-language-action), según tags del autor; detalles internos no disponibles |
| Parámetros totales | 4.143.404.816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo se etiqueta como π0.5 (pi05), la familia de políticas VLA de Physical Intelligence, pero la model card no describe la arquitectura interna (número de capas, dimensiones, mecanismo de atención, integración del modelo de lenguaje subyacente). El `tokenizer_name` en `policy_preprocessor.json` apunta a `google/paligemma-3b-pt-224`, lo que sugiere que el componente lingüístico-visual deriva de PaliGemma, aunque el autor no lo confirma explícitamente como base. El checkpoint se distribuye en formato LeRobot, con `config.json` y `policy_preprocessor.json` incluidos, y el `pretrained_path` de `config.json` aparece como null.

El entrenamiento se realizó sobre 10 tareas de RoboTwin 2.0 con demostraciones correctivas fusionadas: cada episodio combina las acciones del modelo base desde el inicio hasta el punto de rebobinado con la continuación del experto. No se documentan el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o algún proceso de ajuste posterior. Tampoco se especifica la semilla de entrenamiento utilizada (la evaluación menciona "one training seed"). El autor indica que los pesos no se han modificado respecto al entrenamiento y que solo se sustituyeron rutas locales por el hub id del tokenizer; `train_config.json` no está incluido, lo que impide reproducir el entrenamiento.

## Capacidades

- Control robótico de manipulación bimanual en entornos simulados de RoboTwin 2.0 (10 tareas).
- Política visión-lenguaje-acción: procesa observaciones visuales y genera acciones motoras.
- Ejecución de tareas en escenas limpias y aleatorizadas (con variaciones de iluminación, posiciones de objetos y distractores, según el benchmark).
- Integración con la librería LeRobot para carga, evaluación e inferencia.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento textual ni generación de código.
- Capacidades multilingües: no disponibles (el modelo no es de propósito conversacional).
- No se documenta modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Evaluación de estrategias de corrección de políticas: el checkpoint sirve como referencia para comparar el efecto de demostraciones correctivas fusionadas frente a otras variantes (por ejemplo, `random-corrective-reference`) en las mismas 10 tareas de RoboTwin 2.0, usando la lista fija de 1000 episodios.
- Investigación en manipulación bimanual simulada: permite reproducir los resultados reportados (72,2% en clean, 33,4% en randomized) y analizar la brecha de robustez entre ambos regímenes.
- Baseline para fine-tuning en RoboTwin 2.0: al estar en formato LeRobot con pesos íntegros, puede usarse como punto de partida para ajustar políticas en tareas adicionales del mismo benchmark.
- Estudio de la brecha sim-to-real: aunque el modelo se entrena en simulación, su análisis de robustez ante escenas aleatorizadas informa sobre qué variaciones degradan más el rendimiento antes de un traslado a hardware real.
- Comparación de checkpoints dentro de una misma familia: útil para aislar el efecto del esquema de datos (trayectorias fusionadas vs. otras composiciones) manteniendo constante la arquitectura y el número de tareas.
- Docencia y reproducción de pipelines VLA: el formato LeRobot y la inclusión de `config.json` y `policy_preprocessor.json` facilitan montar un pipeline de inferencia y evaluación en un entorno de laboratorio.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escenario | Tasa de éxito |
|---|---|
| Clean | 72,2% |
| Randomized | 33,4% |
| Todos | 52,8% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.143 millones de parámetros en safetensors (fp32 por defecto en LeRobot, presumiblemente), el peso de los parámetros ronda los 16,6 GB; en bf16/fp16 bajaría a unos 8,3 GB, pero el autor no confirma la precisión de los pesos.
- GPU recomendadas: no disponible. Por tamaño, una GPU con al menos 24 GB (RTX 3090/4090, A10, L4) sería el mínimo razonable en bf16, y A100/H100 para evaluación a gran escala; el autor no lo especifica.
- ¿Cabe en GPU consumer? Probablemente sí en bf16 en GPUs de 24 GB, pero no está confirmado por el autor.
- Opciones de despliegue: LeRobot (librería indicada). No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política VLA de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-random-corrective-reference-merged | 4.143 M | no disponible | 72,2% clean / 33,4% randomized / 52,8% total | no disponible | Hugging Face (0 descargas) |
| random-corrective-reference (misma familia, citado por el autor) | no disponible | no disponible | no disponible en esta ficha | no disponible | referenciado en la model card |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | no verificado en la información |

No se dispone de datos suficientes para una comparación numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: no aplica en el sentido conversacional, pero sí existe riesgo de acciones erróneas o inseguras en el control robótico; el 33,4% de éxito en escenas aleatorizadas evidencia una degradación sustancial de la política fuera de condiciones limpias.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es de propósito lingüístico general.
- Restricciones de licencia: la licencia no está especificada, lo que impide determinar si el uso comercial está permitido. No debe asumirse permiso de uso comercial.
- El modelo solo se ha evaluado en 10 tareas de RoboTwin 2.0 y con una única semilla de entrenamiento; la generalización a otras tareas, entornos o hardware real no está demostrada.
- `train_config.json` no está incluido y `pretrained_path` es null, lo que dificulta la reproducibilidad del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- Uso previsto: investigación en robótica; no debe desplegarse en entornos físicos sin evaluación de seguridad adicional.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-random-corrective-reference-merged
- Tokenizer referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- LeRobot (librería): https://github.com/huggingface/lerobot
- RoboTwin 2.0 (benchmark citado): no disponible en la información proporcionada
- Physical Intelligence (π0.5): no disponible en la información proporcionada
