# OpenRAL/rskill-smolvla-so101-leisaac_pick_orange

## Resumen

rskill-smolvla-so101-leisaac_pick_orange es un paquete de habilidad robótica (rSkill) publicado por OpenRAL que envuelve un modelo SmolVLA afinado para una tarea concreta de manipulación: recoger tres naranjas de una encimera de cocina y colocarlas en un plato con un brazo seguidor SO-101. El modelo subyacente es SmolVLA, una política visión-lenguaje-acción (VLA) de aproximadamente 0,45 mil millones de parámetros descrita en el artículo arXiv 2506.01844, que combina un backbone SmolVLM2-500M de 16 capas con un experto de acción basado en flow matching. El paquete apunta al checkpoint `edge-inference/smolvla-so101-pick-orange` (fijado al commit `71cf4a9`) y añade un manifiesto `rskill.yaml` con comprobación de capacidades, alias de ranuras de cámara, calibración de unidades por articulación y base temporal de 60 Hz.

El modelo resuelve un problema muy acotado: ejecutar una única instrucción ("Grab orange and place into plate") en el entorno de simulación LeIsaac sobre Isaac Sim, emitiendo trozos de 50 pasos de posiciones articulares absolutas de 6 grados de libertad a partir de dos vistas RGB de 640×480 (cámara frontal fija y cámara de muñeca). Se entrenó con 60 episodios de teleoperación simulada del conjunto de datos LightwheelAI/leisaac-pick-orange.

Su relevancia es la de un ejemplo reproducible de despliegue de políticas VLA en simulación con un contrato de observación-acción explícito y calibración documentada, más que la de un modelo de propósito general. La licencia Apache-2.0 y el tamaño reducido (VRAM mínima declarada de 1,5 GB) lo hacen accesible para experimentación en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA: backbone SmolVLM2-500M de 16 capas con codificador de visión congelado y experto de acción de flow matching |
| Parametros totales | ~0,45 B (aproximadamente 450 millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (dtype declarado en el manifiesto); no se documentan otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (libreria lerobot; el repo declara 0,0 GB) |

Otros datos del manifiesto OpenRAL: familia `smolvla`, VRAM mínima 1,5 GB, latencia declarada 400 ms, runtime PyTorch, dtype bf16.

## Arquitectura y entrenamiento

SmolVLA es una política visión-lenguaje-acción que combina un backbone SmolVLM2-500M de 16 capas, con el codificador de visión congelado, y un experto de acción entrenado con flow matching. La entrada son dos vistas RGB de 640×480 (cámara frontal fija y cámara montada en la pinza) más el estado articular de 6 dimensiones; la salida es un trozo de 50 pasos de objetivos articulares absolutos de 6 ejes, que se reproduce completo antes de la siguiente inferencia, tal como hace la evaluación de LeIsaac con `policy_action_horizon 50`.

El ajuste fino se realizó en LeIsaac (Isaac Sim) sobre 60 episodios de teleoperación simulada del conjunto de datos LightwheelAI/leisaac-pick-orange, con una única cadena de tarea: "Grab orange and place into plate". No se documentan en la información disponible el número de tokens, la composición completa del dataset ni si hubo RLHF o DPO. Una innovación técnica destacable del paquete es la calibración explícita de unidades: LeIsaac no registra grados planos, sino que mapea el ángulo USD de cada articulación al rango normalizado del motor real mediante `lerobot = (deg − jl0) / (jl1 − jl0) · (ml1 − ml0) + ml0`, aplicado tanto a la acción como al estado de observación. El manifiesto declara esta calibración como `action_contract.joint_calibration` con la forma `policy = scale · robot + offset`, que `PolicyIOCodec` aplica en el runner de despliegue y en la escena `isaac_sim`. La base temporal es de 60 Hz, con una acción por paso de simulación de 1/60 s.

## Capacidades

- Manipulación robótica de una sola tarea: recoger tres naranjas de la encimera y colocarlas en un plato.
- Acciones declaradas en el manifiesto: `pick`, `place`, `pick_and_place`.
- Objetos soportados: `orange` y `plate`; escena: `kitchen`.
- Emisión de trozos de acción de 50 pasos de 6 grados de libertad en posiciones articulares absolutas, en unidades de motor SO-101 normalizadas de LeIsaac.
- Entrada multimodal: dos vistas RGB de 640×480 (frontal y muñeca) más estado articular de 6 dimensiones.
- Condicionamiento por instrucción en lenguaje natural, limitado a la cadena exacta "Grab orange and place into plate".
- Integración con el runtime OpenRAL: `openral sim run` sobre backend Isaac Sim 6.x y grafo de despliegue completo (`openral deploy sim`) con núcleo de seguridad y comprobación de colisiones del mundo.
- Comprobación de capacidades, alias de ranuras de cámara y calibración por articulación mediante el manifiesto `rskill.yaml`.
- No se documentan tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Validación de políticas VLA en simulación: ejecutar `openral sim run` con el manifiesto incluido para reproducir la tarea PickOrange en Isaac Sim 6.1 y comparar el comportamiento con el episodio de referencia (éxito en 1571 pasos, 26 s a 60 Hz, semilla 0, bf16 sobre RTX 5090).
- Prueba de extremo a extremo de un pipeline de despliegue robótico: usar `openral deploy sim` con el núcleo de seguridad y la comprobación de colisiones con OctoMap para verificar el grafo completo a 60 Hz antes de trasladar la lógica a hardware.
- Referencia de contrato de observación-acción: emplear las tablas de formas y claves (`observation.images.camera1`, `observation.images.camera2`, `observation.state`, `task`) como plantilla para integrar otras políticas en el mismo runner.
- Calibración de brazos SO-101: reutilizar la tabla de límites USD y rangos de motor (`scale` y `offset` por articulación) para mapear comandos de política a unidades de motor reales en el despliegue.
- Docencia y experimentación con flow matching en robótica: el tamaño de ~0,45 B y la VRAM mínima de 1,5 GB permiten ejecutar el modelo en GPU de consumo para estudiar el comportamiento de un experto de acción.
- Pruebas de robustez de una política de una sola instrucción: lanzar múltiples episodios con `--n-episodes` y guardar vídeo para analizar fallos de agarre o de colocación en la escena de cocina.
- Base para ajuste fino de nuevas habilidades: partir del checkpoint enlazado y del formato de datos de LeIsaac para entrenar variantes sobre otras tareas con el mismo embodiment.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento documentado es cualitativo y de un episodio concreto: éxito en la tarea PickOrange con las tres naranjas en el plato en 1571 pasos (26 s a 60 Hz), semilla 0, bf16 sobre RTX 5090, en una ejecución registrada de OpenRAL con `openral sim run`. El manifiesto declara además una latencia de 400 ms y una VRAM mínima de 1,5 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,5 GB mínimos según el manifiesto, en bf16.
- GPU recomendadas: RTX 5090 para la ejecución de referencia documentada; cualquier GPU con al menos 1,5 GB de VRAM y soporte de bf16 debería bastar para la inferencia del modelo.
- Cabe en GPU de consumo: sí, con el mínimo declarado de 1,5 GB.
- Requisito adicional de simulación: Isaac Sim 6.x (por ejemplo, instalación binaria en `/opt/isaac-sim`) con una GPU RTX y aceptación de la EULA de Omniverse Kit (`OMNI_KIT_ACCEPT_EULA=YES`).
- Opciones de despliegue: `openral sim run` sobre el backend Isaac Sim 6.x y `openral deploy sim` para el grafo completo (runner, HAL y núcleo de seguridad con colisión de mundo) a 60 Hz. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia declarada de 400 ms por inferencia; los trozos de 50 acciones se reproducen completos antes de la siguiente inferencia, con una acción por paso de simulación a 60 Hz.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento o licencia de alternativas) para construir una comparativa rigurosa. El propio paquete se basa en SmolVLA (arXiv 2506.01844) y apunta al checkpoint `edge-inference/smolvla-so101-pick-orange`; cualquier comparación con otras políticas VLA requeriría datos que no están disponibles aquí.

## Limitaciones y advertencias

- Política de una sola tarea: el conjunto de entrenamiento tiene exactamente una instrucción, por lo que solo debe solicitarse literalmente "Grab orange and place into plate"; otras instrucciones quedan fuera de su distribución de entrenamiento.
- Entrenada solo en simulación (LeIsaac/Isaac Sim) con 60 episodios de teleoperación; no hay evidencia documentada de transferencia a hardware real.
- El campo `inference: false` en la model card indica que el repositorio no está pensado para inferencia directa a través de la infraestructura de Hugging Face.
- Dependencia fuerte del entorno: las unidades de motor de LeIsaac, la calibración por articulación, la base temporal de 60 Hz y las ranuras de cámara son específicas del contrato del manifiesto; usarla fuera de ese contrato requiere replicar la calibración.
- La cola de la pinza entre −10 y 0° (lectura cerrada en entrenamiento en torno a −7,5°) queda fuera del rango `[0, 1]` del manifiesto, por lo que los comandos en esa zona se recortan al extremo cerrado.
- Idiomas: solo inglés (`en`); no se documentan capacidades multilingües.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni evaluaciones de alucinación en la información disponible; al ser una política de acción, el riesgo principal es el fallo de ejecución física, no la generación de texto.
- Licencia Apache-2.0, que permite uso comercial; el paquete declara `rskill-license:apache-2.0` y la model card del checkpoint enlazado también Apache-2.0, fijado al commit `71cf4a9`.
- El tamaño del repositorio se declara como 0,0 GB, lo que sugiere que los pesos no están alojados en este repositorio sino referenciados en el checkpoint externo; conviene verificar la disponibilidad real de los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-smolvla-so101-leisaac_pick_orange
- Checkpoint referenciado: https://huggingface.co/edge-inference/smolvla-so101-pick-orange
- Artículo SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio LeIsaac: https://github.com/LightwheelAI/leisaac
- Conjunto de datos: https://huggingface.co/datasets/LightwheelAI/leisaac-pick-orange
- Vídeo de la ejecución de referencia: media/leisaac-pick-orange_success.mp4 (ruta relativa dentro del repositorio del modelo)
