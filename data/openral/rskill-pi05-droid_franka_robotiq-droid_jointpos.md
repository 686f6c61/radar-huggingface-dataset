# OpenRAL/rskill-pi05-droid_franka_robotiq-droid_jointpos

## Resumen

rskill-pi05-droid_franka_robotiq-droid_jointpos es un paquete de habilidad (rSkill) publicado por OpenRAL que empaqueta el checkpoint π0.5 de Physical Intelligence en su variante DROID de posición articular (openpi `pi05_droid_jointpos`), concretamente el que Isaac Lab-Arena evalúa en sus tareas de mesa DROID/RoboLab. El modelo resuelve el problema de control robótico de manipulación pick-and-place guiado por lenguaje sobre un brazo Franka Panda con pinza Robotiq 2F-85, a partir de una vista RGB exterior, una vista RGB de muñeca y el estado articular de 8 dimensiones.

Técnicamente es un modelo visión-lenguaje-acción (VLA) construido sobre PaliGemma 3B más un experto de acción con flow matching y 10 pasos de denoising. Genera fragmentos de 15 acciones (7 deltas articulares más una pinza absoluta) que se ejecutan en bucle abierto a 15 Hz antes de la siguiente inferencia. El paquete añade sobre los pesos originales un manifiesto `rskill.yaml` con comprobación de capacidades, alias de ranuras de cámara, la calibración de la pinza DROID y la separación entre canales delta y absolutos.

Su relevancia es doble: por un lado expone un checkpoint de referencia para evaluación en simulación (Isaac Sim 6.x) dentro del ecosistema OpenRAL; por otro, documenta con precisión el contrato de observación-acción que el port de lerobot deja incompleto (postprocesado solo con unnormalize), lo que lo convierte en una pieza útil para reproducir resultados de Arena sin reimplementar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: PaliGemma 3B (visión-lenguaje) + experto de acción con flow matching (10 pasos de denoising) |
| Parametros totales | no disponible (pesos de 7,23 GB en `model.safetensors`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (único dtype declarado; no se documentan otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | permissive-research (uso comercial requiere acuerdo con el proveedor) |
| Formato de pesos | safetensors (`model.safetensors`, 7,23 GB); librería lerobot (`PI05Policy`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5: un backbone PaliGemma de 3B que procesa las dos vistas RGB (redimensionadas con padding a 224 × 224 por lerobot, con la tercera ranura de muñeca derecha rellenada) junto con el prompt de tarea, y un experto de acción entrenado con flow matching que ejecuta 10 pasos de denoising para producir el fragmento de acciones. La salida es un chunk de 15 × 8: siete deltas articulares respecto al estado observado y una componente absoluta de pinza. El checkpoint rellena internamente la acción hasta 32 dimensiones; el adaptador la recorta al contrato de 8.

El entrenamiento parte de DROID 1.0.1 (peso 0,9) más `polaris_droid_cotrain_dataset` 1.0.0 (peso 0,1), con normalización por cuantiles y configuración `pi05_droid_jointpos_polaris` (`Pi0Config(action_horizon=15, pi05=True)`, espacio de acción `DroidActionSpace.JOINT_POSITION`). Los pesos se convierten desde `gs://openpi-assets-simeval/pi05_droid_jointpos`. La innovación práctica del paquete está en el adaptador: openpi entrena las articulaciones 0-6 como deltas (`DeltaActions` con `make_bool_mask(7, -1)`) y su servidor recompone el estado absoluto, pero el port de lerobot solo incluye unnormalize en el postprocesador; OpenRAL añade esa suma de estado tras la inferencia (`pi05.delta_actions`) y la inversión de la pinza DROID (`finger_joint: {scale: -1, offset: 1}`) para pasar de 1 = cerrado a 0 = cerrado / 1 = abierto.

## Capacidades

- Manipulación pick-and-place guiada por lenguaje: acciones `pick`, `place` y `pick_and_place` sobre objetos de mesa (`bowl`, `object`).
- Percepción multimodal con dos vistas RGB simultáneas (exterior y muñeca) más estado propioceptivo de 8 dimensiones.
- Generación de trayectorias articulares en fragmentos de 15 acciones a 15 Hz, con ejecución en bucle abierto (`open_loop_horizon` 15).
- Control continuo de pinza paralela (Robotiq 2F-85) con calibración de sentido DROID.
- Generalización a distintas tareas de pick-and-place de RoboLab dentro del mismo checkpoint (el escenario comprometido es `banana_in_bowl`).
- Seguimiento de instrucciones en inglés.
- No dispone de tool calling, function calling, razonamiento multi-paso genérico ni capacidades de audio o thinking mode.

## Casos de uso

- Evaluación de políticas VLA en simulación: usar el paquete con `openral sim run` sobre Isaac Sim 6.x para reproducir la tarea BananaInBowl (éxito en 788 pasos, 53 s a 15 Hz, semilla 0, bf16 en RTX 5090) y comparar contra otros checkpoints.
- Benchmarking de manipulación de mesa: el checkpoint es el que Isaac Lab-Arena emplea en sus tareas DROID/RoboLab, por lo que sirve como referencia base para medir el impacto de cambios en percepción, calibración o frecuencia de control.
- Prototipado de pipelines de robot learning: integrar el adaptador `pi05.delta_actions` y la calibración de pinza en un pipeline propio de lerobot para validar el contrato de observación-acción antes de entrenar políticas nuevas.
- Automatización de pick-and-place en laboratorio: recoger un objeto de la mesa y depositarlo en un contenedor con instrucción en lenguaje, adecuado para tareas de recogida repetitivas en entornos controlados.
- Investigación en transferencia sim-a-real: el paquete documenta con precisión la base temporal (15 Hz, `sim.dt` 1/120 s × decimation 8) y el sentido de la pinza, lo que facilita portar la política a un Franka real con Robotiq 2F-85.
- Docencia y formación en robótica: escenario autocontenido (una escena, un objeto, un contenedor) con vídeo de referencia y métricas de éxito, útil para prácticas de VLA y evaluación en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es cualitativo y de una sola semilla: éxito en la tarea BananaInBowl en 788 pasos (53 s a 15 Hz) en Isaac Sim 6.1 con bf16 sobre RTX 5090. No se aportan cifras de MMLU, HumanEval, GSM8K ni métricas de éxito agregadas sobre el conjunto de tareas RoboLab.

## Requisitos de hardware

- VRAM mínima declarada: 8,1 GB (bf16).
- Latencia declarada: 400 ms por inferencia; el chunk de 15 acciones se reproduce completo a 15 Hz (1 s de ejecución) antes de la siguiente inferencia.
- GPU recomendadas: RTX 5090 (configuración usada en la grabación de referencia); cualquier GPU con al menos 8,1 GB de VRAM en bf16.
- Cabe en GPU de consumo: sí, con al menos 8,1 GB (por ejemplo, RTX 4090, RTX 5090 o gamas con 12 GB o más).
- Opciones de despliegue: `openral sim run` y `openral deploy sim` sobre backend Isaac Sim 6.x; runtime PyTorch con lerobot (`PI05Policy`, commit `66f1ce6e`); servidor openpi (`docker/run_openpi_server.sh`, configuración `pi05_droid_jointpos_polaris`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VLA de robótica.
- Throughput: no disponible más allá de la latencia de 400 ms por inferencia y el bucle de 15 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-pi05-droid_franka_robotiq-droid_jointpos (este) | VLA π0.5, DROID joint-position | no disponible (7,23 GB safetensors) | no disponible | permissive-research (comercial con acuerdo) | Hugging Face, vía OpenRAL |
| DAVIAN-Robotics/pi05_droid_jointpos | VLA π0.5, DROID joint-position (pesos upstream) | no disponible (7,23 GB safetensors) | no disponible | no disponible en la información | Hugging Face |
| openpi `pi05_droid_jointpos` (gs://openpi-assets-simeval) | VLA π0.5, checkpoint original | no disponible | no disponible | no disponible en la información | Google Cloud Storage (openpi) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros VLA de la misma categoría (por ejemplo, π0 o RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Licencia `permissive-research`: el uso comercial requiere un acuerdo con el proveedor de los pesos (Physical Intelligence); no es una licencia de código abierto estándar.
- Modelo entrenado y evaluado únicamente en simulación (Isaac Sim) sobre Franka Panda + Robotiq 2F-85; no se documenta validación en robot real.
- Solo soporta inglés como idioma de instrucción.
- Ejecución en bucle abierto de 15 pasos: no hay corrección dentro del chunk, lo que limita la robustez ante perturbaciones o errores de calibración.
- El port de lerobot no incluye la reconstrucción de acciones absolutas ni la inversión de la pinza; sin el adaptador de OpenRAL el modelo produce comandos incorrectos.
- Sensibilidad a la calibración de la pinza y a la base temporal (15 Hz); un desajuste en `finger_joint` o en la frecuencia altera el comportamiento.
- Escenario comprometido limitado a `tabletop` con objetos `bowl` y `object`; la generalización a otras escenas no está cuantificada.
- Riesgo de alucinación de instrucciones o de acciones no válidas ante prompts fuera de distribución; no se documentan sesgos específicos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo de 0,0 GB (los pesos reales residen en el repositorio upstream enlazado).

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-pi05-droid_franka_robotiq-droid_jointpos
- Pesos upstream: https://huggingface.co/DAVIAN-Robotics/pi05_droid_jointpos
- Paper π0.5: https://arxiv.org/abs/2504.16054
- Isaac Lab-Arena: https://github.com/isaac-sim/IsaacLab-Arena
