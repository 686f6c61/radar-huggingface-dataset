# TTAer/so101-smolvla-sim-real-10task

## Resumen

SO-101 SmolVLA sim-real 10task es una politica de robotica del tipo vision-language-action (VLA) construida sobre el modelo base lerobot/smolvla_base y afinada por el autor TTAer. Su proposito es unificar en una sola politica y un unico juego de pesos el control de un brazo robotico SO-101 tanto en simulador como en el robot fisico, empleando la misma convencion de acciones y estados en ambos entornos (angulos articulares en grados, pinza en porcentaje de recorrido de 0 a 100 y un orden de canales fijo). El modelo resuelve el problema del salto sim2real en tareas de pick-and-place de manipulacion de escritorio.

Se trata de un modelo de aproximadamente 450 millones de parametros (450.046.176 segun los metadatos del Hub) almacenado en formato safetensors con un tamano de repositorio de 0,9 GB. Se ha afinado con todos los parametros (vision encoder incluido), lo que eleva los parametros entrenables a 403M frente a los 100M de la configuracion por defecto. El entrenamiento combina 3698 episodios (1.280.507 fotogramas) repartidos en 10 tareas, mezclando datos de simulacion y de teleoperacion real.

Es relevante porque demuestra un flujo de trabajo de sim2real con una unica interfaz de accion, y porque publica resultados de aceptacion en simulacion con intervalos de confianza. No obstante, el propio autor advierte de que el rendimiento en el robot fisico no se ha medido en esta iteracion, por lo que la validacion real queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; pesos completos afinados |
| Parametros totales | 450.046.176 (~450M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; instrucciones en texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es un afinado completo de lerobot/smolvla_base, una politica VLA que combina un codificador visual, un modelo de lenguaje y un modulo de accion que emite comandos de articulaciones. A diferencia de la configuracion por defecto, aqui se activan `freeze_vision_encoder=false` y `train_expert_only=false`, de modo que se entrenan 403M de los 450M de parametros. La salida de acciones sigue una convencion unica: canales `shoulder_pan/shoulder_lift/elbow_flex/wrist_flex/wrist_roll/gripper`, angulos en grados, pinza en porcentaje de recorrido y lecturas alineadas a la rejilla de un encoder de 12 bits.

El entrenamiento utilizo 3698 episodios y 1.280.507 fotogramas en 10 tareas: 1498 episodios de simulacion (dataset so101-sim-pickplace-v2) y 2200 episodios de teleoperacion real procedentes de ModelScope (9 tareas). Las tareas `cube` y `can` existen en ambos lados y comparten el mismo texto de instruccion, por lo que se agrupan bajo un mismo identificador de tarea. Se entreno con 6 GPU A800 mediante `accelerate` en DDP, batch de 16 por proceso (efectivo 96), learning rate 5e-5, warmup de 2000 pasos y decaimiento coseno hasta 30000 pasos (2,22 epocas), con seis tecnicas de aumento de imagen activadas (brillo, contraste, tono, saturacion, nitidez y afin). No se documentan fases de RLHF ni DPO.

## Capacidades

- Control de manipulacion robotica: genera comandos de articulacion para un brazo SO-101 en tareas de pick-and-place.
- Percepcion visual multimodal: procesa imagenes de camara (camara cenital y de muneca) junto con instrucciones en texto.
- Ejecucion de instrucciones en lenguaje natural asociadas a tareas concretas (recoger cubo, cubo pequeno o lata y depositarlos en el contenedor).
- Politica unica para simulacion y robot real con la misma convencion de accion y estado.
- Generalizacion entre objetos de distinto tamano y tipo dentro del dominio de pick-and-place.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible.

## Casos de uso

- Validacion de politicas sim2real: emplear el modelo en el simulador so101_sim para medir tasas de exito antes de transferir los pesos al robot fisico, aprovechando que comparte la misma interfaz de accion.
- Automatizacion de pick-and-place en laboratorio: recogida y deposito de cubos y latas en un contenedor con el brazo SO-101, tarea para la que el modelo reporta entre el 90% y el 96% de exito en simulacion.
- Generacion de datos sinteticos y evaluacion comparativa: usar el modelo como referencia para comparar estrategias de aumento de imagen o de mezcla sim-real en nuevos afinados.
- Prototipado de estaciones de manipulacion de escritorio: desplegar el modelo como punto de partida en un banco de pruebas con camara cenital y de muneca antes de adaptarlo a objetos propios.
- Investigacion en aprendizaje por imitacion: partir de un checkpoint ya afinado con todos los parametros para estudiar el efecto de congelar o no el codificador visual.
- Docencia y reproduccion de experimentos: replicar el pipeline de evaluacion con `lerobot-eval` y los parametros de entorno documentados para verificar los resultados publicados.

## Benchmarks y rendimiento

Resultados de aceptacion en simulacion con el checkpoint final (30000 pasos), 50 episodios por escenario:

| Tarea | Tasa de exito | IC 95% |
|---|---|---|
| Pick up a cube and place in the bin | 94,0% (47/50) | [83,5%, 98,7%] |
| Pick up a small cube and place in the bin | 90,0% (45/50) | [78,2%, 96,7%] |
| Pick up a can and place in the bin | 96,0% (48/50) | [86,3%, 99,5%] |

Los tres limites inferiores del intervalo de confianza superan el 70%. No se han publicado resultados de rendimiento en el robot fisico en esta iteracion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M de parametros en safetensors y un repositorio de 0,9 GB, la inferencia en precision completa requiere del orden de 2 GB de pesos, mas el coste de las imagenes de entrada.
- GPU recomendadas: el entrenamiento se realizo con 6 GPU A800. Para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 450M de parametros, aunque no se documenta una configuracion probada.
- Opciones de despliegue: evaluacion mediante `lerobot-eval` con `--policy.path` apuntando al repositorio y el entorno `so101_sim`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponible. La evaluacion documentada usa `--env.fps=30`, `episode_length=500`, resolucion 640x480 y modo de control `pd_joint_pos`.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| TTAer/so101-smolvla-sim-real-10task | ~450M | VLA afinada para SO-101 | no disponible | apache-2.0 | Afinado completo sim+real, 10 tareas |
| lerobot/smolvla_base | no disponible (base) | VLA base | no disponible | no disponible | Modelo base; por defecto entrena ~100M con vision congelada |
| Otros VLA de robotica | no disponible | VLA | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El rendimiento en el robot fisico no se ha medido en esta iteracion; la transferencia real debe validarse por cuenta propia.
- La evaluacion en simulacion exige pasar explicitamente los cuatro parametros `--env.*` (tipo, tarea, modo de control y resolucion); omitirlos provoca un comportamiento silenciosamente incorrecto que se interpreta erroneamente como falta de aprendizaje.
- El dominio de tareas esta acotado a 10 tareas de pick-and-place sobre cubos y latas; no se documenta generalizacion fuera de ese conjunto.
- Riesgo de sobreajuste a la convencion de camaras (cenital y de muneca) y al orden de canales especificados.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion en el sentido linguistico: no aplica de forma directa, pero si existe riesgo de acciones erroneas ante instrucciones fuera de distribucion.
- Licencia apache-2.0, que permite uso comercial, aunque no se detallan restricciones adicionales sobre los datos de entrenamiento de terceros (ModelScope).
- No se documentan idiomas soportados ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TTAer/so101-smolvla-sim-real-10task
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de simulacion: https://huggingface.co/datasets/Harrysunshine/so101-sim-pickplace-v2
