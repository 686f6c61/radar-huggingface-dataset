# purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_act

## Resumen

El modelo `orange_cube_pick_place_box_5pos_50ep_v1_pc_act` es una politica de control robotico entrenada con el algoritmo ACT (Action Chunking with Transformers) y publicada por el usuario `purpleoak` en Hugging Face bajo el ecosistema LeRobot. No se trata de un modelo de lenguaje, sino de un modelo de imitacion (behavior cloning) que mapea observaciones visuales y de estado del robot a secuencias de acciones motoras. El identificador del modelo indica una tarea concreta: recoger un cubo naranja y colocarlo en una caja, con cinco posiciones de destino posibles, entrenado durante 50 epocas sobre un dataset propio.

El modelo se distribuye en formato safetensors y esta pensado para su uso directo con la libreria LeRobot, que proporciona las utilidades de entrenamiento, evaluacion y despliegue en robots reales. La relevancia de este tipo de publicaciones es practica: permite reproducir y reutilizar una politica entrenada para una tarea de manipulacion concreta sin partir de cero, y sirve como referencia de como se organizan los artefactos de ACT en el ecosistema LeRobot.

La informacion publica disponible es muy limitada: no hay model card descriptiva, no se declara licencia, no se especifican idiomas (no aplica en sentido estricto a un modelo robotico) y no hay resultados de benchmarks ni metricas de exito reportadas. Esta ficha se limita por tanto a lo que puede inferirse del identificador, los tags y el paper de referencia (arxiv:2304.13705, el paper de ACT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), segun tag y paper de referencia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ACT opera sobre ventanas de observacion de horizonte fijo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robotico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | purpleoak/orange_cube_pick_place_box_5pos_v1_pc |
| Tarea | pick and place de cubo naranja en caja, 5 posiciones |
| Epocas de entrenamiento | 50 |

## Arquitectura y entrenamiento

El tag `act` y la referencia `arxiv:2304.13705` apuntan al algoritmo Action Chunking with Transformers, presentado en el paper "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware". ACT es un transformer que, a partir de observaciones (imagenes de camara y estado de las articulaciones), predice un chunk de acciones futuras en lugar de una sola accion por paso. Esta prediccion por bloques reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion fina. La arquitectura habitual de ACT combina un codificador visual (tipicamente ResNet) con un transformer encoder-decoder y una cabeza que produce la secuencia de acciones.

El entrenamiento se realizo sobre el dataset `purpleoak/orange_cube_pick_place_box_5pos_v1_pc`, con 50 epocas segun indica el nombre del modelo. No se dispone de informacion sobre el numero de demostraciones, la composicion exacta del dataset, las camaras utilizadas, la frecuencia de control ni si se aplicaron tecnicas de aumento de datos. Tampoco consta si hubo validacion o seleccion de checkpoint por metrica de exito. Toda esta informacion seria necesaria para evaluar la calidad del entrenamiento y no esta publicada.

## Capacidades

- Ejecucion de una tarea de manipulacion pick and place: recoger un cubo naranja y depositarlo en una caja.
- Generalizacion a cinco posiciones de destino distintas, segun el identificador `5pos`.
- Control motor a partir de observaciones visuales y de estado del robot (entrada multimodal vision + propriocepcion).
- Prediccion de chunks de acciones (horizonte de accion fijo definido por la configuracion de ACT).
- Integracion con el stack LeRobot para entrenamiento, evaluacion y despliegue en hardware real.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades linguisticas: es una politica de control, no un modelo de lenguaje.
- No se declaran capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de experimentos de imitacion: cargar la politica con LeRobot y evaluarla sobre el mismo entorno o uno equivalente para verificar el pipeline de entrenamiento y despliegue.
- Base para fine-tuning en tareas similares: usar los pesos como punto de partida y reentrenar con un dataset propio de pick and place, reduciendo el coste frente a entrenar desde cero.
- Benchmark interno de manipulacion: comparar el rendimiento de esta politica ACT con otras variantes (por ejemplo, Diffusion Policy) sobre la misma tarea y hardware.
- Docencia y formacion en robotica de imitacion: ejemplo completo de artefacto ACT con dataset asociado, util para explicar el flujo observacion-accion y el chunking de acciones.
- Prototipado de automatizacion de pick and place en laboratorio: desplegar en un brazo de bajo coste para validar la viabilidad de una celda de recogida y colocacion antes de invertir en una solucion industrial.
- Investigacion en generalizacion posicional: el sufijo `5pos` permite estudiar como se comporta la politica ante variaciones en la posicion de destino dentro de una misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No consta tasa de exito, numero de demostraciones, ni metricas de evaluacion en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano del checkpoint y del codificador visual, que no se declaran. Una politica ACT tipica es ligera (decenas de millones de parametros) y suele caber en GPUs de consumo, pero no puede confirmarse sin datos del checkpoint.
- GPU recomendadas: no disponible. Para entrenamiento, ACT se ha entrenado historicamente en GPUs de gama media (RTX 3090/4090, A100); para inferencia suele bastar una GPU modesta o incluso CPU en algunos casos, sin datos confirmados.
- Cabe en GPU de consumo: probablemente si, dado el tamano tipico de ACT, pero no confirmado para este checkpoint concreto.
- Opciones de despliegue: LeRobot (libreria declarada). No consta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orange_cube_pick_place_box_5pos_50ep_v1_pc_act | ACT | Pick and place cubo naranja, 5 posiciones | no disponible | no disponible | Hugging Face (lerobot) |
| Otras politicas ACT en LeRobot Hub | ACT | Tareas de manipulacion variadas | no disponible | variable | Hugging Face |
| Diffusion Policy (referencia) | Diffusion | Manipulacion visomotora | no disponible | codigo abierto (paper) | Repositorios de investigacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. La comparacion se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Ausencia de model card: no hay descripcion de la tarea exacta, el entorno, las camaras ni las condiciones de entrenamiento, lo que dificulta la reproducibilidad.
- Licencia no declarada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Sin metricas de exito: no se conoce la tasa de acierto de la politica, por lo que no debe considerarse validada para produccion.
- Especificidad de la tarea: la politica esta entrenada para un cubo naranja, una caja y cinco posiciones concretas; es probable que falle ante cambios de objeto, iluminacion, camara o disposicion.
- Riesgo de sobreajuste al entorno de entrenamiento: 50 epocas sin datos de validacion publicados no permiten descartar overfitting.
- Sin soporte linguistico ni de razonamiento: no es adecuada para tareas de texto, codigo o agentes conversacionales.
- Sesgos: no aplica en el sentido de sesgos linguisticos, pero puede heredar sesgos del dataset de demostraciones (posiciones, velocidades, trayectorias del operador).
- Dependencia del stack LeRobot: el uso fuera de esta libreria requiere conversion manual del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_act
- Dataset asociado: https://huggingface.co/datasets/purpleoak/orange_cube_pick_place_box_5pos_v1_pc
- Paper de ACT (arxiv:2304.13705): https://arxiv.org/abs/2304.13705
- LeRobot (libreria): https://github.com/huggingface/lerobot
