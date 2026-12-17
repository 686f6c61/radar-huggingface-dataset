# OpenRAL/rskill-smolvla-franka_panda-vlabench-bf16

## Resumen

rskill-smolvla-franka_panda-vlabench-bf16 es un paquete de integración publicado por OpenRAL que envuelve el checkpoint `lerobot/smolvla_vlabench`, un modelo de visión-lenguaje-acción (VLA) de la familia SmolVLA (~0,5 B de parámetros) afinado sobre el conjunto de datos VLABench (97 tareas) para el robot Franka Panda de 7 grados de libertad. El modelo base es `lerobot/smolvla_base` (arXiv:2506.01844) y el paquete se ejecuta en proceso sobre lerobot 0.6.0 en precisión bf16, con un requisito mínimo declarado de 2 GB de VRAM.

El propósito explícito de esta publicación no es ofrecer una política competente para el benchmark, sino validar el backend de VLABench de OpenRAL: el autor declara que el modelo obtiene 0/3 en seis tareas primitivas diversas, idéntico al resultado de la referencia `lerobot-eval` de lerobot, lo que confirma que el cableado de estado (7-D), acción (pose absoluta del efector final) y cámaras (`camera1/2/3`) es fiel y que el 0 % corresponde a la política, no a la integración.

Es relevante ahora porque sirve como línea base reproducible para ejercitar el backend de simulación MuJoCo/VLABench y como punto de partida para convertir políticas superiores (como `pi0-fast-ft`, con 51,2 % de media primitiva) al formato nativo de lerobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de la familia SmolVLA; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | ~0,5 B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (checkpoint publicado en bf16) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos nativos de lerobot (libreria `lerobot`); no se indica safetensors ni GGUF |
| Embodiment | franka_panda (7-DOF) |
| Entrada de observacion | 3 vistas RGB (`camera1/2/3`, >=224x224, redimensionadas a 256) + estado propioceptivo 7-D `[pos_robot(3), euler_xyz(3), gripper(1)]` |
| Salida de accion | Pose absoluta 7-D del efector final -> IK (`delta_ee_6d_plus_gripper` es nominal) |
| Runtime | PyTorch, en proceso sobre lerobot 0.6.0 |
| VRAM minima declarada | 2,0 GB |
| Latencia declarada | 100 ms |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SmolVLA, un modelo de visión-lenguaje-acción de aproximadamente 0,5 B de parámetros descrito en arXiv:2506.01844. La información proporcionada no detalla la arquitectura interna (composición del codificador visual, del modelo de lenguaje ni del cabezal de acción), por lo que no se puede confirmar si emplea atención completa, atención lineal u otra variante.

El entrenamiento parte de `lerobot/smolvla_base` y se afina sobre `lerobot/vlabench_unified`, el conjunto unificado de VLABench con 97 tareas. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El paquete de OpenRAL no añade pesos: solo empaqueta el checkpoint `lerobot/smolvla_vlabench` con la configuración de integración (contrato de observación, manifiesto de embodiment y backend de simulación).

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales y estado propioceptivo: produce poses absolutas 7-D del efector final para el Franka Panda.
- Control de robot de 7 grados de libertad con pinza, orientado a tareas de manipulación de VLABench (selección de frutas, bebidas, juguetes, libros; añadir condimento; insertar flores).
- Procesamiento multimodal: tres vistas RGB simultáneas (`camera1/2/3`) más estado 7-D.
- Ejecución en proceso sobre lerobot 0.6.0 con precisión bf16.
- Integración con el backend de simulación VLABench en MuJoCo mediante el comando `openral benchmark scene`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés declarado.

## Casos de uso

- Validación de integración del backend VLABench: ejecutar `openral benchmark scene` con el escenario `vlabench_select_fruit.yaml` para comprobar que el contrato de observación (estado 7-D, tres cámaras) y la conversión de acciones a IK funcionan de extremo a extremo, usando el 0 % conocido como referencia de que el fallo es de la política y no del cableado.
- Pruebas de regresión de infraestructura de simulación: servir como línea base fija contra la que comparar futuras políticas convertidas a lerobot, ya que su resultado (0/3 en seis primitivas) está documentado y es reproducible.
- Desarrollo de pipelines de evaluación reproducibles: el paquete incluye el plan de instalación automática de dependencias Python (`ensure_backend_deps`) y la receta de descarga del bundle de assets CC-BY de ~12 GB, lo que permite montar un entorno de evaluación VLABench desde cero.
- Punto de partida para fine-tuning: al estar en formato lerobot nativo con bf16 y caber en 8 GB, puede usarse como inicialización para afinar sobre tareas concretas de manipulación con datos propios.
- Investigación en conversión de políticas: sirve como referencia de formato de manifiesto (embodiment, sensores, acción) para convertir políticas de otros frameworks (por ejemplo openpi/JAX) al formato lerobot `PI0FAST`.
- Docencia y demostración de VLA en robótica: permite ilustrar el ciclo observación-acción en MuJoCo con un modelo de ~0,5 B ejecutable en una GPU de consumo, incluida la grabación de episodios de fallo como material didáctico.

## Benchmarks y rendimiento

| Benchmark / tarea | Resultado | Notas |
|---|---|---|
| VLABench primitivas (6 tareas: `select_fruit`, `select_drink`, `select_toy`, `select_book`, `add_condiment`, `insert_flower`) | 0/3 | Comprobación manual informal; sin artefacto `eval/` automatizado; idéntico a la referencia `lerobot-eval` |
| VLABench `select_fruit` (seed 0, MuJoCo, bf16, RTX 5090) | Fallo | Se agotó el presupuesto de 500 pasos sin seleccionar fruta |
| Referencia externa: `VLABench/pi0-fast-ft-primitive-10task-deltachunk` | 51,2 % media primitiva | Política openpi/JAX, requiere conversión a lerobot `PI0FAST` (+int8 para 8 GB) |
| Suite compuesta / largo horizonte de VLABench | <50 % | No resuelta por ninguna política conocida según el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM mínima declarada: 2,0 GB en bf16; el autor indica que cabe en 8 GB.
- Latencia declarada: 100 ms.
- GPU de referencia usada en la grabación del episodio: RTX 5090 (bf16).
- Cabe en GPU de consumo: sí, según el requisito de 2 GB mínimo y 8 GB holgados; no se especifican modelos concretos adicionales.
- Opciones de despliegue: ejecución en proceso sobre lerobot 0.6.0 (PyTorch, bf16) mediante el comando `openral benchmark scene`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el pipeline es `robotics`, no generación de texto).
- Entorno de simulación: MuJoCo con `MUJOCO_GL=egl`; requiere el bundle de assets CC-BY de ~12 GB descargado manualmente mediante `scripts/download_assets.py`.
- Dependencias: clonación de `OpenMOSS/VLABench`, instalación con `uv pip install --no-deps -e`, dependencias de simulación para numpy 2 y un stub `rrt_algorithms`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento VLABench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-smolvla-franka_panda-vlabench-bf16 (este) | ~0,5 B | no disponible | 0/3 en 6 primitivas (0 %) | Apache-2.0 | Hugging Face, formato lerobot |
| `lerobot/smolvla_vlabench` (checkpoint envuelto) | ~0,5 B | no disponible | 0 % (referencia `lerobot-eval`) | Apache-2.0 | Hugging Face, lerobot |
| `VLABench/pi0-fast-ft-primitive-10task-deltachunk` | no disponible | no disponible | 51,2 % media primitiva | no disponible en la informacion | openpi/JAX, requiere conversión a lerobot `PI0FAST` |
| `lerobot/smolvla_base` (base sin afinar) | ~0,5 B | no disponible | no disponible | no disponible en la informacion | Hugging Face, lerobot |

## Limitaciones y advertencias

- Estado declarado por el autor: línea base de integración, no una política que apruebe; 0/3 en seis tareas primitivas y fallo en `select_fruit` con seed 0 tras 500 pasos.
- El resultado 0/3 procede de una comprobación manual informal y no está respaldado por un artefacto de evaluación automatizado.
- Riesgo de alucinación en el sentido de acciones incorrectas o no efectivas: el modelo no selecciona objetos ni completa tareas de manipulación en el benchmark.
- Restricción de embodiment: solo soporta `franka_panda`; el manifiesto exige intersección de `embodiment_tags` con el robot.
- Contrato de observación estricto: requiere tres vistas RGB >=224x224 y estado 7-D con el orden `[pos_robot(3), euler_xyz(3), gripper(1)]`; desviaciones pueden invalidar la inferencia.
- La etiqueta de acción `delta_ee_6d_plus_gripper` es nominal; la acción real es pose absoluta del efector final convertida mediante IK.
- Dependencia de un bundle de assets CC-BY de ~12 GB con descarga manual desde Google Drive; el backend falla si no está presente.
- Licencia Apache-2.0 tanto para el empaquetado como para el checkpoint envuelto, lo que permite uso comercial del software; no se detallan restricciones adicionales sobre los datos de entrenamiento.
- Idioma declarado únicamente inglés; no hay información sobre sesgos conocidos.
- La suite compuesta y de largo horizonte de VLABench no está resuelta por ninguna política conocida (<50 %), lo que limita las expectativas de este modelo en esos escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-smolvla-franka_panda-vlabench-bf16
- Checkpoint envuelto: https://huggingface.co/lerobot/smolvla_vlabench
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de afinado: https://huggingface.co/datasets/lerobot/vlabench_unified
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio VLABench: https://github.com/OpenMOSS/VLABench
- Backend OpenRAL (ruta citada en la model card): `python/sim/src/openral_sim/backends/vlabench.py`
