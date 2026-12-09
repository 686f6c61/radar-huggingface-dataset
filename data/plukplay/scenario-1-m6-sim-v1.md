# plukplay/scenario-1-m6-sim-v1

## Resumen

plukplay/scenario-1-m6-sim-v1 es un checkpoint de politica robotica basado en la arquitectura ACT (Action Chunking Transformer) publicado por el usuario plukplay en Hugging Face. No es un modelo de lenguaje: es un modelo de imitacion para manipulacion robotica, entrenado y evaluado exclusivamente en simulacion MuJoCo mediante el gemelo digital "Northstar" del brazo MechArm270. Su tarea concreta es recoger una manzana del soporte M6 y depositarla en una cesta roja, controlando la bomba de succion durante el agarre.

El modelo tiene 22.768.282 parametros (22,7 M) y se distribuye en formato safetensors bajo la libreria lerobot, con un tamano de repositorio de 0,1 GB. La model card documenta una campana de validacion en simulacion con 30/30 ejecuciones de confirmacion correctas y 75/75 intentos exitosos en el historial completo de la etapa, siempre partiendo de la misma pose articular inicial y con condiciones de dispositivo calibradas. El checkpoint incorpora un runtime especifico ("Northstar") con manifiesto SHA-256 para verificar los ficheros fuente.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline ACT completo (registro de estacion, transformacion de waypoints, control de bomba aprendido, criterios de exito medibles) para quien investigue imitacion en simulacion con LeRobot y MuJoCo. No hay evidencia de transferencia al brazo fisico: la propia model card indica que el rendimiento fisico permanece sin medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), politica de imitacion visomotora |
| Parametros totales | 22.768.282 (22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte de accion lo define el chunking de ACT) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de robotica; sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | robotics |
| Entorno de entrenamiento/evaluacion | MuJoCo (gemelo digital Northstar, brazo MechArm270) |
| SHA-256 de pesos | b138691c066f1598acdc452a5ed426a174844e90b280c55838195367a727eed0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales y del estado articular medido. En este caso concreto, la politica recibe imagenes de camara y articulaciones medidas a traves de un adaptador, y emite comandos de waypoints mas el control de la bomba de succion. El checkpoint se denomina "waypoint ACT", lo que sugiere una variante que predice puntos de paso intermedios en lugar de acciones densas, con una transformacion de plan (`plan_transform`) que desplaza los waypoints de entrega segun la calibracion de la estacion.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de demostraciones, ni si se aplico RLHF/DPO (procedimientos no habituales en imitacion robotica). La model card describe la evaluacion, no el entrenamiento: campana en simulacion con criterios de exito explicitos (aproximacion frontal, 100 ms de carga continua sobre segmentos separados del borde de la ventosa antes del agarre, retirada de al menos 20 mm, y al menos un segundo de contencion asentada en la cesta). El driver LeLab limita las escrituras a 2 grados respecto a la posicion medida con intervalos minimos de 0,30 s, y se respetan los limites originales de 8 grados en frontal y 18 grados en muneca. La innovacion destacable no es arquitectonica sino de ingenieria de evaluacion: registro de estacion por camara, verificacion criptografica del runtime y criterios de exito medibles y repetibles.

## Capacidades

- Manipulacion robotica de pick-and-place: recogida de una manzana desde el soporte M6 y deposito en una cesta roja dentro del gemelo digital MuJoCo.
- Control de efector final con succion: activa y libera la bomba aprendida durante el rollout, con requisitos de contacto cargado verificables.
- Prediccion de waypoints con transformacion de plan: ajusta los puntos de entrega a partir de la pose de camara y la posicion medida de la cesta antes del primer pick.
- Entrada multimodal: imagenes de camara simulada mas articulaciones medidas a traves de un adaptador.
- Robustez a variaciones de calibracion en simulacion: 10/10 con camara elevada y bajada en M6 fijo; tolera cambios de +-3 mm de altura de camara emparejados con desplazamientos de la cesta de (+3, -2) mm y (-3, +2) mm.
- Repetibilidad con reset fijo: 5/5 picks consecutivos desde la misma pose articular inicial en cada configuracion.
- Ejecucion programatica via API Python (`WaypointACT`, `register_station`, `arm_trial`) y via script de linea de comandos (`reliability.py --repeat`).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Validacion de pipelines de imitacion en simulacion: usar el checkpoint como referencia reproducible para comprobar que un entorno MuJoCo, un driver tipo LeLab y un harness de evaluacion funcionan de extremo a extremo antes de entrenar politicas propias.
- Pruebas de regresion de runtime roboticos: el script `reliability.py` con `--repeat` permite lanzar campanas de N intentos con reset fijo y detectar regresiones en el adaptador, el driver o el gemelo digital comparando contra el historial 75/75 documentado.
- Calibracion de estaciones simuladas: emplear `register_station` y la transformacion de plan para estudiar como afectan pequenos desplazamientos de camara y cesta a la tasa de exito, con pares de perturbacion ya caracterizados (+-3 mm de altura, desplazamientos de 2-3 mm en X/Y).
- Investigacion en control de succion: el modelo incorpora una bomba aprendida y criterios de contacto cargado (100 ms sobre segmentos separados del borde); sirve de base para estudiar estrategias de agarre por vacio en simulacion.
- Docencia y divulgacion de robotica de imitacion: ejemplo completo y ligero (0,1 GB, 22,7 M de parametros) para explicar ACT, chunking de acciones y evaluacion con criterios de exito formales en un curso o taller.
- Base para comparativas de arquitecturas: al ser un checkpoint ACT con metrica de exito binaria y entorno fijado, permite contrastar variantes (por ejemplo, politicas densas frente a waypoints) bajo el mismo harness.
- Integracion en CI de un laboratorio de robotica: verificar el SHA-256 de pesos y de los ficheros fuente del manifiesto en cada build para garantizar que la evaluacion se ejecuta contra el artefacto correcto.

## Benchmarks y rendimiento

Los unicos resultados publicados son de exito en simulacion, no benchmarks estandar de ML (MMLU, HumanEval, GSM8K no aplican a este modelo).

| Evaluacion | Entorno | Resultado |
|---|---|---|
| Confirmacion de campana de dispositivo | MuJoCo Northstar, M6, reset fijo | 30/30 ejecuciones con 30 depositos verificados |
| Historial completo de la etapa | MuJoCo Northstar, M6 | 75/75 intentos (incluye desarrollo y reintentos) |
| Repetibilidad por combinacion (3 estaciones x 2 anchos de juego) | MuJoCo Northstar | 5/5 consecutivos en cada combinacion |
| Picks consecutivos con reset fijo en M6 | MuJoCo Northstar | 5/5 |
| Camara elevada / camara bajada en M6 fijo | MuJoCo Northstar | 10/10 (5 + 5) |
| Ruta de entrega fija con cesta desplazada (evaluacion previa) | MuJoCo Northstar | 5/10 |
| Rendimiento en brazo fisico | no disponible (sin medir) | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 22,7 M de parametros, los pesos en fp32 ocupan aproximadamente 91 MB y en fp16 unos 46 MB; el consumo dominante sera el del simulador MuJoCo y el renderizado de camaras, no el del modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA o incluso CPU es suficiente para la politica; para el gemelo digital completo se recomienda una GPU de gama media (RTX 3060/4060 o superior) por el renderizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para la inferencia del checkpoint aislada.
- Opciones de despliegue: el runtime propietario "Northstar" con el entorno Python del repositorio (`IMECHackathon2026/.venv`), la libreria lerobot y MuJoCo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robotica).
- Latencia y throughput: no disponibles. El driver LeLab impone intervalos minimos de 0,30 s entre escrituras de comandos, lo que fija un limite practico de frecuencia de control de aproximadamente 3,3 Hz en las escrituras al brazo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa de categoria, ACT es una de las arquitecturas de imitacion incluidas en LeRobot y compite con propuestas como Diffusion Policy o VQ-BeT, pero no se aportan cifras de parametros, contexto ni rendimiento de esas alternativas en esta ficha, por lo que la comparacion cuantitativa se marca como no disponible.

| Modelo | Parametros | Entorno | Resultado publicado | Licencia |
|---|---|---|---|---|
| scenario-1-m6-sim-v1 (este) | 22,7 M | MuJoCo Northstar, MechArm270 | 30/30 y 75/75 en simulacion | no disponible |
| Alternativas ACT/Diffusion Policy/VQ-BeT | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y validado exclusivamente en simulacion: el rendimiento en el brazo fisico "permanece sin medir" segun la propia model card; no debe asumirse transferencia sim-a-real.
- Requiere el runtime calibrado "Northstar" y ficheros fuente privados que no forman parte del repositorio publico; sin ese checkout y sin coincidencia de los SHA-256 del manifiesto, la evaluacion no es valida.
- Tarea unica y muy acotada: recogida de una manzana en el soporte M6 con destino a una cesta roja; no es un modelo general de manipulacion ni de robotica.
- Dependencia fuerte de la calibracion: los resultados 10/10 se obtuvieron con pares concretos de perturbacion (camara y cesta); desplazamientos mayores o no calibrados degradan el exito (la ruta fija previa obtuvo 5/10 con la cesta desplazada).
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin datos de sesgos, alucinacion o multilingue: no aplican en el sentido habitual, pero si existe el riesgo de sobreajuste al escenario simulado y a la pose inicial fija.
- Repositorio con muy poca traccion (38 descargas, 0 likes) y sin publicacion cientifica asociada: la evidencia es la campana del propio autor, no una evaluacion independiente.
- El modelo no incluye pesos en formatos alternativos (GGUF, ONNX); la integracion esta atada a lerobot y al runtime descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plukplay/scenario-1-m6-sim-v1
- Historial de intentos y puntuaciones (reliability.json): https://huggingface.co/plukplay/scenario-1-m6-sim-v1/blob/main/reliability.json
- Casos de confirmacion (reliability-cases.json): https://huggingface.co/plukplay/scenario-1-m6-sim-v1/blob/main/reliability-cases.json
- Manifiesto del runtime (runtime-manifest.json): https://huggingface.co/plukplay/scenario-1-m6-sim-v1/blob/main/runtime-manifest.json
- Intentos registrados de tolerancia de estacion (station-tolerance.json): https://huggingface.co/plukplay/scenario-1-m6-sim-v1/blob/main/station-tolerance.json
- LeRobot (libreria): https://github.com/huggingface/lerobot
- MuJoCo: https://mujoco.org
