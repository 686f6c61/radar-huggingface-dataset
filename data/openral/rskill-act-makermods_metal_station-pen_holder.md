# OpenRAL/rskill-act-makermods_metal_station-pen_holder

## Resumen

rskill-act-makermods_metal_station-pen_holder es un paquete de política robótica publicado por OpenRAL que envuelve el modelo ACT (Action Chunking Transformer) entrenado por MakerMods para la estación de brazos bimanual MakerMods Metal Arm Station. El modelo resuelve una tarea concreta de manipulación: el brazo izquierdo levanta un portabolígrafos de una estantería y lo sostiene a media altura, el brazo derecho introduce un rotulador en él y el brazo izquierdo devuelve el portabolígrafos a su sitio.

Técnicamente es un ACT de lerobot 0.6.0 con backbone ResNet-18 por vista, un codificador de 4 capas y un decodificador de 1 capa con latente VAE de 32 dimensiones, y aproximadamente 51,6 M de parámetros (207 MB en fp32). Consume tres vistas RGB de 480 × 640 (cámara superior y dos cámaras de muñeca) más un estado de 14 dimensiones (6 articulaciones por brazo en grados más el recorrido de cada pinza) y emite fragmentos de 100 pasos de posiciones articulares absolutas a 30 Hz.

Es relevante ahora porque forma parte del ecosistema OpenRAL de habilidades robóticas reutilizables (rSkill): el paquete no copia pesos, sino que apunta al repositorio upstream fijado por commit y añade un manifiesto `rskill.yaml` que declara el contrato de capacidad, las unidades, la base temporal y los alias de cámara. La model card documenta explícitamente que el modelo falla en bucle cerrado en el gemelo MuJoCo, lo que lo convierte en un caso de estudio útil sobre la brecha entre reproducción de acciones grabadas y ejecución autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), lerobot 0.6.0; ResNet-18 por vista, encoder de 4 capas, decoder de 1 capa, latente VAE de 32-D |
| Parametros totales | ~51,6 M (207 MB en fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de 3 vistas + estado de 14-D, horizonte de acción de 100 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos PyTorch referenciados desde el repo upstream `makermods/act_pen_holder_bi` (commit `a4af0cc4`); el paquete OpenRAL solo añade `rskill.yaml`, no copia pesos |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que mapea observaciones (imágenes y estado propioceptivo) a fragmentos de acciones. En esta implementación, cada una de las tres vistas RGB de 480 × 640 pasa por un backbone ResNet-18 independiente; las características resultantes se combinan con el estado de 14-D y se procesan con un codificador de 4 capas y un decodificador de 1 capa que predice un chunk de 100 pasos de posiciones articulares absolutas (en grados) y recorridos de pinza. La normalización es MEAN_STD sobre estado, imágenes y acción, aplicada por los procesadores propios del checkpoint (`policy_preprocessor` / `policy_postprocessor`). No hay ensamblado temporal: el chunk se reproduce completo antes de la siguiente inferencia (`n_action_steps` 100).

El entrenamiento se realizó sobre 41 episodios reales de teleoperación del dataset `makermods/pen_holder_bi_20260723_161553`, a 30 Hz. No se especifica en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplica típicamente a ACT, que es imitación supervisada). El contrato de unidades es parte de la innovación del paquete: `action_contract.joint_units: degrees` convierte radianes ↔ grados en los brazos y `gripper_scale: 100` convierte la pinza normalizada [0 cerrado, 1 abierto] ↔ recorrido; un recorrido comandado por encima de 100 se satura a totalmente abierto. La escena `metal_pen_holder` convierte en escena mediante `converts_policy_units` (articulación 8 = recorrido / 2000 − 1,25 mm, por brazo).

## Capacidades

- Manipulación bimanual de precisión: levantar, sostener y recolocar un portabolígrafos, e insertar un rotulador en él.
- Acciones declaradas en el manifiesto: `pick`, `place`, `insert`.
- Objetos: `pen` y `pen_holder`; escena: `tabletop`.
- Entrada multimodal: tres vistas RGB (superior, muñeca izquierda, muñeca derecha) más estado propioceptivo de 14-D.
- Salida de control a 30 Hz en chunks de 100 pasos de posiciones articulares absolutas en grados con recorridos de pinza.
- Condicionamiento por prompt de tarea: la cadena de entrenamiento es "Move the pen holder with the left arm and put the pen into it with the right arm".
- Agarre calibrado del rotulador: diámetro de 20 mm, recorrido sostenido en el dataset p10 19,1 / mediana 21,2 / p90 23,2 (máximo 25,6); las pinzas rígidas del gemelo se asientan en 22,2 y sostienen hasta un comando de 24.
- No soporta tool calling, function calling, razonamiento multi-paso genérico, visión general, audio ni modo thinking: es una política de control específica de tarea.

## Casos de uso

- Automatización de una celda de ensamblaje con portabolígrafos: el modelo ejecuta la secuencia completa de recoger el vaso, insertar el rotulador y devolverlo, adecuado para demostrar flujos bimanuales en una estación Metal Arm.
- Referencia de imitación para nuevos operarios robóticos: sirve como política base (warm start) sobre la que entrenar variantes con más datos o con ajuste fino en la misma estación.
- Evaluación de gemelos digitales: la escena MuJoCo `scenes/sim/makermods_metal_pen_holder.yaml` permite reproducir el episodio 0 en bucle abierto con las acciones grabadas y comparar contra la ejecución en bucle cerrado, un caso práctico para validar pipelines de simulación.
- Investigación en imitación bimanual: con 51,6 M de parámetros y 2 GB de VRAM mínima, es un banco de pruebas ligero para estudiar chunking de acciones, normalización MEAN_STD y contratos de unidades.
- Docencia y demostraciones de robótica: el tamaño reducido y la licencia Apache 2.0 permiten desplegarlo en laboratorios con GPU de consumo para ilustrar el ciclo observación-acción de un VLA.
- Integración en el ecosistema OpenRAL: el manifiesto `rskill.yaml` con alias de cámara y unidades permite componer esta habilidad con otras rSkill en un runtime común, útil para probar orquestación de habilidades.
- Análisis de fallos en producción: la model card documenta un fallo reproducible en bucle cerrado (el brazo izquierdo se detiene junto al vaso y el derecho flota sobre el rotulador sin agarrar nada en 900 pasos), útil como caso de regresión para pipelines de evaluación.

## Benchmarks y rendimiento

La model card reporta una evaluación en el gemelo MuJoCo en bucle cerrado con 30 episodios de benchmark, todos calificados como `fail`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a una política de control robótico.

| Evaluacion | Entorno | Episodios | Resultado |
|---|---|---|---|
| Bucle cerrado, seed 0 | MuJoCo, escena `makermods_metal_pen_holder.yaml` | 1 (900 pasos) | fallo: el brazo izquierdo se detiene junto al vaso, el derecho flota sobre el rotulador, sin agarre |
| Benchmark agregado | MuJoCo | 30 | 30 `fail` |
| Bucle abierto, episodio 0 | MuJoCo, acciones grabadas | 1 | reproducción correcta (no es la política) |

## Requisitos de hardware

- VRAM mínima declarada en el manifiesto: 2,0 GB.
- Latencia declarada: 100 ms por inferencia (chunk de 100 pasos a 30 Hz).
- Precisión: fp32; runtime PyTorch.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño (51,6 M de parámetros) cabe holgadamente en cualquier GPU de consumo moderna, aunque no se detallan modelos concretos.
- Cabe en GPU de consumo: sí, según el mínimo de 2 GB de VRAM; no se enumeran modelos concretos.
- Opciones de despliegue: lerobot 0.6.0 (librería declarada), runtime PyTorch; el paquete se ejecuta con la CLI de OpenRAL (`openral sim run --config ... --rskill ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Throughput: no disponible; solo se declara la latencia de 100 ms por inferencia.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables (parámetros, contexto, rendimiento o licencia) para establecer una comparativa rigurosa. El propio paquete referencia como upstream `makermods/act_pen_holder_bi` (mismo modelo, sin el manifiesto rSkill) y menciona un gemelo de un solo brazo con su propio mapa de unidades, pero no se ofrecen cifras comparativas de rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-act-makermods_metal_station-pen_holder | ~51,6 M | no aplica (horizonte de 100 pasos) | 30/30 fallos en bucle cerrado (MuJoCo) | apache-2.0 | Hugging Face (paquete que apunta a upstream) |
| makermods/act_pen_holder_bi | ~51,6 M (mismo checkpoint) | no aplica | no disponible | no disponible en la información | Hugging Face (commit `a4af0cc4`) |
| Otros ACT de lerobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo falla en bucle cerrado en el gemelo MuJoCo: 30 de 30 episodios de benchmark calificados como `fail`; el brazo izquierdo se detiene junto al vaso y el derecho flota sobre el rotulador sin agarrar nada en 900 pasos.
- La reproducción correcta del episodio 0 en bucle abierto corresponde a las acciones grabadas del dataset, no a la política; no debe interpretarse como evidencia de funcionamiento autónomo.
- El paquete no contiene pesos: apunta al repositorio upstream fijado por commit; cualquier cambio o retirada del upstream rompe la reproducibilidad.
- Idiomas: solo inglés (la cadena de prompt de entrenamiento está en inglés); no hay capacidades multilingües.
- Ámbito muy restringido: una única tarea, dos objetos y una escena de sobremesa; no generaliza a otras tareas, objetos o estaciones sin reentrenamiento.
- Sin ensamblado temporal (`n_action_steps` 100): el chunk se reproduce completo, lo que reduce la capacidad de reacción ante perturbaciones externas.
- Riesgo de alucinación en el sentido de acciones incorrectas o fuera de distribución: la política puede abrir la pinza en momentos no deseados (en los runs de warm start, la apertura del agarre del rotulador de 21 a 26 en ~20 pasos se interpreta como liberación deliberada lejos del vaso, no como deslizamiento).
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con 41 episodios de teleoperación de un operador, puede heredar sesgos de estilo de manipulación y de posiciones iniciales.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos en el paquete y la dependencia del upstream deben verificarse antes de producción.
- La calibración de unidades (grados, recorrido de pinza, saturación a 100) es específica de esta estación; un uso en otro embodiment requiere adaptar el contrato del manifiesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-act-makermods_metal_station-pen_holder
- Modelo upstream: https://huggingface.co/makermods/act_pen_holder_bi
- Dataset de entrenamiento: https://huggingface.co/datasets/makermods/pen_holder_bi_20260723_161553
- Paper de ACT: https://arxiv.org/abs/2304.13705
- Vídeo del rollout en bucle cerrado (fallo): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/simulation/metal-pen-holder_act-pen-holder-bi_fail/full.mp4
- Póster del rollout: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/simulation/metal-pen-holder_act-pen-holder-bi_fail/poster.jpg
