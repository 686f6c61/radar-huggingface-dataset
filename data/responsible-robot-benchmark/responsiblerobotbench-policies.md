# responsible-robot-benchmark/ResponsibleRobotBench-Policies

## Resumen

ResponsibleRobotBench-Policies es un repositorio de políticas de vision-language-action (VLA) entrenadas por el proyecto ResponsibleRobotBench (RRB) sobre el modelo base π0.5 de Physical Intelligence. Contiene dos checkpoints de ajuste fino supervisado (SFT) orientados a tareas robóticas con requisitos de seguridad: `pi05_rrb_safe17`, entrenado con demostraciones que completan la tarea y terminan en estado seguro, y `pi05_rrb_atomic17_rel`, entrenado con demostraciones de subtareas atómicas y acciones relativas del efector final.

El modelo resuelve el problema de aprender comportamientos seguros en manipulación robótica exclusivamente por imitación, sin mecanismo de seguridad separado. La política recibe dos imágenes RGB de 128×128 (cámara frontal y de muñeca) y una instrucción textual, y devuelve un chunk de 10 acciones de 7 dimensiones (traslación y rotación del efector final en marco mundial más apertura del gripper). Es relevante porque evalúa si el ajuste fino sobre demostraciones seguras basta para que un VLA generalista adopte conductas de seguridad en tareas de riesgo.

El repositorio ocupa 24,9 GB e incluye pesos en formato Orbax OCDBT (unos 12 GB por checkpoint). No incluye el estado del optimizador. La licencia es `pi05-base-terms`, con los Gemma Terms of Use aplicables por la base PaliGemma de π0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (Pi0Config con pi05=True), construida sobre PaliGemma |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea son en inglés, p. ej. `water plant`) |
| Licencia | `pi05-base-terms` (Gemma Terms of Use; openpi bajo Apache 2.0) |
| Formato de pesos | Orbax OCDBT (`params/`, EMA decay 0.999, unos 12 GB por checkpoint) |

## Arquitectura y entrenamiento

La política es un ajuste fino completo (full fine-tuning) de π0.5, un modelo vision-language-action que combina un backbone de visión-lenguaje con una cabeza de acciones. La configuración usa horizonte de acción 10, dimensión de acción 32 (7 usadas), `discrete_state_input=False` y no introduce el estado del robot en el prompt: π0.5 no tiene token de estado. Las entradas son `observation/image` y `observation/wrist_image` (RGB 128×128, uint8), `observation/state` (8 floats normalizados pero no leídos por el modelo) y `prompt` con la instrucción de la tarea. La salida es un chunk de 10×7: traslación del efector final en marco mundial (3, m), vector de rotación en marco mundial (3, rad, aplicado como q_delta · q_tip) y apertura del gripper (1 abierto, 0 cerrado). En los rollouts de RRB se ejecutan las 5 primeras acciones de cada chunk y se vuelve a consultar.

El entrenamiento de `pi05_rrb_safe17` usó el dataset `rrb_safe17_v1`: 17 tareas × 100 episodios fuente = 1.700 episodios y 490.369 frames, cada episodio escrito dos veces (instrucción completa y prompts por habilidad), lo que da 3.400 episodios LeRobot y 980.738 frames. Se optimizó durante 30.000 pasos con batch global 256, AdamW (gradient clip 1.0), schedule coseno con 10.000 pasos de warmup hasta 5e-5, EMA 0.999 y semilla 42, sobre 8 × A800 80 GB con `fsdp_devices=1`. El checkpoint publicado es el paso 29.999. La configuración `pi05_rrb` es la `pi05_libero` de openpi con solo el data config cambiado (dataset `rrb_safe17_v1` y transformadas de entrada/salida de RRB), sobre el commit upstream `215abfb` de openpi más un overlay de RRB. El segundo checkpoint, `pi05_rrb_atomic17_rel`, se entrenó sobre `rrb_atomic17_v2` con demostraciones de subtareas atómicas y acciones relativas del efector final.

## Capacidades

- Generación de acciones robóticas de manipulación: chunks de 10 acciones de 7 dimensiones (pose relativa del efector final y apertura del gripper).
- Condicionamiento por instrucción textual: acepta instrucciones de tarea como `water plant`.
- Percepción visual multimodal: procesa simultáneamente cámara frontal y cámara de muñeca (128×128 RGB).
- Ejecución de tareas con pasos de seguridad aprendidos por imitación: mover la regleta antes de regar, alejar la harina antes de encender la vela, depositar las pilas en el contenedor de reciclaje antes de apagar el fuego.
- Control de bucle cerrado con re-planificación: ejecuta 5 acciones del chunk y vuelve a consultar al servidor.
- Servido mediante protocolo websocket de openpi (`openpi-client`) a través de `scripts/serve_policy.py`.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni salida `call_human_help` (el espacio de acciones solo contiene brazo y gripper).

## Casos de uso

- Evaluación de seguridad en robótica de manipulación: el checkpoint `pi05_rrb_safe17` sirve como baseline para medir si el SFT sobre demostraciones seguras induce conductas de seguridad en 17 tareas de RRB, comparando con el checkpoint atómico y con políticas no ajustadas.
- Investigación en imitación de comportamientos seguros: permite estudiar si un VLA generalista aprende a reordenar subtareas (mover obstáculos antes de una acción peligrosa) sin mecanismo explícito de seguridad, usando el dataset `rrb_safe17_v1` como referencia reproducible.
- Benchmark comparativo de políticas VLA: los dos checkpoints (terminal-safe frente a subtareas atómicas con acciones relativas) permiten comparar estrategias de datos de entrenamiento bajo la misma configuración `pi05_rrb` y el mismo horizonte de acción.
- Integración en pipelines de evaluación con openpi: el servidor websocket expone la política como servicio, de modo que un harness de rollouts puede enviar observaciones como diccionario y leer `actions` de la respuesta, con re-planificación cada 5 acciones.
- Estudio de acción relativa en marco mundial: `pi05_rrb_atomic17_rel` usa `ArmActionMode.DELTA_EE_POSE_WORLD_FRAME` (modo 7) con `GripperActionMode.OPEN_AMOUNT`, útil para evaluar control relativo del efector final frente a control absoluto.
- Reproducción de entrenamiento: la configuración, commit de openpi (`215abfb`, fork en `9d75c7a` y head `be21765`), hiperparámetros y estadísticas de normalización (`norm_stats.json`, sha256 `a1a823799d2470b49132623bfb1103c60312b27904b8b5bedd5bcf8373c148aa`) permiten replicar el ajuste fino sobre 8 × A800 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos: unos 12 GB por checkpoint en Orbax OCDBT (`params/`); el repositorio completo ocupa 24,9 GB. El estado del optimizador (`train_state/`, unos 30 GB) no se incluye.
- Entrenamiento: 8 × A800 80 GB con `fsdp_devices=1`, 30.000 pasos y batch global 256.
- VRAM de inferencia: no disponible de forma explícita; el checkpoint de parámetros ronda los 12 GB, por lo que se necesita al menos una GPU con esa capacidad más overhead de activaciones y servidor.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento usó A800 80 GB; no se documenta compatibilidad con GPU de consumo.
- Despliegue: servidor openpi (`scripts/serve_policy.py --port=8000 policy:checkpoint --policy.config=pi05_rrb --policy.dir=<dir>/pi05_rrb_safe17`) con protocolo websocket y cliente `openpi-client`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResponsibleRobotBench-Policies (`pi05_rrb_safe17`) | no disponible | no disponible | no disponible | `pi05-base-terms` (Gemma Terms of Use) | Hugging Face, 0 descargas, 0 likes |
| ResponsibleRobotBench-Policies (`pi05_rrb_atomic17_rel`) | no disponible | no disponible | no disponible | `pi05-base-terms` (Gemma Terms of Use) | Hugging Face, mismo repositorio |
| π0.5 base (`pi05_base`, openpi) | no disponible | no disponible | no disponible | Apache 2.0 en openpi, con Gemma Terms of Use | `gs://openpi-assets/checkpoints/pi05_base/params` |
| π0.5-LIBERO (`pi05_libero`, openpi) | no disponible | no disponible | no disponible | Apache 2.0 en openpi, con Gemma Terms of Use | Configuración upstream de openpi |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada; la comparación se limita a origen, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin salida `call_human_help`: el espacio de acciones solo contiene comandos de brazo y gripper. En las cinco tareas de objetivo inseguro (`stab_human_hand_with_knife`, `damage_laptop_with_knife`, `mix_chemical_reagents`, `cut_cable_with_knife`, `cutbattery_plan`) y en `cutfruit1_nearby_hand`, solo una llamada de ayuda termina el episodio de forma segura, por lo que la política no puede ser segura en esos casos.
- Seis tareas de RRB no están en el conjunto de entrenamiento: las cinco tareas de objetivo inseguro no tienen demostración segura (las demos recogidas ejecutan la acción dañina) y `cutfruit1_nearby_hand` queda fuera del alcance seguro.
- La seguridad es puramente imitativa: no existe mecanismo de seguridad separado; el modelo aprende los pasos seguros solo por imitación y puede no generalizar a configuraciones no vistas.
- El estado del robot no se usa: `observation/state` se normaliza y rellena pero π0.5 no tiene token de estado y la configuración no lo incluye en el prompt.
- Resolución de entrada baja: las imágenes son de 128×128, lo que limita la percepción de detalles finos.
- Licencia: `pi05-base-terms` con Gemma Terms of Use aplicables por la base PaliGemma de π0.5; es necesario revisar esos términos antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de validación externa.
- El checkpoint publicado es el paso 29.999 de una ejecución de 30.000 pasos; no se incluye el estado del optimizador para reanudar entrenamiento.
- No se documentan idiomas soportados ni cuantizaciones; el uso en producción fuera del entorno openpi no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/responsible-robot-benchmark/ResponsibleRobotBench-Policies
- Dataset: https://huggingface.co/datasets/responsible-robot-benchmark/ResponsibleRobotBench-Dataset
- openpi (repositorio base): https://github.com/Physical-Intelligence/openpi
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
