# physicalai26-123/diffusion_cup_stacking_v1

## Resumen

`physicalai26-123/diffusion_cup_stacking_v1` es una política de control visuomotor entrenada con LeRobot que implementa Diffusion Policy, un enfoque que trata el control robótico como un proceso generativo de difusión. En lugar de predecir una acción puntual, el modelo genera trayectorias de acción multi-paso suaves, lo que lo hace especialmente adecuado para tareas de manipulación con contacto rico como apilar vasos. El modelo fue desarrollado por el usuario `physicalai26-123` y publicado en Hugging Face el 21 de diciembre de 2026, con entrenamiento sobre el dataset `physicalai26-123/cup_stacking_v1`.

El modelo tiene 266.802.560 parámetros en pesos completos (metadatos del Hub) y un tamaño de repositorio de 1,1 GB. Está etiquetado con pipeline `robotics` y librería `lerobot`, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que ejemplifica el flujo estándar de LeRobot para entrenar y desplegar políticas de imitación en robots de bajo coste como el SO-100 follower, que se usa en los comandos de evaluación de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 266.802.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Diffusion Policy descrita en el paper arXiv:2303.04137, que formula el control visuomotor como un proceso de difusión generativo. La política produce trayectorias de acción multi-paso, lo que permite obtener movimientos suaves y coherentes en tareas de manipulación con contacto físico. El entrenamiento se ha realizado con la librería LeRobot sobre el dataset `physicalai26-123/cup_stacking_v1`; no se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que no son aplicables a este tipo de política robótica.

La model card no detalla innovaciones técnicas adicionales más allá de la propia formulación de Diffusion Policy. Los comandos de entrenamiento incluidos en la model card usan `--policy.type=act`, lo que sugiere que el flujo de LeRobot permite entrenar tanto políticas ACT como Diffusion Policy; no obstante, el modelo publicado está etiquetado como `diffusion`.

## Capacidades

- Control visuomotor para manipulación robótica: genera trayectorias de acción multi-paso para tareas de contacto rico.
- Apilado de vasos: el modelo está entrenado específicamente para la tarea de cup stacking del dataset asociado.
- Inferencia con LeRobot: se ejecuta mediante `lerobot-record` con robots como el SO-100 follower.
- Compatibilidad con el ecosistema LeRobot: integración directa con los scripts de entrenamiento y evaluación de Hugging Face.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Apilado automatizado de vasos en entornos de laboratorio: el modelo genera trayectorias de acción suaves para colocar un vaso sobre otro, aprovechando la formulación de difusión para manejar el contacto físico entre objetos.
- Evaluación de políticas de imitación con LeRobot: se usa con `lerobot-record` y `--policy.path` para ejecutar 10 episodios de evaluación sobre el robot SO-100 follower y medir la tasa de éxito.
- Punto de partida para fine-tuning en tareas de manipulación similares: al estar entrenado con Diffusion Policy y publicado en safetensors, puede reentrenarse con `lerobot-train` sobre otros datasets de apilado o manipulación.
- Benchmarking de políticas de difusión en robótica de bajo coste: sirve como referencia para comparar el rendimiento de Diffusion Policy frente a políticas ACT en el mismo robot y dataset.
- Docencia e investigación en aprendizaje por imitación: el repositorio de 1,1 GB y la licencia Apache 2.0 permiten usarlo en cursos y experimentos académicos sobre políticas generativas para robótica.
- Integración en pipelines de robótica con Hugging Face Hub: el modelo puede descargarse y cargarse directamente desde el Hub en flujos de LeRobot, facilitando la reproducibilidad de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 266,8 millones de parámetros y pesos en safetensors de 1,1 GB, la inferencia en precisión completa requiere aproximadamente 1-2 GB de VRAM, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible; la model card usa `--policy.device=cuda` en el entrenamiento, lo que indica soporte para GPU NVIDIA.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 266,8 millones de parámetros, pero no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte para checkpoints locales o del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| physicalai26-123/diffusion_cup_stacking_v1 | 266.802.560 | no disponible | no disponible | apache-2.0 | Hugging Face Hub |
| Políticas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub / LeRobot |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para la tarea de apilado de vasos del dataset `physicalai26-123/cup_stacking_v1`; su generalización a otras tareas de manipulación no está documentada.
- No hay información sobre sesgos, ya que no es un modelo de lenguaje ni de visión general.
- Riesgo de alucinación no aplicable en el sentido habitual; el riesgo principal es el fallo de la política en condiciones fuera de la distribución del dataset de entrenamiento.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni garantías de seguridad para despliegue en entornos reales.
- La model card incluye un comando de entrenamiento con `--policy.type=act`, lo que puede confundir sobre si el modelo publicado es ACT o Diffusion Policy; las etiquetas y el nombre indican Diffusion Policy.
- El modelo tiene 13 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/physicalai26-123/diffusion_cup_stacking_v1
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset asociado: physicalai26-123/cup_stacking_v1 (referenciado en la model card, sin URL directa proporcionada)
