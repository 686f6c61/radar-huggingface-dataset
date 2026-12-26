# wasil11/gr00t-n1.7-franka-fr3-ball-pick-and-place

## Resumen

`wasil11/gr00t-n1.7-franka-fr3-ball-pick-and-place` es un checkpoint ajustado (fine-tuned) de NVIDIA Isaac GR00T N1.7-3B, un modelo vision-language-action (VLA) para robótica, especializado en una tarea concreta: recoger y colocar una pelota (pick-and-place) con un brazo robótico Franka FR3 de 8 grados de libertad (7 articulaciones del brazo más 1 pinza) en el simulador Unity3D.

Lo publica el usuario wasil11 sobre el modelo base `nvidia/GR00T-N1.7-3B` (3.144.016.000 parámetros según los metadatos del Hub, 12,6 GB de repositorio) y se entrenó con 10.000 pasos, batch global de 32 y una horizonte de acción de 16 pasos sobre una única NVIDIA RTX A6000 de 48 GB. El ajuste congela el backbone VLM y entrena únicamente la cabeza de difusión de acciones, el proyector y el codificador de visión.

Su relevancia es práctica más que de frontera: sirve como ejemplo reproducible de ajuste de un modelo fundacional VLA a un embodiment robótico concreto, con configuración de modalidades, ficheros de procesador y estadísticas de normalización incluidos. No es un modelo de propósito general ni tiene publicación de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en NVIDIA GR00T N1.7, con backbone VLM congelado, proyector y cabeza de acciones por difusión |
| Parametros totales | 3.144.016.000 (3,14 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | No disponibles (modelo de robótica; no se documentan idiomas) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`, tag `license:other`) |
| Formato de pesos | safetensors (`model-*.safetensors`), más `config.json`, `processor_config.json`, `statistics.json` y `embodiment_id.json` |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B (NVIDIA, paper arXiv:2503.14734, "GR00T N1: An Open Foundation Model for Generalist Humanoid Robots") y lo adapta a un embodiment nuevo registrado como `NEW_EMBODIMENT` en `configs/gr00t/config.py`. Según la model card, el ajuste congela el backbone VLM (`tune_llm=False`) y entrena la cabeza de difusión de acciones, el proyector y el codificador de visión; no se aplicaron aumentos de datos (sin color jitter).

La configuración de entrenamiento documentada es: 1× NVIDIA RTX A6000 (48 GB VRAM), 10.000 pasos, batch global de 32, horizonte de acción de 16 pasos, con control articular relativo para el brazo (`single_arm`) y control absoluto para la pinza. Las entradas visuales son dos cámaras RGB de 224×224 a 15 FPS: vista exterior (`image`) y vista de muñeca (`wrist_image`). El dataset de entrenamiento es `wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place` (DOI 10.57967/hf/11872). No se documenta número de tokens, composición del dataset, ni uso de RLHF o DPO, que tampoco aplicarían al caso.

## Capacidades

- Control robótico de manipulación tipo pick-and-place con brazo Franka FR3 de 8 DOF (7 articulaciones + pinza) en simulación Unity3D.
- Política vision-language-action: genera secuencias de acciones a partir de observaciones visuales duales (cámara exterior y cámara de muñeca) y del estado del robot.
- Predicción de acciones con horizonte de 16 pasos, separando control relativo del brazo y absoluto de la pinza.
- Integración con el ecosistema GR00T y LeRobot (la librería declarada es `gr00t`; el pipeline de ajuste se apoya en LeRobot).
- Soporte de configuración de embodiment personalizado mediante ficheros `processor_config.json`, `statistics.json` y `embodiment_id.json`, imprescindibles para reproducir la inferencia.
- No se documentan capacidades de generación de texto, razonamiento general, código ni matemáticas orientadas al usuario final, ni tool calling o agentes conversacionales: el modelo está especializado en una única política motora.

## Casos de uso

- Banco de pruebas de pick-and-place en simulación: el checkpoint reproduce la tarea pelota-recoger-colocar en Unity3D a partir de las dos cámaras RGB a 15 FPS, útil para validar configuraciones del embodiment FR3 antes de pasar a robot real.
- Base para sim-to-real de una tarea de recogida: al partir de GR00T N1.7-3B y entrenar con control articular relativo, sirve de punto de partida para replicar el flujo en un Franka FR3 físico documentando la transferencia.
- Plantilla de ajuste de VLA con backbone congelado: el pipeline público (`MohammadWasil/Finetuning-pi0-Franka-FR3-Robotic-Arm-Pipeline`) y los 10.000 pasos con 1× RTX A6000 lo convierten en una referencia de coste y proceso para ajustar GR00T a otros brazos o tareas.
- Investigación sobre cámaras duales en políticas VLA: permite comparar el peso de la vista de muñeca frente a la vista exterior (224×224 cada una) en el rendimiento de la tarea, variando la configuración de datos.
- Aprendizaje de la integración de un embodiment nuevo en GR00T: los ficheros `embodiment_id.json` y `statistics.json` muestran qué metadatos de normalización y qué registro en `configs/gr00t/config.py` exige la librería para aceptar un robot distinto de los soportados de serie.
- Evaluación de políticas con horizonte de acción de 16 pasos: sirve para medir cómo cambia el éxito de la tarea al reducir o ampliar el horizonte de acción y el control relativo/absoluto en un caso acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta tasa de éxito ni métricas de la tarea, y no hay valores de MMLU, HumanEval, GSM8K ni comparables; el modelo es de robótica y el repositorio no incluye evaluación cuantitativa.

## Requisitos de hardware

- El repositorio pesa 12,6 GB en safetensors (~3,14 B parámetros), lo que implica del orden de 13 GB de VRAM en precisión nativa reducida y más en float32 completo; no se publica cuantización (GGUF, AWQ ni GPTQ) en el repo.
- El autor entrenó con 1× NVIDIA RTX A6000 (48 GB VRAM) y 10.000 pasos, batch global 32; ese es el requisito documentado de entrenamiento, no necesariamente el de inferencia.
- No cabe en tarjetas consumer modestas si se carga a máxima precisión; en GPU de 24 GB (RTX 4090, RTX 3090) encajaría solo en un despliegue muy ajustado y no está documentado ni probado.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la vía indicada por la model card es descargar el repositorio y usar la librería `gr00t` con `processor_config.json`, `statistics.json` y `embodiment_id.json` junto a `config.json` y `model-*.safetensors`, registrando el embodiment en `configs/gr00t/config.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arduino/embodiment | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| `wasil11/gr00t-n1.7-franka-fr3-ball-pick-and-place` | 3,14 B | No disponible | Franka FR3 8 DOF en Unity3D | No disponible | NVIDIA Open Model License |
| `nvidia/GR00T-N1.7-3B` (base) | No disponible en la busqueda | No disponible | Generalista, humanoides y brazos | No disponible | NVIDIA Open Model License |
| GR00T N1 (arXiv:2503.14734) | No disponible en la busqueda | No disponible | Generalista humanoide | No disponible | No disponible en la busqueda |
| pi0 (citado por el pipeline de entrenamiento) | No disponible en la busqueda | No disponible | Brazos tipo Franka | No disponible | No disponible en la busqueda |

No se dispone de cifras comparativas verificables: la única alternativa documentada con detalle es el propio modelo base NVIDIA GR00T N1.7-3B, del que este checkpoint hereda arquitectura y licencia y del que se diferencia por el ajuste a la tarea pelota + Franka FR3.

## Limitaciones y advertencias

- Modelo de tarea única y altamente especializado: solo se ha entrenado para pick-and-place de una pelota con Franka FR3 en el simulador Unity3D; generaliza mal a otras geometrías, objetos o brazos.
- Entrenado únicamente en simulación: no hay evidencia publicada de transferencia a robot físico (sim-to-real).
- Sin datos de evaluación: no hay tasa de éxito, ni curvas de pérdida, ni comparativa frente al modelo base; no es posible afirmar su calidad relativa.
- Riesgo de alucinación aplicado a robótica: al congelar el backbone VLM y entrenar solo cabeza de difusión, proyector y codificador visual, la política puede producir trayectorias plausibles pero incorrectas sin señal de incertidumbre.
- Licencia NVIDIA Open Model License (no OSI): revisar términos de uso comercial y de redistribución antes de producción; el tag del Hub es `license:other`.
- Reproducibilidad: requiere los ficheros de procesador y registro de embodiment en la configuración de `gr00t`; el repositorio no incluye documentación de cuantización ni de despliegue en servidores de inferencia.
- No hay documentación de sesgos ni de comportamiento multilingüe; no aplica como modelo de lenguaje.
- 0 descargas y 0 likes en el Hub en el momento de la consulta: es un checkpoint de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasil11/gr00t-n1.7-franka-fr3-ball-pick-and-place
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place (DOI: 10.57967/hf/11872)
- Pipeline de ajuste: https://github.com/MohammadWasil/Finetuning-pi0-Franka-FR3-Robotic-Arm-Pipeline
- Artículo GR00T N1: arXiv:2503.14734 — https://arxiv.org/abs/2503.14734
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
