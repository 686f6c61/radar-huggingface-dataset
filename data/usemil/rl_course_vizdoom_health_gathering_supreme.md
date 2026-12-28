# usemil/rl_course_vizdoom_health_gathering_supreme

## Resumen

`usemil/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de primera persona en el que el agente debe recoger botellas de salud mientras esquiva ataques. Lo publica el usuario `usemil` en Hugging Face como artefacto de un curso de RL, con la libreria Sample-Factory 2.0 como framework de entrenamiento (autor original del framework: Alex Petrenko).

No es un modelo de lenguaje: no tiene parametros de transformer, no procesa texto ni vision de proposito general y no dispone de ventana de contexto. Su relevancia es practica para quien quiera reproducir o continuar un entrenamiento de RL en ViZDoom con Sample-Factory, o usar el agente como referencia de linea base en el entorno `doom_health_gathering_supreme`. El repositorio ocupa aproximadamente 0,1 GB e incluye los pesos y artefactos de entrenamiento necesarios para cargar el modelo con los scripts de Sample-Factory.

La model card es minima: no documenta arquitectura de red, hiperparametros, presupuesto de entrenamiento ni detalles del dataset. La unica metrica declarada es el `mean_reward` de 14,63 +/- 5,06 sobre el entorno de entrenamiento, marcada como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (agente de RL profundo entrenado con APPO sobre observaciones visuales de ViZDoom; no se documenta la red neuronal concreta) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el agente actua sobre observaciones por paso en el entorno) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo linguistico) |
| Licencia | No disponible |
| Formato de pesos | No disponible (artefactos de Sample-Factory; el repositorio pesa aproximadamente 0,1 GB) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, el algoritmo de aprendizaje por refuerzo implementado en Sample-Factory. APPO es una variante asincrona de PPO pensada para entornos con alto rendimiento de muestreo, con workers paralelos que recolectan experiencias y actualizan la politica de forma asincrona. El entorno objetivo es `doom_health_gathering_supreme`, un escenario de ViZDoom donde el agente recibe observaciones visuales del juego y debe maximizar la recogida de botellas de salud, con recompensa por supervivencia y penalizacion por muerte.

La model card no indica el numero de pasos de entorno, la composicion del dataset (en RL no hay dataset supervisado, sino interaccion con el simulador), los hiperparametros de APPO, el tamano de la red ni si se aplicaron tecnicas adicionales como curricula, normalizacion de recompensas o reward shaping. Tampoco hay informacion sobre ablaciones o innovaciones tecnicas especificas. El unico dato de entrenamiento publicado es el resultado final: `mean_reward` de 14,63 +/- 5,06 sobre `doom_health_gathering_supreme`, marcado como no verificado.

## Capacidades

- Politica de control en el entorno ViZDoom `doom_health_gathering_supreme`: genera acciones a partir de observaciones del juego para recoger botellas de salud y sobrevivir.
- Aprendizaje por refuerzo asincrono mediante APPO, compatible con los scripts de `train` y `enjoy` de Sample-Factory.
- Reanudacion del entrenamiento: la model card documenta el uso de `--restart_behavior=resume` para continuar desde el punto en que se detuvo el experimento.
- Carga y descarga desde el Hub mediante `python -m sample_factory.huggingface.load_from_hub`.
- Publicacion en el Hub con el flag `--push_to_hub`.
- No soporta generacion de texto, razonamiento linguistico, codigo, matematicas, vision general, tool calling, function calling, agentes multi-paso, capacidades multilingues, modo de razonamiento (`think`) ni audio. La vision se limita a las observaciones del simulador ViZDoom.

## Casos de uso

- Linea base en un curso de RL: usar el agente como referencia de rendimiento esperado (mean_reward 14,63 +/- 5,06) para comparar nuevas implementaciones o hiperparametros en `doom_health_gathering_supreme`.
- Reproduccion de experimentos docentes: descargar el modelo con `load_from_hub` y ejecutar el script `enjoy` para inspeccionar visualmente el comportamiento del agente en el entorno.
- Punto de partida para entrenamiento continuado: reanudar con `--restart_behavior=resume` para estudiar el efecto de cambios en hiperparametros de APPO sobre una politica ya entrenada.
- Pruebas de integracion de Sample-Factory: validar que la instalacion del framework, la carga desde Hugging Face y la ejecucion de scripts funcionan correctamente en un entorno de desarrollo o CI.
- Experimentos de curriculum y reward shaping: partir de este agente y aplicar modificaciones en la recompensa o en la dificultad del escenario para medir el impacto en la politica resultante.
- Comparacion entre frameworks de RL: portar el escenario `doom_health_gathering_supreme` a otro framework (por ejemplo, RLlib o CleanRL) y comparar curvas de aprendizaje frente a esta referencia de APPO.
- Demostraciones academicas de ViZDoom: mostrar en clase el resultado de un entrenamiento completo con el algoritmo APPO y analizar el comportamiento aprendido del agente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Algoritmo | Tarea | Entorno | Metrica | Valor |
|---|---|---|---|---|
| APPO | reinforcement-learning | doom_health_gathering_supreme | mean_reward | 14,63 +/- 5,06 |

No se han publicado otros resultados de benchmarks ni comparativas con otros modelos en la informacion disponible. La metrica `mean_reward` esta marcada como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no documenta el tamano de la red ni la memoria necesaria; el repositorio ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponibles. No hay informacion sobre el hardware usado en el entrenamiento ni sobre requisitos minimos de GPU.
- Compatibilidad con GPU de consumo: no disponible. No se puede confirmar si el agente se ejecuta en RTX 4090, RTX 3090 u otras GPU de consumo; depende de la red no documentada y del motor ViZDoom (que puede ejecutarse tambien en CPU, aunque sin datos de rendimiento publicados).
- Opciones de despliegue: Sample-Factory 2.0 es la unica opcion documentada, mediante los modulos `sample_factory.huggingface.load_from_hub`, el script `train` y el script `enjoy` del entorno `doom_health_gathering_supreme`. No se documentan exportaciones a ONNX, TorchScript ni otros formatos de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| usemil/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | mean_reward 14,63 +/- 5,06 (no verificado) | no disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Otros agentes APPO de Sample-Factory para ViZDoom | APPO | doom_* (varios) | no disponible | no disponible | repositorio publico de Sample-Factory |
| Agentes de referencia de ViZDoom presentados en publicaciones academicas | PPO/APPO u otros | doom_health_gathering_supreme | no disponible en esta ficha | no disponible | articulos y repositorios academicos |

No se dispone de datos comparativos verificados en la informacion proporcionada. La referencia mas directa para comparar es la documentacion y los ejemplos de Sample-Factory en https://www.samplefactory.dev/, que incluye configuraciones de referencia para entornos ViZDoom.

## Limitaciones y advertencias

- La model card no documenta arquitectura, hiperparametros, numero de pasos de entrenamiento ni configuracion del entorno, lo que dificulta la reproducibilidad exacta del resultado.
- El resultado declarado (`mean_reward` 14,63 +/- 5,06) esta marcado como no verificado y proviene del propio autor.
- El agente esta especializado exclusivamente en `doom_health_gathering_supreme`; no generaliza a otros escenarios ni tareas sin reentrenamiento.
- No hay informacion sobre sesgos, riesgos de alucinacion ni comportamiento fuera de distribucion en el entorno; en RL, la fragilidad ante cambios en observaciones o recompensas es un riesgo conocido, pero no se documenta para este modelo especifico.
- La licencia no esta declarada, por lo que el uso comercial y la redistribucion no se pueden confirmar; antes de reutilizar los pesos en produccion es necesario contactar con el autor o localizar la licencia en el repositorio de origen.
- No hay informacion sobre la calidad del agente fuera del entorno de entrenamiento, ni sobre evaluacion en configuraciones de ViZDoom distintas a las usadas durante el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por terceros.
- Las etiquetas del repositorio incluyen `tensorboard`, lo que sugiere que existen eventos de entrenamiento, pero no se detalla su contenido en la model card.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/usemil/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
