# SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristtrue_smolvla_b32

## Resumen
Este repositorio contiene una política de visión-lenguaje-acción (VLA) compacta, SmolVLA, ajustada por el usuario SFAgen sobre el modelo base `lerobot/smolvla_base` para la tarea concreta de apilar dos cuencos medianos ("robotwin_stack_bowls"). El modelo transforma observaciones multimodales (estado articular de 6 dimensiones y tres cámaras RGB de 256x256 píxeles) en un vector de acción continuo de 14 dimensiones, con 450.046.176 parámetros entrenables y un peso total en el Hub de 0,9 GB.

Es relevante ahora porque SmolVLA (arXiv:2506.01844) demuestra que un modelo VLA de escala reducida puede ejecutarse en hardware de consumo, lo que abre la puerta a la imitación robótica end-to-end fuera de clústeres de entrenamiento. Esta instancia concreta es un ejemplo reproducible del flujo completo de LeRobot: grabación de dataset, ajuste fino supervisado y despliegue mediante `lerobot-rollout`, con licencia Apache 2.0 y formato safetensors.

No obstante, se trata de una política muy especializada en una única tarea de manipulación bimanual sobre un brazo robótico, no de un modelo conversacional ni multiusos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, encoder de visión-lenguaje + módulo de acción, ver arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (política de control robótico; entrada fija por observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural como tal) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.6.2 |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | arm (brazo robótico) |
| Camaras de entrada | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada de estado | observation.state, forma (6,) |
| Salida | action, forma (14,) |

## Arquitectura y entrenamiento
SmolVLA es un modelo de visión-lenguaje-acción (VLA) que combina una columna de visión-lenguaje con un módulo de predicción de acciones, siguiendo la arquitectura descrita en el paper arXiv:2506.01844. El diseño busca reducir el coste computacional respecto a VLA de mayor tamaño, manteniendo capacidad de generalización. Según la model card, el modelo puede desplegarse en hardware de consumo.

Este repositorio es un ajuste fino de `lerobot/smolvla_base` sobre el dataset `SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristtrue`, compuesto por 49 episodios, 18.862 fotogramas a 30 FPS y la tarea "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it." Configuración de entrenamiento: 20.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4, semilla 1000, LeRobot 0.6.2. No se documenta si hubo RLHF, DPO ni detalles del resto del corpus de preentrenamiento del modelo base.

## Capacidades
- Predicción de acciones motoras continuas (vector de 14 dimensiones) a partir de estado articular y tres cámaras RGB.
- Manipulación robótica bimanual de un brazo: la tarea entrenada es apilar un cuenco mediano sobre otro.
- Fusión de información multimodal: tres vistas sincronizadas (cam_high, cam_left_wrist, cam_right_wrist) de 256x256 píxeles.
- Control de bucle cerrado orientado a imitación conductual (behavior cloning) a 30 FPS según la tasa del dataset.
- Ejecución reproducible mediante la CLI `lerobot-rollout` con estrategia `base`.
- No se documentan capacidades de tool calling, agentes, conversación, razonamiento en lenguaje natural ni multilingüismo.

## Casos de uso
- Apilado de cuencos en laboratorio de robótica: la política reproduce la tarea entrenada cuando ve un cuenco mediano y otro sobre el que asentarlo, usando las tres cámaras para estimar pose relativa.
- Banco de pruebas de imitación conductual: sirve para medir el rendimiento de una política SmolVLA ajustada con un dataset pequeño (49 episodios), útil para validar el pipeline LeRobot antes de escalar a tareas mayores.
- Evaluación de estrategias de rollout con `--strategy.type=base`: el operador puede ejecutar la política durante un tiempo fijo (`--duration`) para medir tasa de éxito sin grabar episodios.
- Referencia para ajuste fino: los hiperparámetros documentados (batch 32, lr 1e-4, 20.000 pasos) sirven como plantilla base para entrenar políticas en tareas análogas sobre `lerobot/smolvla_base`.
- Simulación de tareas "stack objects" en RoboTwin: la política está entrenada sobre datos de RoboTwin, por lo que es un candidato directo para repetición en el simulador antes de transferir a hardware real.
- Análisis comparativo de datasets pequeños: con 49 episodios sirve para estudiar cuántos episodios hacen falta para reproducir una tarea simple con SmolVLA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye explícitamente el aviso "No evaluation results have been provided for this policy yet.", y no se ha aportado ninguna tabla con tasas de éxito (trials/successes) ni métricas de simulación o robot real.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Por tamaño del checkpoint (~0,9 GB en safetensors, ~450 M parámetros) es razonable esperar un consumo bajo, pero el dato no está documentado.
- GPU recomendadas: no disponible. La model card solo indica capacidad de desplegarse en hardware de consumo sin listar modelos concretos.
- Compatibilidad con GPU de consumo: indicada de forma genérica (consumer-grade hardware), sin modelos nombrados.
- Opciones de despliegue: LeRobot (`lerobot-rollout` y `lerobot-train`, versión 0.6.2). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La tasa del dataset es 30 FPS, pero no se especifica throughput real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_stack_bowls_...smolvla_b32 | ~450 M | Política VLA para apilar cuencos (brazo) | 3 cámaras 256x256 + estado (6,) -> acción (14,) | Apache 2.0 | HF Hub, LeRobot |
| lerobot/smolvla_base | no disponible | Política VLA base (fine-tune previo) | no disponible | no disponible | HF Hub |
| Otros VLA de gran escala (p. ej. OpenVLA) | no disponible | Manipulación robótica | no disponible | no disponible | no disponible |

Los datos de OpenVLA y de otras políticas comparables no se han aportado en la información consultada, por lo que no es posible una comparación cuantitativa fiable.

## Limitaciones y advertencias
- Altísima especialización: entrenada exclusivamente en la tarea "apilar cuencos medianos"; fuera de ese contexto (otros objetos, otra disposición) no hay garantía de comportamiento.
- Dataset muy reducido (49 episodios, 18.862 fotogramas): el riesgo de sobreajuste y de baja generalización es alto.
- Ausencia total de evaluación publicada: no existe tasa de éxito medida, ni en simulación ni en robot real.
- Dependencia hardware: requiere un brazo robótico con configuración (puerto, cámaras con nombres cam_high / cam_left_wrist / cam_right_wrist) que coincida exactamente con la esperada; los nombres de cámara deben coincidir con las claves de observación.
- Licencia Apache 2.0, permisiva y compatible con uso comercial, pero el autor no declara restricciones adicionales; el usuario es responsable de cumplir también la licencia del modelo base y del dataset.
- Riesgo de alucinación motora: como política de imitación sin bucle de verificación explícito, puede producir trayectorias inválidas ante oclusiones o cambios de iluminación.
- No soporta instrucciones en lenguaje natural libres: la tarea se pasa como texto fijo al inferir, pero no se ha demostrado capacidad zero-shot.
- La documentación no indica si hubo validación adicional, calibración ni evaluación de seguridad física.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristtrue_smolvla_b32)
- [Dataset de entrenamiento](https://huggingface.co/datasets/SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristtrue)
- [Modelo base lerobot/smolvla_base](https://huggingface.co/lerobot/smolvla_base)
- [Paper SmolVLA (arXiv:2506.01844)](https://huggingface.co/papers/2506.01844)
- [Repositorio LeRobot](https://github.com/huggingface/lerobot)
- [Guía SmolVLA en LeRobot](https://huggingface.co/docs/lerobot/main/en/smolvla)
- [Documentación general de LeRobot](https://huggingface.co/docs/lerobot/index)
- [Instalación de LeRobot](https://huggingface.co/docs/lerobot/main/en/installation)
- [Guía de hardware](https://huggingface.co/docs/lerobot/main/en/hardware_guide)
- [Guía de grabación y entrenamiento](https://huggingface.co/docs/lerobot/en/il_robots)
- [Cheat-sheet de comandos lerobot-*](https://huggingface.co/docs/lerobot/main/en/cheat-sheet)
- [Documentación de rollout/inferencia](https://huggingface.co/docs/lerobot/main/en/inference)
- [Visualizador del dataset en HF Spaces](https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristtrue)
