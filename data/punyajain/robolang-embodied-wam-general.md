# punyajain/robolang-embodied-wam-general

## Resumen

RoboLang Embodied WAM generalist v2 es un modelo vision-language-action (VLA) de aproximadamente 14 millones de parametros desarrollado dentro del proyecto RoboLang por el autor punyajain. Recibe como entrada una instruccion en lenguaje natural, un clip de camara de 4 fotogramas y el estado articular del robot, y produce acciones discretizadas (64 bins por articulacion, hasta 32 articulaciones) para multiples tipos de robot. La arquitectura concreta no se detalla en la model card, mas alla de su naturaleza como VLA entrenado con aprendizaje por imitacion y publicado con la libreria lerobot.

El modelo se entreno sobre 13 datasets abiertos de LeRobot que cubren unos 9 tipos de robot (ALOHA sim, Austin Sirius, Berkeley UR5, CMU Franka, DROID-100, FMB, NYU Franka, PushT, Stanford Kuka, TACO, Unitree H1, UT Mutex y otros) junto con datos sinteticos multi-robot, dejando fuera tres robots (`xarm_lift_medium`, `jaco_play` y `toto`) para medir generalizacion out-of-distribution. La relevancia actual es limitada pero documentada con transparencia: el proyecto indica que el entrenamiento de RoboLang esta en pausa y que este modelo es independiente de las politicas SO-101 ACT, donde v4 es la politica activa. El checkpoint es pequeno (repo de 0,1 GB) y se distribuye como `.pt` de PyTorch con la clave `model` y `model_cfg`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) entrenado con aprendizaje por imitacion; detalles internos no disponibles |
| Parametros totales | Aproximadamente 14M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada basada en instruccion, clip de 4 fotogramas y estado articular) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (`embodied_champion_best.pt` con claves `model` y `model_cfg`) |

## Arquitectura y entrenamiento

La model card no desglosa la arquitectura interna (encoders de vision, lenguaje y cabeza de accion), solo indica que es un modelo VLA que procesa una instruccion de lenguaje, un clip de camara de 4 fotogramas y el estado articular, y emite acciones discretizadas en 64 bins por articulacion para hasta 32 articulaciones, lo que permite controlar robots heterogeneos. El entrenamiento se hizo sobre 13 datasets abiertos de LeRobot de unos 9 tipos de robot mas datos sinteticos multi-robot, con tres robots retenidos exclusivamente para evaluacion OOD (`xarm_lift_medium`, `jaco_play`, `toto`). No se mencionan tecnicas de RLHF o DPO; el paradigma es aprendizaje por imitacion supervisado con perdidas sobre acciones discretizadas.

El procedimiento de entrenamiento incluyo muestreo balanceado entre tipos de robot, parafraseo de instrucciones, aumento de imagenes, dropout de 0,2, weight decay, EMA de pesos y early stopping. La ejecucion partio de un warm start desde `champion_general` y se realizo en CPU durante 3 epocas de 100 pasos cada una con batch size 8, una escala muy reducida que explica la baja precision absoluta del modelo. El checkpoint se carga mediante el `universal_pipeline` de RoboLang; tambien se distribuyen `config.json`, `history.json` y el script `train_general_v2.py`.

## Capacidades

- Generacion de acciones de robot a partir de instrucciones en lenguaje natural, imagenes de camara y estado articular.
- Control multi-robot: salida discreta de 64 bins por articulacion hasta 32 articulaciones.
- Generalizacion a robots no vistos en entrenamiento (validada en `xarm_lift_medium`, `jaco_play` y `toto`).
- Aprendizaje por imitacion con entrenamiento supervisado sobre datos open-source de LeRobot y datos sinteticos.
- Compatibilidad con el ecosistema LeRobot (libreria `lerobot`, pipeline `universal_pipeline`).
- No se documentan capacidades de razonamiento general, tool calling, agentes, vision pura o audio.

## Casos de uso

- Evaluacion de politicas VLA en simulacion: el modelo sirve como baseline pequeno (14M) para comparar perdida y MAE en tareas de manipulacion en el conjunto ID y en los tres robots OOD retenidos.
- Prototipado de pipelines con LeRobot: al cargarse mediante `universal_pipeline` y usar el formato `.pt` estandar, permite montar rapidamente inferencia en entornos simulados para pruebas de integracion con el resto de herramientas RoboLang.
- Investigacion sobre transferencia entre robots: sus metricas OOD publicadas (loss 5,66, MAE 0,622, bin acc 0,107) permiten analizar cuantitativamente la perdida de rendimiento al cambiar de manipulador.
- Generacion de datos sinteticos multi-robot: el modelo fue entrenado con datos sinteticos y puede reutilizarse en bucles de aumento de datos para pipelines de imitacion, siempre en simulacion.
- Docencia y experimentacion en aprendizaje por imitacion: los scripts y el historial de entrenamiento (`train_general_v2.py`, `history.json`) permiten reproducir entrenamiento a escala CPU en un laboratorio docente.
- Integracion en mock deployment: la model card indica que se ha probado en despliegue simulado, por lo que es adecuado para validar el flujo de observacion-accion antes de llevar cualquier politica a hardware real con capa de seguridad propia.
- Comparacion de metodos de equilibrio de datos: el esquema de muestreo balanceado por robot, parafraseo y augmentation hace del modelo una referencia practica para evaluar tecnicas de generalizacion inter-robot en modelos pequenos.

## Benchmarks y rendimiento

| Modelo | ID loss | ID MAE | ID bin acc | OOD loss | OOD MAE | OOD bin acc |
|---|---|---|---|---|---|---|
| champion | 6,60 | 0,794 | 0,038 | 6,74 | 0,956 | 0,053 |
| champion_general | 6,69 | 0,542 | 0,044 | 6,67 | 0,595 | 0,037 |
| **v2 (este modelo)** | **5,60** | **0,486** | **0,123** | **5,66** | 0,622 | **0,107** |

ID corresponde a episodios retenidos de los datasets de entrenamiento; OOD corresponde a los tres robots nunca vistos en entrenamiento. En el resto de benchmarks habituales (MMLU, HumanEval, GSM8K) no se han publicado resultados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con aproximadamente 14M de parametros el modelo es muy pequeno (el repo completo ocupa 0,1 GB) y cabe sobradamente en cualquier GPU consumer, aunque la memoria adicional de encoders y buffers no esta cuantificada.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en CPU, y la card no publica throughput ni latencia.
- Cabe en consumer GPU: si, dado el tamano del checkpoint; no se detalla cual es la minima soportada.
- Opciones de despliegue: libreria `lerobot` y el `universal_pipeline` de RoboLang para cargar `embodied_champion_best.pt`; no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ID MAE / OOD MAE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboLang Embodied WAM generalist v2 | ~14M | No disponible | 0,486 / 0,622 | No disponible | Hugging Face (`punyajain/robolang-embodied-wam-general`) |
| champion | No disponible | No disponible | 0,794 / 0,956 | No disponible | Checkpoint citado en la model card |
| champion_general | No disponible | No disponible | 0,542 / 0,595 | No disponible | Checkpoint citado en la model card |
| Politicas SO-101 ACT v4 | No disponible | No disponible | No disponible | No disponible | Proyecto RoboLang (repositorio GitHub) |

No se dispone de informacion sobre otros modelos VLA externos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy corto (3 epocas, 100 pasos por epoca, batch size 8, en CPU) que produce una precision absoluta baja: bin accuracy de 0,123 en ID y 0,107 en OOD.
- La precision del gripper no mejoro respecto a versiones anteriores.
- La MAE OOD (0,622) es ligeramente peor que la de `champion_general` (0,595).
- Solo probado en simulacion y en despliegue simulado (mock); no es seguro ejecutarlo en hardware real sin una capa de seguridad implementada por el usuario.
- El proyecto RoboLang indica que el entrenamiento esta en pausa, por lo que no debe esperarse mantenimiento ni actualizaciones.
- Licencia no disponible: no hay garantia explicita de uso comercial; conviene consultar al autor antes de cualquier uso productivo.
- Idiomas soportados no especificados: aunque el texto de la card esta en ingles, la cobertura multilingue de las instrucciones no esta documentada.
- Riesgo de alucinacion de acciones: el modelo genera acciones discretas sin verificacion de seguridad fisica ni modelo de incertidumbre documentado.
- No se documentan sesgos conocidos, pero la escala de entrenamiento y la procedencia de los datos open-source son factores de riesgo no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/punyajain/robolang-embodied-wam-general
- Repositorio del proyecto en GitHub: https://github.com/Punyajain-cmd/robolang-vla-manipulation
- Sitio web del autor: https://punya-personal-site.vercel.app/
- Libreria LeRobot: no disponible en la informacion proporcionada (referenciada como libreria del modelo).
