# RobotLearningLab/Jocasta-diff-VLA

## Resumen

Jocasta-diff-VLA es un modelo vision-language-action (VLA) desarrollado por RobotLearningLab que adapta el modelo base Dream-VLA-7B, de Dream-org, a ocho familias de tareas de manipulacion con un brazo robotico Panda en el simulador robosuite. El modelo combina un backbone de lenguaje de difusion con una cabeza de accion continua basada en Flow Matching, entrenada especificamente para generar comandos motores a partir de observaciones visuales, propiocepcion e instrucciones en lenguaje natural.

El problema que resuelve es la transferencia de un modelo VLA generalista a un entorno robotico concreto con estadisticas de datos distintas: el checkpoint incluye no solo los pesos LoRA (rank 32 sobre todas las capas lineales) sino tambien la cabeza de accion entrenada, el proyector de accion ruidosa, el proyector de propiocepcion y la normalizacion del dataset. Una unica politica entrenada conjuntamente alcanzo 332/512 exitos sostenidos (64,8%) en la evaluacion de desarrollo fija sobre las ocho familias de tareas.

Es relevante porque demuestra que un backbone VLA preentrenado puede adaptarse mediante LoRA y Flow Matching a un conjunto multitarea de manipulacion con un coste de entrenamiento moderado (100.000 actualizaciones en 4 GPU), y porque publica un paquete de inferencia completo y reproducible en lugar de solo un adaptador de lenguaje. El modelo esta pensado exclusivamente para inferencia en simulacion, en ingles y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con backbone de lenguaje de difusion (Dream-VLA-7B) y cabeza de accion Flow Matching continua |
| Parametros totales | 7B en el backbone base; el adaptador LoRA y las cabezas de accion se distribuyen aparte (no disponible el recuento exacto de parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16 para inferencia) |
| Idiomas soportados | ingles (instrucciones de tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch); requiere los pesos base de Dream-org/Dream-VLA-7B por separado |

## Arquitectura y entrenamiento

El modelo parte de Dream-VLA-7B, un backbone de lenguaje de difusion, y le anade la cabeza de accion continua de Flow Matching de los autores de Dream-VLX, junto con modulos nuevos: proyector de accion ruidosa, proyector de propiocepcion (8 dimensiones: posicion xyz, orientacion axis-angle y dos articulaciones del gripper) y normalizacion de dataset especifica de Panda. La adaptacion se realiza con LoRA de rank 32, alpha 16 y dropout 0 aplicado a todas las capas lineales, manteniendo congelados los pesos base. La inferencia usa 4 pasos de Flow Matching y produce chunks de 8 acciones de 7 dimensiones (deltas de traslacion en metros, deltas de Euler XYZ extrinsecos en radianes y apertura del gripper).

El entrenamiento uso el objetivo de error cuadratico medio de velocidad de Flow Matching de los autores, optimizador AdamW con learning rate 1e-4, 100.000 actualizaciones con checkpoint final fijo, batch global de 64 (4 GPU x microbatch 8 x acumulacion 2) y semillas de entrenamiento/muestreo 84907/190019. Los datos consisten en 8.140 trayectorias exitosas (4.841.083 pasos temporales) sobre 8 familias de tareas, 30 objetivos y 510 cadenas de instruccion de entrenamiento, con balanceo por familia y objetivo y aumento de imagen del autor. Un banco de 120 cadenas de lenguaje retenidas se excluyo del entrenamiento, aunque los resultados publicados usan instrucciones canonicas y no constituyen una evaluacion de lenguaje retenido.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de dos camaras RGB de 224x224 (vista primaria y de muneca), propiocepcion de 8 dimensiones e instruccion en lenguaje natural.
- Control de un brazo Panda en robosuite en ocho familias de tareas: Lift, PickPlace, Stack, Door, NutAssembly, ToolHang, Push y Drawer.
- Comprension de instrucciones en ingles con 30 objetivos distintos dentro de las familias entrenadas.
- Generacion de chunks de accion de 8 pasos con 4 pasos de Flow Matching, lo que permite control a frecuencia relativamente alta.
- No soporta tool calling, function calling ni razonamiento multi-paso agentico: es una politica de control motor, no un asistente conversacional.
- No dispone de capacidades de vision general, audio ni thinking mode; la vision se limita a las dos camaras de entrada del entorno simulado.

## Casos de uso

- Investigacion en aprendizaje por imitacion multitarea: sirve como punto de partida reproducible para estudiar transferencia de un backbone VLA a nuevas familias de tareas con LoRA y Flow Matching, ya que el paquete incluye normalizacion, proyectores y configuracion exacta.
- Benchmark de manipulacion en simulacion: permite comparar variantes de backbone o de cabeza de accion sobre las mismas 512 escenas de desarrollo (semillas 30000-30063) y el mismo predicado de exito, con intervalos de Wilson por familia documentados.
- Prototipado de pipelines de control visual-motor: el loader `load_policy`/`predict_action` devuelve directamente un array (8,7) que puede integrarse en bucles de control de robosuite para experimentar con horizontes y pasos de settling.
- Estudio de destilacion o reduccion de pasos de difusion: al usar solo 4 pasos de Flow Matching en inferencia, es una base adecuada para medir el impacto de reducir aun mas los pasos sobre la tasa de exito por tarea.
- Evaluacion de robustez ante instrucciones alternativas: el banco retenido de 120 cadenas de lenguaje permite analizar la sensibilidad del modelo a parafrasis, aunque los autores advierten que no es una evaluacion formal de lenguaje retenido.
- Docencia y divulgacion en robotica con IA: el modelo cabe en una GPU de 0,7 GB de repo mas el backbone de 7B y puede ejecutarse en un solo dispositivo CUDA visible, lo que facilita demostraciones en laboratorio.
- Analisis de fallos por familia de tareas: la brecha entre Lift (100%) y ToolHang (14,1%) permite estudiar que tipos de manipulacion requieren mas datos o mejores representaciones.

## Benchmarks y rendimiento

Resultados de la evaluacion de desarrollo fija: 64 escenas por familia, semillas 30000-30063, 10 pasos de settling, exito si el predicado original se mantiene 10 pasos fisicos consecutivos. Total auditado: 45.254 llamadas a la politica y 365.450 pasos fisicos.

| Tarea | Exitos | Tasa |
|---|---:|---:|
| Lift | 64/64 | 100,0% |
| PickPlace | 40/64 | 62,5% |
| Stack | 43/64 | 67,2% |
| Door | 34/64 | 53,1% |
| NutAssembly | 32/64 | 50,0% |
| ToolHang | 9/64 | 14,1% |
| Push | 61/64 | 95,3% |
| Drawer | 49/64 | 76,6% |
| Total | 332/512 | 64,8% |

Comparacion directa en PickPlace: el Dream-VLA original obtuvo 0/64 en las mismas escenas, frente a 40/64 de Jocasta-diff-VLA. Los autores advierten que se trata de politicas completas transferidas (una imagen/una accion/4 pasos de difusion discreta/estadisticas Bridge frente a dos imagenes/propiocepcion/8 acciones/4 pasos de Flow Matching/estadisticas Panda), no de un efecto aislado del backbone o del mecanismo de difusion. No se reclama resultado de baseline para las otras siete tareas. Estos son resultados de desarrollo en robosuite/Panda, no puntuaciones oficiales de LIBERO.

## Requisitos de hardware

- VRAM estimada: el backbone de 7B en BF16 requiere aproximadamente 14 GB solo para pesos, mas activaciones y cabezas de accion; una GPU de 24 GB (RTX 4090, A10G) es el minimo practico en BF16. El repo del adaptador ocupa 0,7 GB.
- GPU recomendadas: H200 (entorno de referencia de los autores, Python 3.10.18, PyTorch 2.5.1+cu124, Transformers 4.51.3, BF16/SDPA), A100 40/80 GB y H100 para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB seria necesario cuantizar, opcion no documentada por los autores.
- Despliegue: no se soporta mediante vLLM, TGI, llama.cpp ni Ollama, ya que es un paquete VLA custom con loader propio (`load_policy`, `predict_action`). Se requiere clonar `alanrbtx/Diffusion-VLA-tuning` con submodulos, aplicar `patches/dream-vlx-panda.patch` e instalar `requirements.lock` y `requirements-multitask.txt`.
- En simulacion conviene mantener la inferencia CUDA y el renderizado EGL en GPUs fisicas separadas; la inferencia del modelo no crea contexto EGL.
- Latencia y throughput: no disponibles de forma explicita; la inferencia usa 4 pasos de Flow Matching y chunks de 8 acciones, lo que reduce el coste frente a difusion discreta con mas pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jocasta-diff-VLA | 7B (backbone) + LoRA y cabezas | no disponible | 332/512 (64,8%) en 8 tareas robosuite/Panda | Apache 2.0 | Hugging Face, requiere pesos base |
| Dream-VLA-7B (base) | 7B | no disponible | 0/64 en PickPlace (escenas de desarrollo) | no disponible en la informacion | Hugging Face (Dream-org) |
| Dream-VLX | no disponible | no disponible | no disponible | no disponible | Codigo upstream en GitHub (DreamLM/Dream-VLX) |

La comparacion con otros VLA de manipulacion (OpenVLA, pi0, RT-2) no esta disponible en la informacion proporcionada, y los autores advierten que sus resultados no son puntuaciones oficiales de LIBERO, por lo que no son directamente comparables con esos benchmarks.

## Limitaciones y advertencias

- ToolHang es claramente debil (9/64, 14,1%), lo que indica que la politica no cubre bien tareas de ensartado o enganche fino.
- Los resultados son de desarrollo en las definiciones de tarea propias de robosuite/Panda; no se han validado otros robots, familias de tareas no vistas, hardware real ni el split de test reservado.
- Una sola semilla de entrenamiento, sin seleccion de checkpoint ni repeticiones guiadas por metrica; la varianza entre semillas no esta cuantificada.
- El modelo implementa habilidades de manipulacion, no replicacion autonoma ni herencia de memoria de mision aprendida.
- Riesgo de alucinacion de acciones: al ser una politica generativa, puede producir comandos plausibles pero incorrectos en escenarios fuera de distribucion; no hay evaluacion de calibracion.
- Idioma limitado al ingles; las instrucciones en otros idiomas no estan validadas.
- El checkpoint no es cargable con `AutoModel.from_pretrained` ni cargando solo el adaptador; requiere el loader custom, los pesos base fijados a la revision `0cd0e25c1771c5b468c74585b5cf35c4a4aa315c` y el patch del repositorio.
- Se necesita conversion documentada a comandos OSC normalizados de Panda (`panda_adapter.py`) y la convencion cuaternion a axis-angle de `robot_state.py`; un uso incorrecto invalida las acciones.
- No se distribuyen datos de demostracion en bruto ni estado de optimizador o reanudacion de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion en hardware real y en tareas no vistas desaconseja su despliegue en produccion fisica sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobotLearningLab/Jocasta-diff-VLA
- Codigo y loader: https://github.com/alanrbtx/Diffusion-VLA-tuning
- Modelo base: https://huggingface.co/Dream-org/Dream-VLA-7B
- Codigo upstream Dream-VLX: https://github.com/DreamLM/Dream-VLX
- Paper referenciado (arXiv:2512.22615): https://arxiv.org/abs/2512.22615
