# OpenRAL/rskill-xvla-franka_panda-libero_spatial-bf16

## Resumen

rskill-xvla-franka_panda-libero_spatial-bf16 es un paquete rSkill de OpenRAL que empaqueta un modelo Vision-Language-Action (VLA) de la familia xVLA del ecosistema LeRobot, afinado sobre el benchmark LIBERO-Spatial para manipulación robótica con un brazo Franka Panda. El modelo recibe observaciones multimodales (dos cámaras RGB de 224x224 y un estado de efector final de 8 dimensiones) y produce acciones de espacio de tarea de 7 dimensiones (delta del efector final en 6D más apertura de pinza).

El paquete declara pesos Apache-2.0 y permite uso comercial, pero el propio autor indica que el checkpoint no ha sido verificado localmente: las dimensiones de estado, los nombres de cámara y las estadísticas de normalización están pendientes de inspección, y no hay resultados de evaluación reproducidos (`eval/libero.json::status: pending`). La única evidencia de funcionamiento es una ejecución registrada en MuJoCo sobre la tarea 0 de LIBERO-Spatial (recoger el cuenco negro entre el plato y el ramekin y colocarlo en el plato), con éxito en 76 pasos a fp32 sobre una RTX 5090.

Es relevante ahora porque los VLA de manipulación están pasando de prototipos de investigación a componentes empaquetados con manifiestos, contratos de sensores y presupuestos de latencia, lo que facilita su integración en pipelines de robótica, aunque este paquete concreto debe tratarse como material en estado temprano y no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) de la familia xVLA; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (segun el nombre del paquete); el manifiesto declara `quantization.dtype: fp32` |
| Idiomas soportados | ingles (etiqueta `en`) |
| Licencia | Apache-2.0 (pesos y paquete); uso comercial permitido |
| Formato de pesos | pesos PyTorch del repositorio `lerobot/xvla-libero` (no se especifica safetensors ni GGUF) |

Datos adicionales del manifiesto:

| Campo | Valor |
|---|---|
| Runtime | pytorch |
| `chunk_size` | 16 |
| `latency_budget.per_chunk_ms` | 200 ms (marcador conservador, pendiente de perfilado local) |
| `min_vram_gb` | null (no disponible) |
| Rol | s1 |
| Embodiment | franka_panda |
| Benchmark | LIBERO (LIBERO-Spatial) |
| Estado de evaluacion | pending |

## Arquitectura y entrenamiento

El modelo pertenece a la familia xVLA del ecosistema LeRobot y se presenta como un fine-tune oficial de LIBERO del equipo de LeRobot, construido sobre el modelo base `lerobot/xvla-base`. La model card no describe la arquitectura interna (número de capas, dimensión de atención, mecanismo de fusión visión-lenguaje-acción ni si emplea transformer estándar o alguna variante), y el paper asociado figura como TBD. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otro método de ajuste.

El contrato de interfaz declarado en el manifiesto es el compartido por los rSkills hermanos de LIBERO: estado de espacio de tarea `libero_eef8d` de 8 dimensiones, dos cámaras RGB de 224x224 mapeadas como `camera1 → image` y `camera2 → image2` con un giro de 180 grados, y acción `delta_ee_6d_plus_gripper` de 7 dimensiones. Un detalle técnico destacable es que el adaptador de xVLA rellena en proceso una tercera ranura de tensor cero de 224x224 (`empty_camera_0`), que no corresponde a ningún sensor físico; esto implica que otros brazos de 7 grados de libertad necesitan un adaptador para encajar en el contrato del modelo.

## Capacidades

- Manipulación robótica de espacio de tarea: genera secuencias de acciones de 7 dimensiones (delta del efector final en 6D más pinza) en chunks de 16 pasos.
- Condicionamiento multimodal: consume dos flujos de imagen RGB de 224x224 y un vector de estado propioceptivo de 8 dimensiones.
- Ejecución de tareas de manipulación del benchmark LIBERO-Spatial, como recoger un objeto entre dos recipientes y colocarlo en un plato.
- Integración con el ecosistema LeRobot mediante la librería `lerobot` y con el loader `openral_rskill` (clase `rSkill`).
- Ejecución en simulación MuJoCo con backend de renderizado `MUJOCO_GL`.
- Soporte multilingüe: solo inglés según la etiqueta de idioma; no se documentan capacidades de lenguaje natural más allá de la comprensión de instrucciones de tarea.
- Tool calling, agentes multi-paso, modo de razonamiento, visión general, audio: no disponibles o no aplicables a este tipo de modelo.

## Casos de uso

- Evaluación de manipulación en simulación LIBERO: ejecutar el paquete con `just sim-xvla-libero` para reproducir tareas de LIBERO-Spatial en MuJoCo y comparar el comportamiento del checkpoint frente a otros rSkills de LIBERO (smolvla-libero, pi05-libero-int8).
- Investigación en VLA y transferencia de políticas: usar el checkpoint como línea base afinada en LIBERO-Spatial para estudiar generalización entre tareas de manipulación o para comparar familias de VLA dentro del mismo contrato de sensores y acciones.
- Prototipado de pipelines de robótica con LeRobot: integrar el modelo en un bucle de control que alimente dos cámaras de 224x224 y estado del efector final, y valide el chunk de 16 acciones contra el presupuesto de latencia de 200 ms por chunk.
- Desarrollo de adaptadores de embodiment: emplear el contrato `libero_eef8d` y `delta_ee_6d_plus_gripper` como referencia para construir adaptadores que permitan usar el modelo con otros brazos de 7 grados de libertad distintos del Franka Panda.
- Validación de infraestructura de despliegue: probar el loader `rSkill.from_yaml` y el manifiesto `openral_core.RSkillManifest` en pipelines de CI para verificar el cableado antes de ejecuciones completas con GPU y MuJoCo.
- Benchmarking interno de latencia y VRAM: perfilado local del checkpoint en fp32 y bf16 para sustituir el presupuesto conservador de 200 ms por chunk y el `min_vram_gb` nulo del manifiesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que `eval/libero.json::status` está en estado `pending`, sin números reproducidos localmente ni paper citable, y pide no rellenar cifras sin una ejecución verificada o una cita precisa. La única evidencia cualitativa es una ejecución registrada en MuJoCo sobre la tarea 0 de LIBERO-Spatial (semilla 0, fp32, RTX 5090) con éxito en 76 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el manifiesto declara `min_vram_gb: null` y el número de parámetros no se publica, por lo que no puede estimarse con rigor.
- GPU recomendadas: la única GPU documentada en una ejecución real es una RTX 5090 en fp32 para la simulación LIBERO en MuJoCo.
- Cabida en GPU de consumo: no confirmada para modelos inferiores; la ejecución de referencia usa una RTX 5090.
- Opciones de despliegue: runtime PyTorch con la librería `lerobot` y el loader `openral_rskill`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA de robótica).
- Latencia y throughput: presupuesto declarado de 200 ms por chunk de 16 acciones, marcado como conservador y pendiente de perfilado local; no hay mediciones de throughput publicadas.
- Requisitos de entorno: GPU y variable `MUJOCO_GL` para la ejecución completa en simulación.

## Comparativa con modelos similares

| Modelo | Familia | Benchmark | Licencia | Estado de verificación |
|---|---|---|---|---|
| rskill-xvla-franka_panda-libero_spatial-bf16 | xVLA (LeRobot) | LIBERO-Spatial | Apache-2.0 (comercial permitido) | Pendiente (`eval/libero.json::status: pending`) |
| rskills/smolvla-libero | SmolVLA | LIBERO | no disponible en la información | Verificado localmente (gold-standard según la model card) |
| rskills/pi05-libero-int8 | π0.5 | LIBERO | No comercial | Fine-tune LIBERO en int8 |

Los tres comparten el contrato de sensores y acciones de LIBERO descrito en la model card (estado `libero_eef8d`, dos cámaras con giro de 180 grados y acción `delta_ee_6d_plus_gripper`). No se dispone de parámetros, contexto ni métricas comparativas de ninguno de los tres en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint no verificado localmente: dimensiones de estado, nombres de cámara y estadísticas de normalización están pendientes de inspección según el propio autor; no debe asumirse que el contrato declarado funcione sin validación.
- Evaluación pendiente: no hay números de éxito reproducidos ni paper citable; la única evidencia es una ejecución registrada en una tarea concreta de LIBERO-Spatial.
- Paper base TBD: la arquitectura y el entrenamiento del modelo xVLA no están documentados en la información disponible.
- Presupuesto de latencia provisional: los 200 ms por chunk son un marcador conservador, no una medición; en producción debe perfilarse.
- VRAM desconocida: `min_vram_gb` es nulo y no se publica el número de parámetros, lo que impide planificar despliegues con garantías.
- Dependencia de simulación: la evidencia disponible es en MuJoCo/LIBERO; no hay validación en robot físico.
- Restricción de embodiment: pensado para Franka Panda en simulación LIBERO; otros brazos de 7 grados de libertad requieren adaptador, y la tercera ranura de cámara (`empty_camera_0`) es un tensor cero sin sensor físico.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Licencia: Apache-2.0 con uso comercial permitido tanto para el paquete como para los pesos, según el manifiesto y el repositorio upstream; conviene verificar la licencia del modelo base `lerobot/xvla-base` antes de un despliegue comercial.
- Riesgo de alucinación y sesgos: no hay información específica para este modelo; en un VLA el riesgo se traduce en acciones incorrectas o inseguras, por lo que se recomienda supervisión y límites de seguridad en cualquier uso físico.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/OpenRAL/rskill-xvla-franka_panda-libero_spatial-bf16
- Repositorio upstream de pesos: https://huggingface.co/lerobot/xvla-libero
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Benchmark LIBERO: https://libero-project.github.io/
- Referencias internas citadas en la model card (no enlazadas): `rskills/smolvla-libero/README.md`, `rskills/pi05-libero-int8/README.md`, `docs/reference/vla_compatibility.md` §3.1, `eval/libero.json`
- Paper: TBD (no disponible)
