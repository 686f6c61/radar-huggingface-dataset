# themericks/my_policy

## Resumen

`themericks/my_policy` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado por primera vez en 2023 y popularizado por la librería LeRobot de Hugging Face. A diferencia de los modelos de lenguaje, este artefacto no genera texto: consume observaciones del robot (estado de las articulaciones e imágenes de dos cámaras) y produce comandos de acción de 6 dimensiones a 30 FPS. El autor es el usuario de Hugging Face `themericks` y el modelo se ha entrenado sobre un dataset propio de 50 episodios teleoperados.

El modelo resuelve el problema clásico de la manipulación robótica por imitación: predecir secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad frente a métodos paso a paso. Con 51.668.614 parámetros (unos 51,7 millones) y un tamaño de repo de 0,2 GB, es un modelo ligero que cabe holgadamente en cualquier GPU consumer moderna.

Es relevante ahora porque forma parte del ecosistema LeRobot, que estandariza el entrenamiento, la evaluación y el despliegue de políticas robóticas en PyTorch, y porque ejemplifica el flujo completo de aprendizaje por imitación con hardware asequible (robot SO-100/SO-101 y cámaras USB). No obstante, se trata de un artefacto de prueba: el dataset se llama `record-test`, no hay resultados de evaluación publicados y la licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observación) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Cámaras | `front` (3, 240, 320), `wrist` (3, 480, 640) |
| Entrada de estado | `observation.state` con forma (6,) |
| Salida de acción | `action` con forma (6,) |
| Frecuencia de control | 30 FPS |
| Librería | LeRobot 0.7.2 |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visual-motora. El modelo procesa dos flujos de imagen (cámara frontal a 240x320 y cámara de muñeca a 480x640) junto con el vector de estado del robot de 6 dimensiones, y emite un chunk de acciones de 6 dimensiones mediante un decodificador autorregresivo con consultas aprendidas. La innovación principal del método original es la predicción de chunks de acción y el uso de una pérdida de reconstrucción tipo CVAE que modela la variabilidad de las demostraciones humanas, lo que estabiliza el entrenamiento con pocos datos.

El entrenamiento se realizó durante 25.000 pasos con batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000, sobre el dataset `themericks/record-test_20261210_130120`: 50 episodios, 44.078 frames a 30 FPS, con dos tareas ("Grab the wooden cube and put it in the bucket" y "Grab the wooden cube"). No se documenta número de tokens (no aplica), composición del dataset más allá de los episodios, ni uso de RLHF o DPO, que no forman parte del pipeline de ACT.

## Capacidades

- Manipulación robótica por imitación: predice chunks de acciones de 6 grados de libertad a partir de observaciones visuales y propioceptivas.
- Percepción visual con dos cámaras: una frontal de baja resolución (240x320) y una de muñeca de mayor resolución (480x640).
- Ejecución de tareas de pick-and-place: el dataset cubre "coger el cubo de madera" y "coger el cubo de madera y meterlo en el cubo".
- Control a 30 FPS compatible con el robot `so_follower` de LeRobot.
- Integración con el CLI de LeRobot para rollout (`lerobot-rollout`) y reentrenamiento (`lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: no es un modelo de lenguaje.
- No dispone de visión general, audio ni otras modalidades fuera de las dos cámaras declaradas.

## Casos de uso

- **Automatización de pick-and-place en laboratorio**: el modelo ejecuta la tarea "coger el cubo de madera y meterlo en el cubo" sobre un robot SO-100/SO-101, útil para validar pipelines de imitación antes de escalar a tareas más complejas.
- **Prototipado de políticas con LeRobot**: sirve como referencia para comprobar el flujo completo de `lerobot-train` y `lerobot-rollout` con un dataset pequeño (50 episodios) y un modelo de 51,7 M de parámetros.
- **Docencia y formación en robótica de imitación**: el modelo y su dataset permiten reproducir el entrenamiento en una GPU consumer y estudiar el efecto del número de episodios y de la configuración de cámaras.
- **Investigación en chunking de acciones**: al ser un ACT estándar, permite comparar el efecto de la longitud de chunk y de la pérdida CVAE frente a políticas paso a paso.
- **Validación de hardware de bajo coste**: útil para verificar que un robot SO-100 con dos cámaras USB alcanza la frecuencia de 30 FPS necesaria para el control.
- **Base para fine-tuning en tareas similares**: al estar entrenado sobre una tarea de manipulación concreta, puede servir de inicialización para tareas de agarre con objetos similares, aunque no hay evidencia publicada de transferencia.
- **Pruebas de integración con el Hub**: demuestra el ciclo de subida y descarga de políticas en Hugging Face con la librería LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet", por lo que no hay tasas de éxito, latencias ni comparaciones numéricas verificables.

## Requisitos de hardware

- **VRAM estimada**: con 51,7 M de parámetros en precisión completa (fp32) el modelo ocupa unos 207 MB; en fp16 unos 103 MB. A esto hay que sumar el coste de los dos flujos de imagen y del buffer de inferencia, por lo que en la práctica se recomienda al menos 2-4 GB de VRAM libre.
- **GPU recomendadas**: cualquier GPU con soporte CUDA moderna es suficiente; el entrenamiento se documenta con `--policy.device=cuda`. Para entrenamiento se recomienda una RTX 3060/4060 o superior; para inferencia basta una GPU integrada o una GTX 1650.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer reciente (RTX 20xx, 30xx, 40xx, e incluso en CPU para inferencia a baja frecuencia).
- **Opciones de despliegue**: LeRobot (`lerobot-rollout`), PyTorch nativo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: no disponibles; la model card fija 30 FPS como frecuencia de control, pero no se reportan latencias medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| themericks/my_policy | 51,7 M | ACT (LeRobot) | 30 FPS, 2 cámaras | no disponible | Hugging Face |
| ACT original (Zhao et al., 2023) | ~80 M (referencia del paper) | ACT | no disponible | MIT (código) | GitHub |
| Diffusion Policy (Chi et al., 2023) | variable | difusión para imitación | no disponible | MIT (código) | GitHub |
| SmolVLA (Hugging Face, 2025) | ~450 M | VLA | no disponible | Apache 2.0 | Hugging Face |

La comparación es orientativa: ACT original y Diffusion Policy son métodos de referencia, no artefactos entrenados sobre este dataset, y SmolVLA es un modelo visión-lenguaje-acción de mayor tamaño y propósito más general. No hay datos de rendimiento comparables publicados para `themericks/my_policy`.

## Limitaciones y advertencias

- **Sin licencia declarada**: la model card indica "More Information Needed"; no se puede asumir uso comercial sin consultar al autor.
- **Artefacto de prueba**: el dataset se llama `record-test` y el modelo se creó en diciembre de 2026; no hay evidencia de validación en robot real.
- **Sin evaluación publicada**: no hay tasas de éxito ni comparaciones numéricas, por lo que no se puede afirmar que funcione fuera de las condiciones de entrenamiento.
- **Sobreajuste probable**: 50 episodios y 25.000 pasos con learning rate 1e-05 sugieren un ajuste muy específico a las posiciones, iluminación y objetos del dataset.
- **Dependencia del hardware**: las cámaras y el robot deben coincidir con los nombres y resoluciones declarados (`front`, `wrist`, `so_follower`); cualquier cambio requiere reentrenamiento.
- **Riesgo de alucinación**: en robótica se traduce en acciones incorrectas o inseguras; el modelo no tiene mecanismos de seguridad ni de parada ante fallos.
- **Sin capacidades lingüísticas**: no procesa instrucciones en lenguaje natural más allá de la tarea fijada en el rollout; no es un modelo multilingüe ni un agente.
- **Sin cuantizaciones publicadas**: no hay variantes GGUF ni ONNX, lo que limita el despliegue en entornos sin PyTorch.
- **Fecha de creación futura**: el repositorio está fechado en 2026, lo que sugiere un entorno de pruebas o una fecha simulada; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themericks/my_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/themericks/record-test_20261210_130120
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=themericks/record-test_20261210_130120
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
