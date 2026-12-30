# SFAgen/robotwin_place_container_plate_recorded_50_3cam_smolvla_b32

## Resumen

SmolVLA es un modelo de vision-lenguaje-accion (VLA) compacto desarrollado por Hugging Face junto con el ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y de estado, con costes computacionales reducidos que permiten su despliegue en hardware de consumo. La entrada publicada, `SFAgen/robotwin_place_container_plate_recorded_50_3cam_smolvla_b32`, es un ajuste fino de `lerobot/smolvla_base` sobre un conjunto de 50 episodios (7.853 fotogramas a 30 FPS) de la tarea "Center the bowl on top of the greenish-gray flat dinner plate" generada en el simulador RoboTwin con tres camaras.

El repositorio contiene 450.046.176 parametros en formato safetensors (0,9 GB) y se distribuye bajo licencia Apache 2.0. La politica consume una observacion de estado de dimension 6 y tres imagenes RGB de 256x256, y produce un vector de accion de dimension 14 correspondiente a un brazo robotico. Su relevancia radica en que demuestra el flujo completo de imitacion supervisada con LeRobot: un modelo base preentrenado, un dataset pequeno y un entrenamiento de 20.000 pasos permiten obtener una politica desplegable en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), no disponible en detalle en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de imitacion, sin ventana de contexto textual especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo VLA compacto que combina percepcion visual, comprension del lenguaje de la instruccion y generacion de acciones motoras. La informacion disponible no detalla el numero de capas, la dimension oculta ni el modulo de fusion vision-lenguaje; si se indica que el modelo base `lerobot/smolvla_base` se ha disenado para obtener un rendimiento competitivo con costes computacionales reducidos y despliegue en hardware de consumo. La politica concreta publicada corresponde a un robot de tipo `arm` con tres camaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).

El ajuste fino se realizo con LeRobot 0.6.2 durante 20.000 pasos, con tamano de lote 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El dataset de entrenamiento (`SFAgen/robotwin_place_container_plate_recorded_50_3cam`) contiene 50 episodios, 7.853 fotogramas a 30 FPS y una unica instruccion en lenguaje natural. No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otra supervision adicional, ni el numero de tokens de preentrenamiento del modelo base.

## Capacidades

- Generacion de acciones motoras para un brazo robotico: produce un vector `action` de dimension 14 a partir de estado de 6 dimensiones e imagenes RGB.
- Percepcion visual multi-camara: procesa tres vistas simultaneas de 256x256 pixeles (camara alta y dos camaras de muneca).
- Seguimiento de instrucciones en lenguaje natural: condiciona la politica a la frase "Center the bowl on top of the greenish-gray flat dinner plate."
- Imitacion supervisada (behavior cloning) sobre trayectorias de demostracion.
- Integracion con LeRobot: ejecucion directa mediante `lerobot-rollout` y reentrenamiento con `lerobot-train`.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades de audio.

## Casos de uso

- Investigacion en imitacion supervisada para robotica: el modelo sirve como referencia reproducible de un ajuste fino de SmolVLA con 20.000 pasos y 50 episodios, util para comparar hiperparametros y curvas de aprendizaje en un entorno simulado.
- Manipulacion de objetos en simulacion con RoboTwin: la politica esta entrenada para colocar un cuenco centrado sobre un plato, escenario habitual para evaluar generalizacion de politicas VLA en tareas de pick-and-place.
- Pruebas de extremo a extremo con LeRobot: permite validar el pipeline completo de instalacion, configuracion de camaras y ejecucion mediante `lerobot-rollout` antes de trasladar politicas a robots reales.
- Transferencia a hardware de bajo coste: con 450 millones de parametros y 0,9 GB de pesos, la politica es candidata a ejecutarse en GPUs de consumo para prototipos de laboratorio con un brazo manipulado de 14 grados de libertad efectivos.
- Generacion de datos sinteticos para aumentacion: las trayectorias simuladas de la tarea pueden utilizarse como base para preentrenar o inicializar politicas en tareas cercanas de colocacion de contenedores.
- Docencia y formacion en aprendizaje por imitacion: el repositorio incluye comandos exactos de ejecucion y entrenamiento, lo que facilita demostraciones practicas en cursos de robotica e IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que todavia no se han proporcionado resultados de evaluacion para esta politica, por lo que no existen tasas de exito medidas en robot real ni en simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia, los pesos ocupan aproximadamente 0,9 GB en safetensors (450 millones de parametros); en precision FP32 el peso puro requeriria unos 1,8 GB y en FP16 unos 0,9 GB, sin contar activaciones ni buffers de imagen.
- GPU recomendadas: no especificadas en la informacion disponible; el modelo base se describe como desplegable en hardware de consumo.
- GPU de consumo: la model card afirma que SmolVLA puede desplegarse en hardware de consumo, pero no se enumeran modelos concretos (RTX 4090, RTX 3090, etc.).
- Opciones de despliegue: LeRobot (biblioteca oficial), con los comandos `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento. No consta soporte documentado de vLLM, llama.cpp, Ollama o TGI para esta politica.
- Latencia y throughput: no disponibles. El entrenamiento usaba `--policy.device=cuda`, con lote 32 y 20.000 pasos, pero no se reportan tiempos por paso ni frecuencia de control en ejecucion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de esta politica ni de sus alternativas, por lo que la comparativa se limita a caracteristicas objetivas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_place_container_plate_recorded_50_3cam_smolvla_b32 | 450.046.176 | no disponible | Apache 2.0 | safetensors | Hugging Face (0 descargas) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | safetensors | Hugging Face, modelo base |
| Otras politicas VLA de la misma familia (p. ej. OpenVLA, pi0) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance muy reducido: la politica esta entrenada para una unica tarea y un unico entorno simulado (RoboTwin), con un objeto de una descripcion concreta; no hay evidencia de generalizacion a otras posiciones, iluminaciones, objetos o robots distintos.
- Sin evaluacion publicada: la propia model card indica que no hay resultados de evaluacion, por lo que no puede afirmarse ninguna tasa de exito.
- Dataset pequeno: 50 episodios y 7.853 fotogramas pueden ser insuficientes para robustez frente a variaciones de percepcion o ruido de sensores.
- Requisitos de entrada estrictos: el modelo espera tres imagenes de 256x256 en las claves `observation.images.camera1`, `camera2` y `camera3`, y un estado de dimension 6; cualquier desajuste en nombres o dimensiones invalida la inferencia.
- Riesgo de alucinacion motora: como politica de imitacion, puede producir acciones plausibles pero erroneas fuera de la distribucion de entrenamiento; no dispone de mecanismos de seguridad.
- Sesgos: no hay informacion sobre sesgos de datos; al provenir de un simulador, la brecha sim-a-real (diferencias de iluminacion, fisica y calibracion) es un riesgo relevante.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene verificar la procedencia del dataset y del modelo base.
- Sin soporte multilingue declarado: la instruccion de tarea esta en ingles y no se documenta comportamiento con instrucciones en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_container_plate_recorded_50_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_container_plate_recorded_50_3cam
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_container_plate_recorded_50_3cam
- Articulo SmolVLA (arXiv): https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento de politicas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
