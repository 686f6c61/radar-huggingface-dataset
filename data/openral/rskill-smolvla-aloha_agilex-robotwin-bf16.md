# OpenRAL/rskill-smolvla-aloha_agilex-robotwin-bf16

## Resumen

`rskill-smolvla-aloha_agilex-robotwin-bf16` es un paquete de habilidad (rSkill) publicado por OpenRAL que envuelve el checkpoint `lerobot/smolvla_robotwin`, un modelo de visión-lenguaje-acción (VLA) de 0,45 B de parámetros basado en SmolVLA y ajustado fino sobre el conjunto de datos unificado de RoboTwin 2.0. Resuelve el problema de dotar a un agente robótico de una política multi-tarea capaz de generar comandos de articulación para un robot bimanual AgileX "aloha-agilex" de 14 grados de libertad a partir de tres vistas RGB.

El paquete no copia los pesos: el manifiesto `rskill.yaml` referencia `hf://lerobot/smolvla_robotwin` y añade comprobación de capacidades, exposición de licencia, presupuesto de latencia y registro local para el framework de agentes robóticos OpenRAL. Es relevante porque empaqueta de forma reproducible una política VLA pequeña (0,45 B, bf16) con un contrato de observación y acción explícito, orientada a la evaluación en el benchmark RoboTwin 2.0 mediante un sidecar SAPIEN fuera de proceso.

El modelo opera sobre tres cámaras de 256×256 píxeles (cabeza y muñecas izquierda y derecha) y un estado articular de 14 dimensiones, y emite bloques de acción de longitud 50 como posiciones articulares absolutas. Su presupuesto de latencia declarado es de 250 ms por bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 0,45 B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (dtype declarado en el manifiesto); no se enumeran otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | pesos PyTorch referenciados en `hf://lerobot/smolvla_robotwin` (runtime pytorch, dtype bf16); no se especifica el formato de fichero de pesos |

Especificaciones adicionales del contrato de la habilidad:

| Parametro | Valor |
|---|---|
| Embodiment | aloha_agilex (bimanual, 14-DoF) |
| Espacio de accion | posicion articular de 14 dimensiones (absoluta) |
| Camaras de entrada | camera1 (cabeza), camera2 (muñeca izquierda), camera3 (muñeca derecha), 256×256 RGB |
| Estado de entrada | `observation.state`, forma `(14,)`, float32 |
| Salida | bloque de accion `(50, 14)`, float32 |
| Chunk size / n_action_steps | 50 / 50 |
| Presupuesto de latencia | 250,0 ms por bloque |
| Runtime | pytorch |
| Libreria | lerobot |
| Pipeline | robotics |
| Tareas evaluadas | robotwin |
| Version del manifiesto | 0.1.0 |
| Rol | s1 |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia SmolVLA con 0,45 B de parámetros, construido sobre la base `lerobot/smolvla_base` y ajustado fino sobre el conjunto de datos unificado de RoboTwin 2.0 (`lerobot/robotwin_unified`, anteriormente `pepijn223/robotwin_unified_v3`). El conjunto cubre 50 tareas bimanuales en el simulador SAPIEN con el embodiment aloha-agilex. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación operativa del paquete es el contrato de inferencia por bloques: el adaptador `smolvla` de OpenRAL ejecuta inferencia chunked y reproduce bloques de 50 acciones como comandos absolutos de posición articular de 14 dimensiones. RoboTwin se ejecuta en un sidecar SAPIEN/CuRobo separado (Python 3.12, con `mplib==0.2.1`, que entra en conflicto con la fijación de ManiSkill del entorno virtual de openral); el sidecar devuelve las tres vistas RGB y el estado articular de 14 dimensiones, y el adaptador reenvía los bloques de acción. El manifiesto fija `state_contract.dim: 14` para alinearse con las estadísticas de normalización de `policy_preprocessor.json`.

## Capacidades

- Generación de acciones robóticas multi-tarea: políticas para las acciones `generalist`, `pick`, `place` y `transfer`.
- Manipulación bimanual sobre objetos `block`, `pot`, `cup` y `hammer` en escenas `tabletop`.
- Control de un robot bimanual aloha-agilex de 14 grados de libertad mediante comandos de posición articular absolutos.
- Percepción visual multimodal con tres vistas RGB de 256×256 (cabeza y ambas muñecas).
- Inferencia por bloques de acción de longitud 50, con presupuesto de latencia de 250 ms por bloque.
- Integración con el framework de agentes robóticos OpenRAL mediante manifiesto `rskill.yaml` (comprobación de capacidades, exposición de licencia, registro local).
- Evaluación en el benchmark RoboTwin 2.0 a través de un sidecar SAPIEN fuera de proceso.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general fuera del contrato robótico, audio ni modo de pensamiento.

## Casos de uso

- Evaluación de referencia en RoboTwin 2.0: ejecutar `openral benchmark run --suite robotwin --rskill rskills/smolvla-robotwin` para medir la tasa de éxito de la política en tareas bimanuales con el protocolo oficial (100 episodios por tarea, éxito integrado en el simulador, `episode_length=300`). Es adecuado porque el paquete ya incluye el manifiesto, el contrato de sensores y el sidecar necesario.
- Investigación en políticas VLA de bajo coste computacional: usar el checkpoint de 0,45 B en bf16 como línea base para comparar arquitecturas VLA pequeñas frente a modelos de mayor tamaño en el mismo conjunto de tareas.
- Desarrollo de agentes robóticos con OpenRAL: integrar la habilidad en el registro local del framework para que un agente seleccione acciones `pick`, `place` o `transfer` según el objeto detectado, aprovechando la comprobación de capacidades del manifiesto.
- Simulación de manipulación bimanual en SAPIEN: reproducir escenas `tabletop` con el embodiment aloha-agilex y validar el bucle percepción-acción con bloques de 50 pasos antes de transferir políticas a hardware.
- Pruebas de integración de contratos de observación: verificar que un pipeline externo entrega `observation.images.camera1..3` con forma `(3, 256, 256)` y `observation.state` con forma `(14,)` float32, y que consume correctamente bloques `(50, 14)` float32.
- Análisis de fallos en manipulación: el paquete incluye material de un caso de fallo grabado en una ejecución de OpenRAL, útil para estudiar modos de error de la política en tareas de recogida y colocación.
- Docencia y prototipado en robótica: servir como ejemplo reproducible de empaquetado de una política LeRobot con licencia Apache-2.0, manifiesto declarativo y sidecar de simulación aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de evaluación incluido es una prueba de humo (`eval/robotwin.json`): 5 tareas × 1 episodio con semilla 0 y `max_steps=300`, con resultado de 0/5 tareas resueltas. El propio autor advierte de que no corresponde al protocolo oficial y que debe aumentarse `--n-episodes` hacia 100 para obtener una cifra conforme al protocolo de RoboTwin.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (`min_vram_gb: null` en el manifiesto). Con 0,45 B de parámetros en bf16, el peso de los parámetros ronda 0,9 GB, pero no se declara un requisito de VRAM verificado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de parámetros es compatible con GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: runtime PyTorch a través de LeRobot y del adaptador `smolvla` de OpenRAL; RoboTwin se ejecuta en un sidecar SAPIEN/CuRobo en Python 3.12 con `mplib==0.2.1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 250,0 ms por bloque de 50 acciones (presupuesto declarado en el manifiesto).
- Throughput: no disponible.
- Aprovisionamiento del sidecar: variable de entorno `OPENRAL_ROBOTWIN_AUTO_PROVISION=1`, que instala el fichero de bloqueo `tools/sidecar_requirements/robotwin.lock`, clona RoboTwin en el commit probado y descarga sus activos; también existe una receta manual con `uv`.
- Sincronización del entorno: `just sync --group robotwin --inexact` (comunicación openral-side mediante pyzmq y msgpack).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación se limita a características declaradas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-smolvla-aloha_agilex-robotwin-bf16 | 0,45 B | no disponible | 0/5 en prueba de humo (5 tareas × 1 episodio, semilla 0) | Apache-2.0 | Hugging Face (paquete OpenRAL) |
| lerobot/smolvla_robotwin | 0,45 B (checkpoint subyacente) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | 0,45 B (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

El paquete OpenRAL no es un modelo distinto del checkpoint `lerobot/smolvla_robotwin`: añade el manifiesto, el contrato de sensores y la integración con el framework. No se identifican en la información disponible otros modelos VLA comparables con datos de rendimiento.

## Limitaciones y advertencias

- El paquete no incluye los pesos: requiere descargar `hf://lerobot/smolvla_robotwin` en tiempo de ejecución.
- El campo `inference: false` aparece en los metadatos de la model card; la inferencia se realiza a través de OpenRAL y del sidecar, no como un pipeline estándar de Hugging Face.
- La única evaluación incluida es una prueba de humo con 0/5 tareas resueltas; no hay evidencia publicada de rendimiento conforme al protocolo oficial de RoboTwin (100 episodios por tarea).
- El sidecar RoboTwin exige Python 3.12 y `mplib==0.2.1`, que entra en conflicto con la fijación de ManiSkill del entorno virtual de openral; es necesario aprovisionar un entorno separado.
- El contrato de estado está fijado a 14 dimensiones para coincidir con las estadísticas de normalización de `policy_preprocessor.json`; un sidecar que devuelva otra forma rompería la inferencia.
- El modelo está especializado en el embodiment aloha-agilex y en escenas `tabletop` de RoboTwin; no se documenta generalización a otros robots, escenas u objetos distintos de `block`, `pot`, `cup` y `hammer`.
- El idioma declarado es únicamente inglés (`en`); no se documenta soporte multilingüe.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de una política robótica, el riesgo principal es el fallo de manipulación en el mundo simulado.
- La licencia Apache-2.0 del paquete, del checkpoint `lerobot/smolvla_robotwin` y del dataset `lerobot/robotwin_unified` permite uso comercial; la model card se interrumpe en la sección de licencia, por lo que no se pudo verificar el texto completo.
- No se declara requisito mínimo de VRAM ni GPU recomendada, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-smolvla-aloha_agilex-robotwin-bf16
- Checkpoint subyacente: https://huggingface.co/lerobot/smolvla_robotwin
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/lerobot/robotwin_unified
- Paper de RoboTwin 2.0: https://arxiv.org/abs/2506.18088
- Framework OpenRAL: https://github.com/OpenRAL/openral
- Catalogo de rSkills: https://openral.com/rskills
- Clip de ejemplo (caso de fallo): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/robotwin_smolvla_fail/full.mp4
