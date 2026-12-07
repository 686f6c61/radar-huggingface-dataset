# RoboCodeVerse/RoboCodeVerse-policy

## Resumen

RoboCodeVerse-policy es un checkpoint de política de manipulación robótica basado en nubes de puntos, publicado por el equipo RoboCodeVerse junto al paper *RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation*. No es un modelo de lenguaje: es una red neuronal que, dada una nube de puntos parcial de una sola vista y un punto de prompt sobre la parte articulada que se quiere abrir, predice el flujo de articulación por punto, una puntuación de agarre y una pose de agarre.

El modelo sigue la arquitectura FlowBot3D, con un DGCNN de 5,3 millones de parámetros y cabezas de predicción para flujo, score y pose. Se publican dos checkpoints, `robocodeverse_pointcloud_kitchen10k.pt` y `robocodeverse_pointcloud_general10k.pt`, entrenados exclusivamente con 10.000 activos generados por el pipeline del proyecto (9.955 y 9.252 activos con datos de entrenamiento respectivamente). Todas las etiquetas provienen del simulador, sin anotación humana.

Su relevancia radica en el enfoque de escalado: generar activos articulados verificados en simulación como código para entrenar políticas de manipulación sin depender de datasets reales anotados. Los checkpoints alcanzan un 59,5 % y un 52,5 % de éxito en tareas held-out de RoboCasa y PartNet-Mobility, en línea con las medias del paper (58,1 % y 50,6 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DGCNN (Dynamic Graph CNN) sobre nube de puntos, con cabezas de flujo de articulación, score de agarre y pose de agarre |
| Parametros totales | 5,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de nube de puntos de una sola vista) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La política se basa en un DGCNN de 5,3 M de parámetros que recibe una nube de puntos parcial de una sola vista junto con un canal de prompt de punto que indica la parte a abrir. La red predice, por cada punto, el flujo de articulación, una puntuación de agarre y una pose de agarre. El diseño sigue la receta de FlowBot3D y todas las etiquetas de entrenamiento se generan en el simulador.

Ambos checkpoints comparten hiperparámetros: 156.300 pasos de gradiente, anchura 4, cabeza de pose de agarre y canal de prompt de punto. El checkpoint `kitchen10k` se entrena con 9.955 activos del conjunto `kitchen10k` y se evalúa en 279 tareas sobre fixtures de RoboCasa; el checkpoint `general10k` se entrena con 9.252 activos del conjunto `general10k` y se evalúa en 120 tareas sobre objetos de PartNet-Mobility. Cada archivo publicado es el mejor de tres semillas de entrenamiento; el paper reporta la media sobre semillas.

## Capacidades

- Predicción de flujo de articulación por punto a partir de una nube de puntos parcial de una sola vista.
- Estimación de pose de agarre y puntuación de agarre para partes articuladas (puertas, cajones, tapas, etc.).
- Manipulación guiada por prompt de punto: el usuario indica sobre qué parte actuar.
- Generalización a objetos articulados de RoboCasa y PartNet-Mobility con los checkpoints correspondientes.
- Ejecución one-shot con un ejecutor scripted por defecto (sin bucle de control aprendido).
- No soporta tool calling, agentes, texto, visión RGB ni audio.

## Casos de uso

- Apertura de puertas y cajones en entornos de cocina simulados: el checkpoint `kitchen10k` predice el flujo de articulación y la pose de agarre sobre fixtures de RoboCasa, adecuado para benchmarking de manipulación articulada en simulación.
- Manipulación de objetos cotidianos de PartNet-Mobility: el checkpoint `general10k` generaliza a 120 tareas held-out sobre objetos articulados diversos, útil para evaluar transferencia entre categorías.
- Generación de datos de entrenamiento sintéticos: la política sirve como baseline para comparar políticas entrenadas con activos generados por el pipeline RoboCodeVerse frente a alternativas.
- Investigación en sim-to-real: al entrenarse solo con etiquetas de simulador, es un punto de partida para estudiar la brecha sim-to-real en manipulación articulada.
- Evaluación reproducible de políticas de nube de puntos: los testsets de `robocodeverse/testsets/` permiten reconstruir las tareas held-out desde las descargas originales de RoboCasa y PartNet-Mobility.
- Prototipado de pipelines de agarre: la cabeza de pose y score de agarre puede integrarse en un planificador de agarre para partes articuladas en escenarios simulados.
- Docencia e investigación en robótica: modelo ligero (5,3 M de parámetros) que cabe en cualquier GPU y permite experimentar con flujos de articulación sin infraestructura pesada.

## Benchmarks y rendimiento

| Checkpoint | Conjunto de entrenamiento | Test held-out | Este checkpoint | Media del paper (3 semillas) |
|---|---|---|---|---|
| `robocodeverse_pointcloud_kitchen10k.pt` | kitchen10k (9.955 activos) | 279 tareas en fixtures de RoboCasa | 59,5 % (semilla 1) | 58,1 % |
| `robocodeverse_pointcloud_general10k.pt` | general10k (9.252 activos) | 120 tareas en objetos de PartNet-Mobility | 52,5 % (semilla 1) | 50,6 % |

El éxito se define como que la articulación se abra al menos el 50 % de su rango con el ejecutor scripted por defecto (one-shot, semilla 0). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el checkpoint ocupa del orden de decenas de MB en FP32, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el cuello de botella será el procesamiento de nubes de puntos y el simulador, no el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con suficiente memoria para el simulador y el preprocesado de nubes de puntos.
- Opciones de despliegue: inferencia directa con PyTorch usando el repositorio `robocodeverse` (comando `robocodeverse/policy/jaw.py roll`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboCodeVerse-policy (este) | 5,3 M | Nube de puntos + prompt de punto | Flujo de articulación, score y pose de agarre | Apache-2.0 | Hugging Face |
| FlowBot3D | no disponible en la información | Nube de puntos + prompt de punto | Flujo de articulación y agarre | no disponible | referencia arquitectónica citada |
| Otras políticas de manipulación articulada | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar cualitativamente con FlowBot3D, del que este modelo adopta la receta. No se dispone de datos de benchmarks de alternativas en la información disponible.

## Limitaciones y advertencias

- Modelo de robótica, no de lenguaje: no procesa texto, imágenes RGB ni audio; cualquier uso fuera de manipulación articulada sobre nubes de puntos no está soportado.
- Entrenado exclusivamente con datos de simulador; el rendimiento en el mundo real (sim-to-real) no está documentado y puede degradarse.
- Requiere una nube de puntos parcial de una sola vista y un prompt de punto sobre la parte a manipular; no hay detección autónoma de la parte objetivo.
- El éxito se mide con un ejecutor scripted one-shot; no se reporta rendimiento con control aprendido o en bucle cerrado.
- Los checkpoints publicados son el mejor de tres semillas, no la media; los números pueden ser ligeramente optimistas respecto a la media del paper.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con activos generados, puede heredar sesgos de la distribución de objetos del pipeline.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero las predicciones de flujo y pose pueden ser incorrectas en objetos fuera de distribución.
- Licencia Apache-2.0 permite uso comercial; se solicita citar el paper al usar las políticas (BibTeX pendiente de la publicación en arXiv).
- El repositorio tiene 0 GB y 0 descargas en el momento de la consulta; verificar la disponibilidad real de los archivos antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RoboCodeVerse/RoboCodeVerse-policy
- Dataset de activos: https://huggingface.co/datasets/RoboCodeVerse/RoboCodeVerse-assets
- Página del proyecto: https://adonis-galaxy.github.io/RoboCodeVerse/
- Código: https://github.com/Adonis-galaxy/RoboCodeVerse
- Paper: arXiv link pendiente de publicación (no disponible)
