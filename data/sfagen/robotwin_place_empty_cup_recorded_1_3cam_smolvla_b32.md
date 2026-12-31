# SFAgen/robotwin_place_empty_cup_recorded_1_3cam_smolvla_b32

## Resumen

`SFAgen/robotwin_place_empty_cup_recorded_1_3cam_smolvla_b32` es un policy de imitacion para robotica basado en SmolVLA (Vision-Language-Action), un modelo compacto que combina un backbone de vision-lenguaje con una cabeza de acciones para controlar brazos roboticos directamente a partir de observaciones visuales y del estado articular. Lo publica el usuario SFAgen a partir del checkpoint base `lerobot/smolvla_base`, afinado con el framework LeRobot de Hugging Face.

El modelo resuelve una tarea concreta: coger una taza azul de base redondeada y dejarla sobre un posavasos de madera gris. Es relevante ahora porque demuestra la viabilidad de desplegar politicas VLA de ~450 millones de parametros en hardware de consumo, en linea con el articulo SmolVLA (arXiv:2506.01844), que aboga por modelos mas pequenos y eficientes frente a los VLA de miles de millones de parametros.

La ficha corresponde a un checkpoint experimental: el dataset de entrenamiento contiene un unico episodio de 172 fotogramas a 30 FPS, por lo que debe considerarse una prueba de concepto de pipeline (grabacion de datos, fine-tuning e inferencia con LeRobot) mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA; backbone de vision-lenguaje mas cabeza de accion |
| Parametros totales | 450.046.176 (~450 M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el modelo consume observaciones por paso, no texto libre de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | no disponible (tarea de robotica; no es un modelo de lenguaje de proposito general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

Datos adicionales del repo: tamano 0,9 GB; pipeline `robotics`; tipo de robot `arm`; camaras `cam_high`, `cam_left_wrist`, `cam_right_wrist`; entradas `observation.state` (6,), tres imagenes RGB de 256x256 y salida `action` (14,).

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que procesa imagenes de camaras y el estado articular como observaciones y genera un vector de acciones continuas para el robot. El checkpoint parte de `lerobot/smolvla_base` y se afina mediante behavior cloning (imitacion supervisada) con LeRobot 0.6.2: 20.000 pasos de entrenamiento, batch de 32, optimizador AdamW con learning rate 1e-4 y semilla 1000.

Los datos provienen del dataset `SFAgen/robotwin_place_empty_cup_recorded_1_3cam`, con 1 episodio y 172 fotogramas a 30 FPS grabados con tres camaras sincronizadas. La tarea entrenada es "Lift the rounded base blue cup up and drop it on the flat surface gray wooden coaster". No se documentan fases de RLHF, DPO ni decodificacion especulativa; la informacion disponible tampoco detalla la composicion del preentrenamiento del modelo base.

## Capacidades

- Generacion de acciones continuas de 14 dimensiones para control de brazo robotico a partir de 3 vistas de camara y un estado articular de 6 dimensiones.
- Control visual end-to-end (visuomotor): mapea imagenes RGB de 256x256 y estado al vector de accion sin percepción simbolica intermedia.
- Ejecucion de una tarea concreta de manipulado: recogida de una taza y colocacion sobre un posavasos.
- Inferencia por rollout en bucle cerrado con `lerobot-rollout`, compatible con el hardware del tipo `arm` de LeRobot.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso general: no disponible (no es un LLM de proposito general).
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Validacion de pipeline de imitacion extremo a extremo: emplear este checkpoint como ejemplo reproducible para verificar que la instalacion de LeRobot, la calibracion de camaras y el comando `lerobot-rollout` funcionan con un policy real de ~450 M de parametros.
- Demostracion de manipulado en laboratorio conocida: reproducir la tarea de coger y posar una taza en un entorno RoboTwin identico al del dataset de entrenamiento, como banco de pruebas de politica visuomotora.
- Aprendizaje del flujo de grabacion de datasets: usar el repositorio del dataset como plantilla para el formato de observaciones (`observation.state`, imagenes nombradas y `action` de 14 dimensiones) en nuevas grabaciones.
- Transferencia y fine-tuning desde un base compacto: partir de `lerobot/smolvla_base` y replicar la configuracion (batch 32, AdamW, 1e-4, 20.000 pasos) para tareas de picking y placing con objetos sencillos.
- Investigacion comparativa de SmolVLA: medir coste computacional y viabilidad en GPU de consumo frente a VLA de mayor tamano, aunque este checkpoint en concreto no aporta evaluaciones.
- Pruebas de integracion de drivers de camaras y actuadores en un banco de robotica: las entradas de tres camaras con nombres fijos permiten depurar sincronizacion y calibracion antes de grabar datasets mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,9 GB en safetensors; con 450 M de parametros en fp16 o bf16 se espera un requisito del orden de 1-2 GB de VRAM solo para pesos, mas el coste de los tensores de vision. No hay cifras oficiales en la model card.
- GPU recomendadas: no disponible en la documentacion. Por tamano, cualquier GPU con al menos ~4 GB de VRAM deberia poder albergar el policy; el articulo SmolVLA (arXiv:2506.01844) destaca su despliegue en hardware de consumo.
- Cabe en GPU de consumo: si, segun el articulo y el tamano de pesos (~450 M de parametros, repo de 0,9 GB); el modelo base se ha disenado explicitamente para hardware de consumo. Modelos concretos no detallados.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`) con `--policy.path`; no se documentan vLLM, TGI ni llama.cpp para esta politica.
- Latencia y throughput estimados: no disponible. La inferencia se ejecuta en bucle a 30 FPS segun la cadencia del dataset, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_place_empty_cup_recorded_1_3cam_smolvla_b32 | ~450 M | 3 imagenes 256x256 + estado (6,) | Sin evaluacion publicada | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | ~450 M (modelo base) | Entradas SmolVLA | Meta del articulo SmolVLA: competitivo con menor coste (cifras concretas no disponibles en la informacion proporcionada) | apache-2.0 | Hugging Face |
| Otros VLA de un checkpoint afinado especifico | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada datos suficientes para comparar con alternativas concretas como OpenVLA o pi0; su inclusion quedaria fuera de las fuentes disponibles.

## Limitaciones y advertencias

- Entrenado con un unico episodio (172 fotogramas, 30 FPS): la generalizacion a posiciones, iluminacion u objetos distintos es practicamente inexistente y es muy probable que falle fuera de la configuracion de grabacion.
- Cero evaluaciones publicadas: no hay tasa de exito medida ni en simulacion ni en robot real; no debe asumirse que la tarea se complete correctamente.
- Dependencia estricta de las entradas: tres camaras con nombres `cam_high`, `cam_left_wrist`, `cam_right_wrist`, imagenes de 256x256 y un vector de estado de 6 dimensiones. Cualquier discrepancia en nombres, resolucion o calibracion invalida el policy.
- Salida fija de 14 dimensiones: esta acoplada a la cinematica y al formato de accion de la plataforma de entrenamiento; no es portable a otros brazos sin re-entrenamiento.
- Sin capacidades de lenguaje general, razonamiento, tool calling ni multilingue: etiquetas y comandos de tarea son una cadena fija de entrenamiento.
- Licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no obstante, la calidad del modelo no esta verificada.
- Riesgo de alucinacion en el sentido literal no aplica a un policy de acciones; el riesgo equivalente es ejecutar movimientos erráticos o colisiones si las observaciones se salen de la distribucion de entrenamiento. Debe validarse en un entorno con limites fisicos de seguridad.
- Datos de hardware, latencia y cuantizacion no disponibles: cualquier despliegue en produccion requeriria benchmarks propios antes de usarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_empty_cup_recorded_1_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/SFAgen/robotwin_place_empty_cup_recorded_1_3cam
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_empty_cup_recorded_1_3cam
- Articulo SmolVLA (arXiv:2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Datos y entrenamiento (imitation learning): https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
