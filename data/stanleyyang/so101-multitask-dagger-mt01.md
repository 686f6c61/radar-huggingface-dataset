# StanleyYang/so101-multitask-dagger-mt01

## Resumen

SO-101 multitask DAgger · MT-01 es una política visuomotora de 5,57 millones de parámetros desarrollada por StanleyYang para tres tareas de manipulación robótica simuladas: levantar un cubo rojo, apilar rojo sobre verde y clasificar objetos rojos y verdes en zonas separadas con dos brazos. La tarea activa se selecciona mediante un identificador discreto (task ID 0, 1 o 2), lo que permite reutilizar una única red para los tres comportamientos.

El modelo se entrena mediante imitación con DAgger (Dataset Aggregation) sobre 3.000 demostraciones iniciales de comportamiento clonado y rondas sucesivas de corrección del estudiante. La versión publicada corresponde a la ronda 22, el checkpoint con mejor puntuación en validación fija entre las rondas 1 y 25, con 296/300 episodios superados en validación fija y 294/300 en un perfil de aleatorización ampliado.

Es relevante como ejemplo de política compacta de action chunking (predice 30 pasos de acción por inferencia) entrenada íntegramente en simulación, con pesos de inferencia autocontenidos en `safetensors` y un script de ejemplo que verifica formas de entrada y salida en CPU. El rendimiento en un robot físico es desconocido según la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (hasta layer 3) + encoder Transformer de 2 capas + decoder de 3 capas con consultas por paso futuro y brazo; ancho oculto 192, 6 cabezas de atención |
| Parámetros totales | 5.578.258 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de 4 observaciones en t−15, t−10, t−5 y t; horizonte de acción de 30 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`latest.pt` excluido en la descarga recomendada) |

## Arquitectura y entrenamiento

La política comparte un backbone ResNet-18 truncado en layer 3 que produce 108 tokens espaciales por imagen (entradas RGB de 144×192×3). Un encoder Transformer de dos capas fusiona los tokens de imagen, propiocepción y tarea; un decoder de tres capas con consultas de paso futuro y de brazo genera las acciones. La anchura oculta es 192 con 6 cabezas de atención. Las entradas incluyen historial de 4 observaciones, estado de 7 dimensiones por brazo (5 ángulos articulares en grados, apertura de pinza en porcentaje e intención binaria previa de cierre) y un task ID de tipo `torch.long`. Las salidas son acciones de forma `[batch, 30, arms, 6]` (5 objetivos articulares absolutos en grados y un logit de cierre), más coordenadas de imagen normalizadas y logits de agarre como salidas auxiliares.

El entrenamiento combina comportamiento clonado inicial (3 épocas sobre 3.000 demostraciones exitosas) con nueve rondas de DAgger (200 episodios del estudiante por tarea y ronda, 750 actualizaciones de optimizador por ronda, 108.000 ventanas de corrección del profesor en total). Las rondas 11–15 añadieron 600 trayectorias completas del estudiante y 750 actualizaciones AdamW con buffer de corrección nuevo y ponderación de fallos y recuperaciones, usando learning rate de 1e-5 en la cabeza y 1e-6 en el backbone. Las rondas 16–20 conservaron buffer y optimizador y añadieron 3.000 trayectorias y 60.000 ventanas de corrección; las rondas 21 y 22 añadieron 1.200 trayectorias y 1.500 actualizaciones. El checkpoint completo de la ronda 22 incluye el estado de AdamW en el paso 39.360. La inferencia ejecuta 5 pasos por predicción a 30 Hz, limitando el cambio articular respecto al comando previo antes de aplicar los límites.

## Capacidades

- Generación de acciones visuomotoras para tres tareas de manipulación simuladas: levantar (task ID 0), apilar (task ID 1) y clasificar (task ID 2).
- Action chunking: predice 30 pasos de acción por inferencia, con 5 pasos ejecutados por predicción a 30 Hz.
- Control bimanual en la tarea de clasificación (orden de brazos izquierdo, derecho) y mono-brazo derecho en levantar y apilar.
- Salidas auxiliares de localización: coordenadas de imagen normalizadas y logits de agarre en orden rojo, verde.
- Conversión de intención de cierre a apertura de pinza mediante `BinaryGripper` en `gripper.py`, usando realimentación en cada tick de control.
- Soporte de historial temporal de 4 observaciones (repitiendo la primera si falta historial).
- No dispone de generación de texto, visión general, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el modelo se integra en el bucle de evaluación del proyecto GitHub para medir tasas de éxito en las tres tareas con semillas fijas o ampliadas, útil para comparar rondas de DAgger.
- Investigación en DAgger y corrección de profesor: sirve como punto de partida para continuar el entrenamiento con nuevas rondas, reutilizando el buffer de corrección y el estado del optimizador incluido en el checkpoint.
- Prototipado de action chunking en robótica: la arquitectura compacta (5,57 M de parámetros, 30 pasos de acción por inferencia) permite estudiar el efecto del horizonte de predicción y la frecuencia de control (30 Hz, 5 pasos por predicción) en un entorno controlado.
- Benchmark de robustez ante aleatorización de dominio: el perfil ampliado con variación visual, calibración de ±4 % y ±4° y cambios de física y control permite medir la degradación de la política fuera de las semillas de entrenamiento.
- Aprendizaje de manipulación bimanual: la tarea de clasificación con dos brazos y dos zonas objetivo sirve para estudiar coordinación bimanual en políticas de imitación de baja capacidad.
- Verificación de tuberías de inferencia: el script `example.py` ejecuta en CPU con tensores sintéticos y comprueba formas de entrada y salida, útil como test de integración antes de conectar un simulador o un robot.
- Base para transferencia sim-to-real: aunque el rendimiento físico es desconocido, el checkpoint puede servir de inicialización para ajuste fino en un robot SO-101 real antes de validar en hardware.

## Benchmarks y rendimiento

Resultados de simulación publicados en la model card (100 episodios por tarea, plazo de 45 segundos):

| Evaluación | Checkpoint | Lift | Stack | Sort | Overall |
|---|---|---:|---:|---:|---:|
| Aleatorización original | 10 | 100 % | 95 % | 98 % | 97,7 % |
| Aleatorización original | 15 | 100 % | 93 % | 97 % | 96,7 % |
| Aleatorización original | 20 | 99 % | 96 % | 95 % | 96,7 % |
| Aleatorización original | 22 | 100 % | 98 % | 98 % | 98,7 % |
| Aleatorización ampliada | 10 | 97 % | 81 % | 84 % | 87,3 % |
| Aleatorización ampliada | 15 | 99 % | 82 % | 96 % | 92,3 % |
| Aleatorización ampliada | 20 | 99 % | 91 % | 96 % | 95,3 % |
| Aleatorización ampliada | 22 | 100 % | 95 % | 99 % | 98,0 % |

La ronda 22 superó 296/300 episodios en validación fija y 294/300 en el perfil ampliado. El perfil ampliado usa 300 escenas emparejadas fuera de las semillas de entrenamiento y validación fija, con variación visual, calibración hasta ±4 % y ±4° y variación de control y física. La ronda 22 registró ocho éxitos más que la ronda 20 en esas escenas. Apilar exige una pila estable tras el agarre y clasificar exige colocación estable en ambas zonas objetivo, con medio segundo de estabilidad en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,4 GB y los pesos de inferencia suman 5,57 M de parámetros (decenas de MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer; la model card indica que el ejemplo funciona en CPU con tensores sintéticos.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con soporte PyTorch es suficiente (RTX 3060 o superior para ejecución en tiempo real con margen).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; también en CPU para pruebas de formas.
- Opciones de despliegue: PyTorch nativo con `modeling_so101.py` y `load_policy()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible; la evaluación ejecuta 5 pasos por predicción a 30 Hz, lo que implica una inferencia cada 5 ticks de control, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, las rondas previas del mismo modelo (10, 15 y 20) se comparan en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El rendimiento en un robot físico es desconocido: todo el entrenamiento y la evaluación se realizaron en simulación.
- La licencia no está disponible en los metadatos ni en la model card, por lo que no se puede confirmar el uso comercial.
- El modelo solo cubre tres tareas simuladas con un task ID discreto; no generaliza a otras tareas sin reentrenamiento.
- La tarea de apilar (stack) es la más sensible a la aleatorización ampliada (95 % frente a 100 % en levantar), lo que indica mayor fragilidad ante variaciones de física y control.
- El historial de entrada está fijado a 4 observaciones en t−15, t−10, t−5 y t; si falta historial debe repetirse la primera observación, lo que puede degradar el comportamiento en arranques en frío.
- El ejemplo incluido no ejecuta simulador ni conecta con robot; solo verifica formas con tensores sintéticos. La model card recomienda revisar los archivos Python antes de ejecutarlos.
- El acceso al repositorio GitHub de evaluación y continuación puede requerir permisos.
- No se publican sesgos, tasas de alucinación ni comportamiento fuera de las condiciones simuladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StanleyYang/so101-multitask-dagger-mt01
- Guía de evaluación y continuación (GitHub): https://github.com/pakhomovee/embodied-ai-vlm/blob/dagger/wiki/training/multitask-handoff.md
