# Zephyr0767/act-libero-spatial-bs32

## Resumen

ACT-Libero-Spatial-BS32 es una política de imitación para robótica manipulativa entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente en el paper arXiv:2304.13705. El modelo lo ha entrenado y publicado el usuario Zephyr0767 en el Hub de Hugging Face usando LeRobot 0.6.1, la librería de aprendizaje por imitación de Hugging Face. No es un modelo de lenguaje: es una política visomotora que consume dos cámaras RGB y el estado articular del robot para predecir acciones de control de 7 dimensiones.

El modelo resuelve el problema del control continuo de un brazo robótico Franka Panda en tareas de manipulación doméstica del benchmark LIBERO (variante spatial). Predice fragmentos de acción (*action chunks*) en lugar de pasos individuales, lo que mejora la estabilidad temporal y la tasa de éxito frente a políticas paso a paso. Cuenta con unos 51,6 millones de parámetros y un repositorio de 1,0 GB.

Es relevante porque ejemplifica el flujo actual de políticas robóticas abiertas: entrenamiento reproducible con LeRobot, licencia Apache 2.0 y despliegue directo con la CLI `lerobot-rollout`. Su utilidad práctica está acotada al dominio y al robot con los que fue entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parámetros totales | 51.589.767 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora. Recibe dos imágenes RGB de 3×256×256 píxeles y un vector de estado de 8 dimensiones, y emite una acción de 7 dimensiones. La innovación central del método es la predicción de *chunks* de acción: en lugar de generar una sola acción por paso, el decodificador produce una secuencia corta de acciones futuras, lo que reduce el error de acumulación y suaviza el control. El paper original incorpora además una técnica de *temporal ensembling* que promedia predicciones solapadas entre chunks.

El entrenamiento se realizó sobre el dataset HuggingFaceVLA/libero, con 1.693 episodios y 273.465 fotogramas a 10 FPS, correspondientes a 40 tareas de manipulación (colocar tazas, abrir cajones, meter objetos en cestas, encender la cocina, etc.). La configuración fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni fases de refinamiento posteriores; se trata de aprendizaje supervisado por imitación a partir de datos de teleoperación.

## Capacidades

- Control visomotor de un brazo Franka Panda a partir de dos cámaras RGB y el estado articular.
- Predicción de chunks de acción de 7 dimensiones (posición y orientación del efector, más apertura de pinza).
- Ejecución de 40 tareas de manipulación doméstica del benchmark LIBERO spatial.
- Generalización limitada a variaciones de posición de objetos dentro del dominio de entrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades multimodales fuera del pipeline robótico.

## Casos de uso

- Manipulación doméstica en laboratorio: el modelo ejecuta tareas como colocar un táper en el plato o abrir el cajón superior, adecuado para reproducir experimentos del benchmark LIBERO con un Panda real.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible para comparar variantes de ACT, cambios de aumentación de datos o estrategias de *action chunking*.
- Evaluación de pipelines LeRobot: útil para validar la instalación, la calibración de cámaras y el flujo `lerobot-rollout` antes de entrenar políticas propias.
- Generación de datos sintéticos de política: al estar entrenado sobre LIBERO, puede emplearse para estudiar la transferencia sim-a-real en tareas de picking and placing.
- Docencia en robótica: ejemplo completo y de tamaño contenido (51,6 M de parámetros) para explicar imitación visomotora, chunking y ensamblado temporal.
- Prototipado de automatización de almacén a pequeña escala: tareas de recogida y depósito de objetos en cestas o estanterías, siempre que el entorno se asemeje al del dataset.
- Benchmarking de hardware: permite medir latencia de inferencia y throughput de un Panda con dos cámaras en configuraciones de cómputo distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa dados los 51,6 M de parámetros; el repositorio ocupa 1,0 GB por los checkpoints y metadatos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante).
- Opciones de despliegue: LeRobot con `lerobot-rollout` (flujo oficial documentado); no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del robot, de la frecuencia de las cámaras (30 FPS en el ejemplo) y del hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT-Libero-Spatial-BS32 (este) | 51,6 M | 2 imágenes 256×256 + estado 8D | LIBERO spatial, Panda | Apache 2.0 | Hugging Face Hub |
| ACT original (paper 2304.13705) | no disponible | configuración variable | ALOHA / tareas de manipulación | según implementación | Paper y código de referencia |
| Diffusion Policy | no disponible | imágenes + estado | manipulación diversa | según implementación | Repositorios públicos |
| Otras políticas LeRobot del Hub | variable | variable | variable | variable | Hugging Face Hub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre el dataset LIBERO spatial; su generalización fuera de esas 40 tareas y de ese robot es muy limitada.
- Requiere exactamente dos cámaras RGB con la configuración de resolución y frecuencia usada en el entrenamiento; cambios en la disposición de cámaras degradan el rendimiento.
- No se documentan análisis de sesgos, pero al entrenarse con teleoperación humana puede heredar sesgos de las trayectorias del operador.
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas cuando el estado observado se sale de la distribución de entrenamiento.
- No hay información sobre robustez ante cambios de iluminación, oclusiones o fondos distintos a los del dataset.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento físico del robot recae en el integrador; no hay garantías de seguridad.
- No se han publicado métricas de éxito ni comparativas con otras políticas en la model card.
- El repositorio tiene muy poca tracción (61 descargas, 0 likes), por lo que no hay validación comunitaria del rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zephyr0767/act-libero-spatial-bs32
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Dataset LIBERO: https://huggingface.co/datasets/HuggingFaceVLA/libero
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=HuggingFaceVLA/libero
