# StanleyYang/so101-home-dagger-061

## Resumen

SO-101 Home Copy · Lift and Stack (referencia `StanleyYang/so101-home-dagger-061`) es una política de manipulación robótica de un solo brazo para el robot SO-101, entrenada mediante aprendizaje por imitación con el algoritmo DAgger (Dataset Aggregation). El modelo forma parte de una campaña de entrenamiento en la que se han ejecutado al menos 37 rondas de agregación de datos, de las cuales esta revisión corresponde a la ronda 30, seleccionada por maximizar la puntuación de la tarea más débil y, en caso de empate, la media.

La política resuelve dos tareas concretas: levantar un bloque (Lift) y apilar un bloque rojo sobre uno verde (Stack). Con 5.603.285 parámetros, una ventana de observación de cuatro pasos a 240 Hz y un plan de acción de 30 pasos a 30 Hz, el modelo es lo bastante pequeño como para ejecutarse en tiempo real en hardware modesto, lo que lo hace relevante para experimentación en robótica de bajo coste con el brazo SO-101.

Es un modelo derivado (fine-tuning) del checkpoint base `StanleyYang/so101-multitask-dagger-motor-history`, y su rendimiento se ha medido únicamente en el simulador Home Copy: no hay mediciones en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor con tronco compartido ResNet-18, GRU con compuerta para historial motor causal y decodificador transformer |
| Parametros totales | 5.603.285 (5.608.028 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de observación de 4 pasos temporales; plan de acción de 30 pasos (replanificación a 6 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin entrada de texto libre) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch (`round-0030.pt`) |

## Arquitectura y entrenamiento

El actor combina tres componentes: un tronco ResNet-18 compartido que procesa dos vistas RGB (cámara lateral tipo teléfono y cámara de muñeca), un GRU con compuerta que modela el historial motor causal a partir de las últimas 16 peticiones de ángulos y mediciones, y un decodificador transformer que genera un plan de 30 pasos con cinco ángulos absolutos de brazo y un logit de cierre de pinza por paso. La inicialización partió del actor 0 de la ronda 16 de la campaña TA.

El entrenamiento de la ronda Home utilizó 800 demostraciones exitosas nuevas, 500 actualizaciones de clonación de comportamiento (behavior cloning) y 27.750 actualizaciones de DAgger hasta este checkpoint. El profesor congelado sin estado fue la revisión 061, cuya cualificación completa de estrés quedó incompleta. La función objetivo compara comandos calibrados y alineados con el retardo sin recorte de brazo; los límites nativos los aplica el simulador después de los efectos del motor. No se reporta uso de RLHF ni DPO.

## Capacidades

- Política de manipulación robótica para dos tareas: Lift (agarre opuesto con carga, bloque a 50 mm sobre la mesa durante 3 s, deriva ≤ 3 mm y cambio de orientación ≤ 3°) y Stack (rojo apoyado sobre verde, verde sobre la mesa, ambos libres del brazo y estables 120 ticks físicos).
- Entrada multimodal: dos vistas RGB uint8 de 144×192 a 240 Hz con edad de captura de 16 ticks, cinco ángulos medidos del seguidor en grados, lectura nativa de pinza en porcentaje e intención previa de cierre.
- Historial motor explícito de 16 filas con par de ángulos (solicitado previo y medido siguiente) y bit de validez.
- Salida de plan de acción de 30 pasos a 30 Hz, con cinco ángulos absolutos y logit de cierre por paso; se aplican los cinco primeros a 30 Hz y se replanifica a 6 Hz.
- Selección de tarea mediante un entero (`task`: 0 para Lift, 1 para Stack); el tercer embedding heredado no se utiliza.
- Robustez a perturbaciones: jitter de brazo añadido que cesa tras ocho ticks cargados y se reanuda si se pierde el agarre sostenido, con sesgo y retardo activos.
- No se reportan capacidades de tool calling, agentes genéricos, multilingüismo ni visión general fuera de las dos cámaras del robot.

## Casos de uso

- Aprendizaje por imitación en laboratorio: el modelo sirve como referencia para estudiar la curva de mejora de DAgger, ya que la model card documenta resultados por ronda (la ronda 30 fue la primera con 0/40 en Lift antes de DAgger y 36/40 tras el entrenamiento).
- Apilado de bloques en banco de pruebas con SO-101: con la cámara de muñeca y la lateral y el historial motor, el modelo puede cerrar el lazo a 6 Hz de replanificación para completar la tarea Stack en menos de 45 s.
- Validación de robustez a perturbaciones motoras: las condiciones Native, Moderate y Strong motor permiten medir la degradación del agarre y la tolerancia al retardo antes de llevar la política a un brazo físico.
- Investigación en currículos de DAgger: el repositorio incluye las métricas por ronda (ronda 9 primera en completar ambas tareas, ronda 27 primera en superar el 50 % en ambas, ronda 28 primera en pasar los diez casos fijos), útil para comparar estrategias de recolección de datos.
- Integración en simuladores de código abierto: el simulador de referencia (`pakhomovee/embodied-ai-vlm`, commit `8308d80e`) proporciona el entorno de física y los contratos de entrada, lo que permite reproducir la evaluación.
- Prototipado de bajo coste en robótica educativa: con ~5,6 M de parámetros y pesos en safetensors de 0,1 GB, el modelo cabe en GPU de consumo y puede servir como base para tareas domésticas sencillas con el SO-101.

## Benchmarks y rendimiento

Resultados de desarrollo en el simulador Home Copy (no hay mediciones en hardware físico). Cada tarea dispone de 45 s; las tres condiciones motoras particionan el total aleatorizado y los cinco casos fijos son independientes. El conjunto de test final permanece sellado y no se usó para la selección.

| Condición | Casos por tarea | Lift | Stack |
|---|---:|---:|---:|
| Total aleatorizado | 40 | 36 | 32 |
| Motor nativo | 12 | 11 | 10 |
| Motor moderado | 20 | 17 | 18 |
| Motor fuerte | 8 | 8 | 4 |
| Regresión fija | 5 | 4 | 5 |

Evolución destacada por ronda:

| Política | Lift (aleatorizado) | Stack (aleatorizado) | Lift (fijo) | Stack (fijo) |
|---|---:|---:|---:|---:|
| Actor inicial | 0/40 (0 %) | 0/40 (0 %) | 0/5 | 0/5 |
| BC tras 250 actualizaciones | 0/40 (0 %) | 0/40 (0 %) | 0/5 | 0/5 |
| BC tras 500 actualizaciones (ronda 0) | 1/40 (2,5 %) | 0/40 (0 %) | 1/5 | no disponible |
| Ronda 30 (este checkpoint) | 36/40 | 32/40 | 4/5 | 5/5 |

La ronda 30 empató con la ronda 31 en 32/40 en la tarea más débil y ganó por media de éxito entre Lift y Stack (85 % frente a 80 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 5,6 M de parámetros y un tronco ResNet-18, el modelo es muy pequeño y cabe holgadamente en cualquier GPU de consumo, pero no se han publicado cifras de VRAM ni de latencia.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con soporte PyTorch y TorchVision (incluidas RTX 30/40 de consumo) debería ser suficiente.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (5,6 M de parámetros); no se especifica un mínimo.
- Opciones de despliegue: el repositorio usa PyTorch y TorchVision directamente, carga todos los 209 tensores en modo estricto y no requiere descargar redes preentrenadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles. La interfaz exige aplicar cinco pasos de plan a 30 Hz y replanificar a 6 Hz, lo que fija un requisito de inferencia por debajo de ~166 ms por replanificación, pero no se reportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tareas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `StanleyYang/so101-home-dagger-061` (este) | 5,6 M | 4 pasos de observación, plan de 30 pasos | Lift y Stack en SO-101 | No disponible | Hugging Face, 0 descargas, 0 likes |
| `StanleyYang/so101-multitask-dagger-motor-history` (base) | No disponible | No disponible | Multitarea DAgger con historial motor | No disponible | Hugging Face (modelo base declarado) |
| Otras políticas de manipulación para SO-101 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los resultados (36/40 Lift, 32/40 Stack) corresponden exclusivamente al simulador Home Copy; el rendimiento en hardware físico no se ha medido.
- La licencia no está especificada, por lo que no se garantiza el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El modelo está restringido a dos tareas concretas (Lift y Stack) y a la morfología del brazo SO-101; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- El profesor congelado (revisión 061) tenía una cualificación de estrés incompleta, lo que introduce incertidumbre sobre la cobertura de casos límite.
- El conjunto de test final permanece sellado y no se ha evaluado, por lo que la estimación de generalización fuera de los casos de desarrollo es desconocida.
- El repositorio no incluye el dataset de replay, lo que impide reproducir exactamente la continuación del entrenamiento.
- El código de ejemplo usa entradas sintéticas y no incluye interfaz de hardware; cualquier integración física debe conservar los límites de seguridad del brazo real.
- La ronda 30 se entrenó antes de completar la recolección y evaluación de la ronda 38, por lo que no incorpora datos posteriores.
- Riesgo de sesgo y alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de fallo de agarre bajo condiciones de motor fuerte (4/8 en Stack frente a 10/12 en nativo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StanleyYang/so101-home-dagger-061
- Modelo base: https://huggingface.co/StanleyYang/so101-multitask-dagger-motor-history
- Simulador de referencia (commit fijado): https://github.com/pakhomovee/embodied-ai-vlm/tree/8308d80e903afd0bba0706a15628c08888dc04ce
- Repositorio del simulador (raíz): https://github.com/pakhomovee/embodied-ai-vlm
