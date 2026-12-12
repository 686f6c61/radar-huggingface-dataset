# wenqqqq/JEV-WAM

## Resumen

JEV-WAM (JEV World-Action Model) es un modelo de investigación para robótica de manipulación que aprende imitación en contexto a partir de demostraciones humanas de vídeo en primera persona (ego). Lo desarrolla un consorcio académico e industrial liderado por Wenzhen Li, Weitao Ma, Chenxu Zhang y Xiaofang Wu, con participación de la University of Macau, City University of Hong Kong, Imperial College London, HKU, Fudan, Tsinghua y Microsoft, entre otras instituciones. El proyecto está coordinado por Yuhu Shan (BYBOT Robotics).

El modelo aborda un problema clásico en robótica: la brecha entre demostraciones humanas y ejecución robótica. Para ello define un espacio de acción común llamado EGO, una secuencia adaptativa de eventos compuesta por poses y aperturas de pinza virtual, que permite codificar de forma homogénea tanto manos humanas como trayectorias de robot. Sobre ese espacio, JEV (un vision-language model alineado con EGO) selecciona el segmento a imitar y un world action model construido sobre Wan2.2 5B lo ejecuta con pesos fijos.

La relevancia del trabajo reside en que el robot puede replicar una tarea demostrada con una sola grabación de mano desnuda en su propio entorno, sin reentrenamiento, manteniendo el 90 % del éxito de las demostraciones robóticas en pruebas reales. Sin embargo, en el momento de redactar esta ficha los pesos no están publicados: el repositorio anuncia que la release está en preparación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model sobre Wan2.2 5B, con rama de control y action expert; selector de segmentos JEV basado en vision-language model |
| Parametros totales | 5B en el world action model (Wan2.2 5B); el selector JEV no especifica tamaño |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints pendientes de publicación) |

## Arquitectura y entrenamiento

JEV-WAM se compone de dos módulos acoplados. El primero es JEV, un vision-language model alineado con el espacio de acción EGO que actúa como selector de segmentos: observa la demostración y el estado actual y decide qué fragmento de la secuencia imitar a continuación. El segundo es un world action model derivado de Wan2.2 5B, con una rama de control y un action expert, que traduce esa selección en acciones del robot. La innovación central es el espacio EGO, que unifica manos humanas y pinzas robóticas en una representación de eventos de poses y aperturas de pinza virtual, de modo que el aprendizaje de imitación en contexto puede realizarse únicamente con pares de trayectorias de robot.

El entrenamiento combina vídeo humano ego con trayectorias robóticas. Según la model card, el modelo aprende imitación en contexto a partir de pares de trayectorias de robot una vez alineado el espacio de acciones, lo que permite generalizar a escenas y tareas no vistas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Imitación en contexto de tareas de manipulación a partir de demostraciones, sin actualización de pesos.
- Transferencia de vídeo humano en primera persona (mano desnuda) a ejecución robótica zero-shot.
- Selección automática del segmento de demostración a imitar mediante el módulo JEV.
- Generalización a escenas no vistas y a tareas reservadas (held-out).
- Codificación unificada de acciones humanas y robóticas en el espacio EGO.
- Modelado de mundo y acción sobre la base generativa de Wan2.2 5B.
- Capacidades de visión-lenguaje a través del selector JEV.
- Soporte de tool calling, agentes multi-paso o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Programación de robots por demostración: un operario graba la tarea con la mano y el robot la ejecuta en su propia celda, reduciendo el tiempo de puesta a punto frente a la teleoperación clásica.
- Manipulación en entornos domésticos: el modelo permite enseñar tareas cotidianas (abrir cajones, colocar objetos) con un solo vídeo, aprovechando la generalización a escenas no vistas medida en RoboTwin 2.0.
- Prototipado rápido en laboratorio: investigadores pueden evaluar políticas de imitación sin recolectar grandes volúmenes de trayectorias robóticas, al apoyarse en vídeo humano ego.
- Formación de operarios: el sistema puede replicar gestos demostrados por personal experto y servir como referencia de ejecución en tareas repetitivas.
- Benchmarking de imitación en contexto: el modelo y sus resultados en RoboTwin 2.0 (63,1 % en escenas no vistas, 36,4 % en tareas held-out) sirven como línea base para comparar nuevos métodos.
- Investigación en world models aplicados a robótica: la combinación de un VLM selector con un world action model sobre Wan2.2 5B es un banco de pruebas para estudiar planificación y control generativo.
- Despliegue en robótica colaborativa: la retención del 90 % del éxito de demostraciones robóticas con entrada de vídeo humano sugiere su uso en celdas donde no es viable teleoperar el robot.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| RoboTwin 2.0 (escenas no vistas) | Tasa de éxito | 63,1 % |
| RoboTwin 2.0 (tareas held-out) | Tasa de éxito | 36,4 % |
| Robot real (vídeo de mano desnuda, zero-shot) | Retención respecto a demostración robótica | 90 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El world action model se basa en Wan2.2 5B, pero no se especifican requisitos de memoria ni cuantizaciones soportadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el repositorio de código (github.com/primorLee/JEV-WAM) incluirá instrucciones de inferencia según el plan de release.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEV-WAM | 5B (world action model) | no disponible | World action model + VLM selector, imitación en contexto desde vídeo humano | no disponible | Pesos pendientes de publicación |
| Modelos de imitación robótica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos no están publicados: el repositorio indica que la release está en preparación y los checkpoints (selector JEV, world action model con rama de control y action expert) aún no están disponibles.
- Licencia no especificada, lo que impide evaluar el uso comercial.
- El rendimiento cae de forma notable en tareas held-out (36,4 % frente a 63,1 % en escenas no vistas), lo que sugiere limitaciones de generalización a tareas nuevas.
- Los resultados se han medido principalmente en RoboTwin 2.0 y en un robot real; la transferencia a otras plataformas no está documentada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Al ser un modelo de investigación, no se documentan garantías de robustez para producción ni protocolos de seguridad en manipulación física.

## Enlaces

- Hugging Face: https://huggingface.co/wenqqqq/JEV-WAM
- Página del proyecto: https://primorlee.github.io/JEV-WAM/
- Código: https://github.com/primorLee/JEV-WAM
- Dataset: https://huggingface.co/datasets/wenqqqq/JEV-WAM
- arXiv: https://arxiv.org/abs/2612.09104
