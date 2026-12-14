# Nonbiuld/VLAct-Qwen3VL4B-OFT-ForesightBench-step40537

## Resumen

VLAct-Qwen3VL4B-OFT-ForesightBench-step40537 es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario Nonbiuld en Hugging Face. Se trata de un ajuste fino del checkpoint de preentrenamiento StarVLA/VLAct_Qwen3_Pretrain, que a su vez se construye sobre el backbone Qwen3-VL de 4.000 millones de parámetros. El modelo predice directamente acciones motoras a partir de observaciones RGB de tres cámaras y una instrucción en lenguaje natural, siguiendo el paradigma de políticas robóticas end-to-end.

El entrenamiento se realizó sobre 45 tareas del benchmark ForesightBench, con 50 trayectorias por tarea, y el checkpoint corresponde a la actualización 40.537 (cinco épocas completas y 5.702 actualizaciones de la sexta). La cabeza de regresión es de tipo OFT (optimal flow transport o regresión directa, según la nomenclatura del autor) y produce chunks de 32 acciones absolutas de 14 dimensiones cada una, cubriendo ambos brazos y ambas pinzas de un robot bimanual.

Es relevante porque ejemplifica la tendencia de adaptar modelos de lenguaje y visión de gran escala a control robótico mediante ajuste fino supervisado, reutilizando el backbone multimodal y añadiendo una cabeza de acción ligera. El repositorio incluye pesos en BF16, procesador, estadísticas de normalización y código de inferencia, lo que facilita la reproducibilidad del pipeline de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3-VL) con cabeza de regresión OFT para acciones |
| Parametros totales | no disponible (backbone de 4B según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (las instrucciones se proporcionan en inglés en los ejemplos) |
| Licencia | no disponible (el código adaptado remite a la licencia de StarVLA en LICENSE-StarVLA.txt) |
| Formato de pesos | PyTorch state dict (.pt) en BF16; incluye backbone y cabeza OFT |

## Arquitectura y entrenamiento

El modelo combina un backbone vision-language Qwen3-VL de 4.000 millones de parámetros con una cabeza de regresión OFT que mapea los estados ocultos del backbone a un chunk de 32 acciones de 14 dimensiones. Las observaciones consisten en tres vistas sincronizadas (cámara alta, muñeca izquierda y muñeca derecha), cada una redimensionada a 224 × 224 píxeles y convertida a RGB, junto con una instrucción en lenguaje natural. El forward pass procesa conjuntamente las tres imágenes y el texto para producir las acciones.

El entrenamiento se llevó a cabo sobre 45 tareas de ForesightBench con 50 trayectorias por tarea, durante cinco épocas completas más 5.702 actualizaciones de la sexta, hasta la actualización 40.537. El checkpoint se inicializó desde el release de preentrenamiento VLAct Qwen3 y el procesador se basa en el inicializador de tokens de acción de StarVLA. No se documentan detalles sobre composición del dataset, uso de RLHF/DPO ni innovaciones de decodificación especulativa o atención lineal. La inferencia usa por defecto el backend SDPA de PyTorch, con soporte opcional para FlashAttention 2.

## Capacidades

- Predicción de acciones robóticas bimanuales: genera chunks de 32 acciones absolutas de 14 dimensiones (6 articulaciones por brazo más pinza binaria por brazo).
- Percepción multimodal con tres cámaras: integra vistas de cámara alta y de ambas muñecas en una única representación.
- Condicionamiento por instrucción en lenguaje natural: acepta descripciones de tarea como "Move the cup to the tray.".
- Control de pinzas binario mediante umbral de 0,5 sobre la salida normalizada.
- Inferencia por lotes y repetida: permite cargar el modelo una vez y llamar a `predict` para cada observación.
- Soporte de backend de atención configurable: SDPA por defecto y FlashAttention 2 opcional.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación bimanual en laboratorio: el modelo recibe las tres vistas y una instrucción para generar el chunk de 32 acciones que un controlador de bajo nivel ejecutaría en un robot de dos brazos, adecuado porque la cabeza OFT está entrenada específicamente para ese formato de acción.
- Investigación en políticas VLA: sirve como punto de partida para experimentos de ajuste fino sobre nuevas tareas, ya que el repositorio incluye pesos, procesador y estadísticas de normalización listos para reentrenar.
- Evaluación comparativa en ForesightBench: permite reproducir el pipeline de inferencia sobre las 45 tareas de entrenamiento y comparar variantes del backbone o de la cabeza.
- Pruebas de integración de sensores: el script de smoke test con imágenes sintéticas facilita validar la instalación y el entorno CUDA/BF16 antes de conectar hardware real.
- Despliegue en pipelines de robótica con Python: la clase `Policy` puede integrarse en un bucle de control que llame a `predict` con observaciones sincronizadas y aplique las acciones decodificadas.
- Validación de implementaciones alternativas: el repositorio documenta la equivalencia entre el loader incluido y la implementación original de VLAct, útil para verificar portes a otros frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reporta ninguna tasa de éxito ni evaluación en bucle cerrado; solo se documenta una comprobación de equivalencia numérica del loader (diferencia absoluta máxima de 0,00272 con SDPA frente a FlashAttention 2, con coincidencia en las decisiones binarias de pinza).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,0 GB en BF16, por lo que se requiere al menos una GPU con capacidad BF16 y memoria suficiente para cargar backbone y cabeza.
- GPU recomendadas: no disponible; la referencia usó una GPU CUDA con soporte BF16 (PyTorch 2.6.0, CUDA 12.4, Transformers 4.57.0).
- Cabe en GPU de consumo: no confirmado; un backbone de 4B en BF16 ronda los 8 GB de pesos, por lo que podría caber en GPUs de 12-16 GB, pero no se documenta.
- Opciones de despliegue: script `inference.py` incluido, con backend SDPA o FlashAttention 2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLAct-Qwen3VL4B-OFT-ForesightBench-step40537 | backbone 4B | no disponible | VLA bimanual, 3 cámaras | no disponible | Hugging Face |
| StarVLA/VLAct_Qwen3_Pretrain | 4B (backbone) | no disponible | Preentrenamiento VLA | según StarVLA | Hugging Face |
| StarVLA/Qwen3-VL-4B-Instruct-Action | 4B | no disponible | Inicializador de tokens de acción | según StarVLA | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se reporta ninguna tasa de éxito ni evaluación en bucle cerrado; el único validation es una comprobación de equivalencia numérica del loader.
- El modelo está entrenado exclusivamente sobre 45 tareas de ForesightBench, por lo que su generalización a otras tareas o entornos no está documentada.
- Requiere observaciones sincronizadas de tres cámaras en un orden específico (alta, muñeca izquierda, muñeca derecha); un orden incorrecto degradaría las predicciones.
- La normalización debe aplicarse exactamente una vez; aplicar doble normalización produce acciones incorrectas.
- La licencia no está disponible en la información, lo que impide confirmar si el uso comercial está permitido; el código adaptado remite a la licencia de StarVLA.
- Se recomienda fijar Transformers 4.57.0 para reproducir el comportamiento de estados ocultos del entrenamiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas.
- El checkpoint corresponde a un paso intermedio de entrenamiento (actualización 40.537), no necesariamente al óptimo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nonbiuld/VLAct-Qwen3VL4B-OFT-ForesightBench-step40537
- Modelo base de preentrenamiento: https://huggingface.co/StarVLA/VLAct_Qwen3_Pretrain
- Inicializador de tokens de acción: https://huggingface.co/StarVLA/Qwen3-VL-4B-Instruct-Action
- Repositorio VLAct (commit 4c41b666): https://github.com/starVLA/VLAct/tree/4c41b666228b70d8ae166bb65ac8f6b392ea7919
