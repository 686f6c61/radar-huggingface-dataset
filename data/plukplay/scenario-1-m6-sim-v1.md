# plukplay/scenario-1-m6-sim-v1

## Resumen

`plukplay/scenario-1-m6-sim-v1` es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) entrenado con la librería LeRobot y publicado por el usuario plukplay. El modelo resuelve una tarea de manipulación muy concreta: recoger una manzana situada en el soporte M6 mediante un brazo MechArm270 equipado con ventosa de succión, en el entorno de simulación MuJoCo denominado Northstar. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino una política de control visuomotor que mapea observaciones (imágenes de cámara, articulaciones medidas y realimentación de vacío simulada) a acciones de movimiento y control de bomba.

La relevancia del checkpoint es acotada y experimental: el autor documenta cinco recogidas exitosas en cinco intentos consecutivos partiendo siempre de la misma pose articular, con una manzana en el soporte M6, siete soportes vacíos y una cesta de destino roja. La puerta de validación mide repetibilidad en simulación con reinicio fijo; el rendimiento sobre el brazo físico no se ha medido. Con 22,77 millones de parámetros y un repositorio de 0,1 GB, es un artefacto ligero pensado para reproducir un escenario de banco de pruebas, no para despliegue comercial.

El modelo se publica sin model card extensa más allá de la descripción del escenario, sin licencia declarada y sin métricas de benchmarks estándar. Su interés principal reside en servir como ejemplo reproducible de un pipeline LeRobot ACT con control aprendido de ventosa en MuJoCo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política visuomotora de imitación |
| Parametros totales | 22.768.282 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observación definidas por la configuración ACT) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (modelo robótico, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tres ficheros: pesos ACT, configuración del modelo y metadatos de waypoints) |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 0,1 GB |
| Entorno de entrenamiento/evaluación | MuJoCo, escenario Northstar, brazo MechArm270 con ventosa |
| Control de efector | bomba de vacío aprendida (`learned_pump=True`) |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking Transformer), un transformer de imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas. En este checkpoint, la política incorpora control aprendido de la bomba de vacío, de modo que el modelo no solo genera comandos de movimiento articular, sino también la señal de activación de succión. El pipeline se apoya en el controlador front-pick de Northstar, que aporta el objetivo derivado de cámara, las articulaciones medidas y la realimentación de vacío simulada.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de demostraciones ni si se aplicaron técnicas de RLHF o ajuste fino posteriores. La model card únicamente describe el protocolo de evaluación: cada rollout parte de la misma pose articular, con una manzana en el soporte M6 y siete soportes vacíos, y se considera éxito una aproximación frontal, 100 ms de carga continua sobre segmentos separados del borde de la ventosa antes de la adhesión y una manzana liberada que permanezca al menos un segundo en la cesta. El autor reporta cinco éxitos en cinco intentos bajo este protocolo de reinicio fijo.

## Capacidades

- Control visuomotor de manipulación: genera comandos de movimiento del brazo MechArm270 a partir de observaciones de cámara y estado articular.
- Recogida con ventosa: aproximación frontal al objeto, activación de succión y transporte hasta la cesta de destino.
- Control aprendido de la bomba de vacío integrado en la política (`learned_pump=True`).
- Ejecución de waypoints: el checkpoint incluye metadatos de waypoints que estructuran la secuencia de la tarea.
- Repetibilidad en simulación: validado con reinicio fijo en el gemelo MuJoCo Northstar.
- Integración con LeRobot: carga mediante `snapshot_download` y la clase `WaypointACT`.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de imitación robótica: sirve para replicar el escenario de recogida en MuJoCo Northstar y verificar la repetibilidad reportada con reinicio fijo, usando los tres ficheros del checkpoint y el controlador front-pick.
- Banco de pruebas de pipelines LeRobot: permite validar la integración de `WaypointACT` con `learned_pump=True` en un flujo de entrenamiento y evaluación de políticas ACT antes de escalar a tareas propias.
- Estudio de control de ventosa aprendido: el checkpoint es útil para analizar cómo una política ACT aprende a coordinar aproximación, carga de vacío y liberación en un objeto concreto (manzana en soporte M6).
- Docencia y demostraciones de robótica de manipulación: escenario acotado y reproducible para ilustrar conceptos de imitación, chunking de acciones y evaluación con criterios de éxito medibles.
- Punto de partida para ajuste fino: al ser un checkpoint ACT ligero (22,77 M de parámetros, 0,1 GB), puede servir como inicialización para tareas de recogida similares en el mismo brazo o gemelo digital.
- Comparación de controladores: permite contrastar el controlador front-pick de Northstar frente a alternativas de planificación clásica en el mismo escenario simulado.
- Validación de criterios de éxito: útil para probar implementaciones de las condiciones de la puerta (100 ms de carga continua, permanencia de un segundo en la cesta) en pipelines de evaluación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es cualitativo y específico del escenario: cinco recogidas exitosas en cinco intentos consecutivos en el gemelo MuJoCo Northstar, con reinicio fijo y criterios de éxito definidos. No hay métricas de éxito sobre hardware físico ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,77 M de parámetros en safetensors, el peso de los pesos ronda decenas de megabytes, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con suficiente memoria para el renderizado del entorno MuJoCo y el modelo (por ejemplo, RTX 3060 o superior) sería suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint, si bien el cuello de botella probable es la simulación MuJoCo y el pipeline de percepción, no los pesos.
- Opciones de despliegue: carga mediante `snapshot_download` de Hugging Face y la clase `WaypointACT` de LeRobot, con el controlador front-pick de Northstar en el `PYTHONPATH`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints ACT comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Alcance extremadamente estrecho: entrenado y validado para una única tarea (manzana en el soporte M6 del escenario Northstar) con un brazo y efector concretos.
- Evaluación solo en simulación con reinicio fijo: el propio autor indica que el rendimiento sobre el brazo físico no se ha medido; la repetibilidad reportada no garantiza generalización a posiciones iniciales, objetos o entornos distintos.
- Sin licencia declarada: no se especifican condiciones de uso comercial, redistribución ni modificación; debe tratarse como no apto para producción hasta aclarar la licencia.
- Sin datos de sesgos, alucinación o robustez: al no ser un modelo de lenguaje, las categorías habituales no aplican, pero tampoco hay información sobre robustness ante cambios de iluminación, oclusiones o variaciones del objeto.
- Dependencia de un controlador externo: requiere el controlador front-pick de Northstar y el entorno MuJoCo para funcionar; no es un artefacto autónomo.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- Sin información sobre el dataset de entrenamiento ni sobre posibles sobreajustes al escenario de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plukplay/scenario-1-m6-sim-v1
- LeRobot (librería): no disponible en la información proporcionada
- Repositorio Northstar / controlador front-pick: no disponible en la información proporcionada
- Paper de ACT (Action Chunking Transformer): no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
