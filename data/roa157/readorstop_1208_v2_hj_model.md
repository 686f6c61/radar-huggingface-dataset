# ROA157/readorstop_1208_v2_hj_model

## Resumen

El modelo `ROA157/readorstop_1208_v2_hj_model` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705. Lo desarrolla el usuario ROA157 y está empaquetado con la librería LeRobot de Hugging Face, que es el marco de referencia para aprendizaje por imitación en robots reales. El modelo resuelve una tarea concreta de manipulación: predice acciones de 6 dimensiones a partir de un estado propioceptivo de 6 dimensiones y tres cámaras RGB de 480x640.

La arquitectura es un transformer tipo ACT que, en lugar de predecir una acción por paso, genera fragmentos (chunks) de acciones cortas, lo que reduce el error acumulado y mejora la estabilidad en tareas de manipulación. El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo hace muy ligero para despliegue en hardware de consumo. Está entrenado sobre el dataset `ROA157/readorstop_v2_hj`, con 85 episodios y 152.319 fotogramas a 30 FPS.

Es relevante ahora porque ejemplifica el flujo completo de LeRobot: grabar datos con teleoperación, entrenar una política ACT y desplegarla en un robot `omx_follower` con tres cámaras. No es un modelo de lenguaje ni un modelo multimodal general, sino una política visuomotora específica de tarea, y su utilidad depende completamente del entorno y del robot para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el campo de tarea está vacío) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | `omx_follower` |
| Cámaras de entrada | `wrist_cam`, `side_cam`, `top_cam` (3, 480, 640) |
| Estado de observación | `observation.state` (6,) |
| Salida de acción | `action` (6,) |
| Dataset de entrenamiento | `ROA157/readorstop_v2_hj` (85 episodios, 152.319 frames, 30 FPS) |
| Pasos de entrenamiento | 70.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.5.2 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de acciones individuales. La arquitectura combina un codificador visual (para las tres cámaras RGB) con un transformer que modela la secuencia de estados y acciones, y una cabeza de decodificación que emite el chunk de acciones. Esta formulación reduce el problema de acumulación de errores típico de las políticas paso a paso y suele alcanzar tasas de éxito altas en tareas de manipulación con datos teleoperados.

El entrenamiento se realizó con LeRobot 0.5.2 durante 70.000 pasos, con batch size 8, optimizador AdamW y learning rate 1e-05, sobre 85 episodios y 152.319 fotogramas a 30 FPS. No se especifica en la model card si hubo aumento de datos, composición exacta del dataset ni técnicas de regularización adicionales. El campo de tarea (`Task(s)`) está vacío, lo que impide saber qué instrucción lingüística acompaña a las demostraciones.

## Capacidades

- Predicción de acciones de 6 dimensiones para un robot `omx_follower` a partir de estado propioceptivo y tres cámaras RGB.
- Aprendizaje por imitación a partir de demostraciones teleoperadas; no requiere recompensa ni entorno simulado.
- Generación de chunks de acciones, lo que aporta estabilidad en la ejecución continua.
- Integración nativa con LeRobot para rollout (`lerobot-rollout`) y reentrenamiento (`lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento lingüístico.
- No tiene capacidades multilingües ni modo de pensamiento (thinking mode).
- No procesa audio ni texto libre; la tarea se pasa como cadena vacía en el comando de rollout.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo puede ejecutar la tarea `readorstop` (leer y parar) sobre un `omx_follower` con tres cámaras, aprovechando el chunking de acciones para mantener trayectorias suaves en los 6 grados de libertad.
- Reproducción de demostraciones teleoperadas: sirve como política base para replicar gestos grabados en el dataset `readorstop_v2_hj`, útil para validar hardware y calibración de cámaras antes de entrenar políticas propias.
- Prototipado rápido en robótica de bajo coste: con 51,7 M de parámetros y 0,2 GB de pesos, se puede ejecutar en una GPU de consumo o incluso en CPU para pruebas de integración con LeRobot.
- Investigación en aprendizaje por imitación: permite comparar el rendimiento de ACT frente a otras políticas (Diffusion Policy, VQ-BeT) sobre el mismo dataset y robot, usando el pipeline estándar de LeRobot.
- Automatización de tareas repetitivas de pick-and-place: aunque la tarea declarada está vacía, el modelo puede adaptarse a tareas de agarre y colocación si el entorno y los objetos coinciden con los del entrenamiento.
- Docencia y formación en robótica: el repositorio incluye comandos de rollout y entrenamiento que facilitan demostraciones en cursos sobre LeRobot y políticas visuomotoras.
- Validación de pipelines CI/CD para robótica: se puede integrar en pruebas automatizadas que verifiquen que la política carga, infiere y emite acciones con la forma esperada `(6,)`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tabla de tareas, ensayos, éxitos ni tasas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 51,7 M de parámetros, más el coste de las tres cámaras RGB a 480x640; en la práctica, menos de 2 GB en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del robot, de la frecuencia de las cámaras (30 FPS) y del hardware de inferencia. El chunking de acciones permite ejecutar varios pasos por inferencia, lo que reduce la frecuencia efectiva de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ROA157/readorstop_1208_v2_hj_model` (ACT) | 51,7 M | no aplica | Manipulación `omx_follower` | no disponible | Hugging Face |
| ACT genérico (LeRobot) | ~50 M según configuración | no aplica | Imitación visuomotora | Apache-2.0 (LeRobot) | Hugging Face / GitHub |
| Diffusion Policy | variable, típicamente decenas de millones | no aplica | Imitación visuomotora | MIT (implementación de referencia) | GitHub |
| VQ-BeT | variable | no aplica | Imitación visuomotora | MIT (implementación de referencia) | GitHub |

La comparación es orientativa: no hay datos de rendimiento publicados para este modelo concreto, por lo que no se puede establecer una comparación cuantitativa con ACT genérico, Diffusion Policy o VQ-BeT.

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; hay que contactar con el autor antes de usarlo en producción.
- El campo de tarea está vacío, por lo que no se sabe qué instrucción lingüística se usó durante el entrenamiento ni si el modelo depende de ella.
- No hay resultados de evaluación: se desconoce la tasa de éxito real, la robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- El modelo está entrenado para un robot concreto (`omx_follower`) y tres cámaras con nombres y resoluciones específicos; no es transferible a otro hardware sin reentrenamiento.
- Riesgo de sobreajuste al dataset de 85 episodios; la generalización a nuevos objetos o entornos es incierta.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos, alucinaciones textuales ni capacidades de razonamiento simbólico, pero sí puede fallar silenciosamente en la ejecución física.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación (2026-12-13) es futura respecto a la fecha habitual de consulta, lo que puede indicar un error de metadatos o un entorno de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ROA157/readorstop_1208_v2_hj_model
- Dataset de entrenamiento: https://huggingface.co/datasets/ROA157/readorstop_v2_hj
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ROA157/readorstop_v2_hj
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
