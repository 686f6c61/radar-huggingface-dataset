# SteveNguyen/simgen-pilot-v12-500-act

## Resumen

simgen-pilot-v12-500-act es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. Lo desarrolla el usuario SteveNguyen y se distribuye a través del ecosistema LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación: introducir un cubo rojo en una caja verde, sobre un robot de tipo `grabette` con una única cámara (`cam0`).

A diferencia de los modelos de lenguaje, ACT es una política visuomotora: consume imágenes y el estado de las articulaciones del robot y emite directamente comandos de acción. La arquitectura predice "chunks" de acciones (secuencias cortas) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación aprendidas por imitación.

El modelo tiene 51.615.368 parámetros y un repositorio de 5,2 GB. Se entrenó con 500 episodios (146.363 fotogramas a 30 FPS) durante 80.000 pasos. Es relevante como ejemplo reproducible de entrenamiento de políticas con LeRobot 0.6.1, aunque su alcance está limitado a la tarea y al robot específicos para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.615.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visuomotora. El modelo procesa una observación compuesta por una imagen de cámara de resolución 3x486x648 y un vector de estado de 2 dimensiones, y produce un vector de acción de 8 dimensiones. La innovación central del método es la predicción de chunks de acciones: en lugar de emitir una acción por paso, genera una secuencia corta que se ejecuta de forma agrupada, lo que mitiga el error compounding típico de las políticas paso a paso.

El entrenamiento se realizó sobre el dataset SteveNguyen/simgen-pilot-v12-500-act, con 500 episodios y 146.363 fotogramas a 30 FPS para la tarea "put the red cube in the green box". La configuración reportada es de 80.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000, usando LeRobot 0.6.1. No se documentan detalles sobre aumentación de datos, composición del dataset más allá del número de episodios, ni si hubo etapas de refinamiento posteriores.

## Capacidades

- Control visuomotor para manipulación robótica: genera comandos de acción de 8 dimensiones a partir de imagen y estado.
- Ejecución de una tarea específica de pick-and-place: colocar el cubo rojo en la caja verde.
- Predicción de chunks de acciones para mayor estabilidad en la ejecución.
- Integración con el pipeline de LeRobot para rollout en robot real (`lerobot-rollout`).
- Entrenamiento reproducible mediante `lerobot-train` con el tipo de política `act`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea de introducir un cubo rojo en una caja verde sobre el robot `grabette`, adecuado para validar pipelines de imitación en entornos controlados.
- Reproducción de experimentos de imitación: sirve como referencia para comparar configuraciones de entrenamiento ACT (pasos, batch, learning rate) en el mismo dataset.
- Base para fine-tuning en tareas similares: al estar entrenado con LeRobot, puede reentrenarse con nuevos datasets de manipulación usando el mismo pipeline.
- Docencia y formación en robótica de imitación: ejemplo completo de política entrenada y publicada, útil para ilustrar el flujo completo de LeRobot (grabación, entrenamiento, rollout).
- Pruebas de integración de hardware: permite verificar la cadena cámara-robot-política en un montaje `grabette` antes de escalar a tareas más complejas.
- Benchmark interno de estabilidad de políticas: al predecir chunks de acciones, sirve para medir deriva y tasa de éxito en ejecuciones repetidas de una tarea sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y pesos en safetensors, la huella es reducida y cabe holgadamente en GPUs de consumo, aunque el coste principal proviene del encoder visual y del procesamiento de imagen 486x648.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; una RTX 3060 o superior es adecuada para inferencia en tiempo real a 30 FPS.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 6-8 GB de VRAM o más.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles; la ejecución está pensada para 30 FPS según el dataset, pero no se reportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simgen-pilot-v12-500-act | 51,6 M | no aplica | Pick-and-place cubo rojo | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas en LeRobot | variable | no aplica | Manipulación diversa | según autor | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | Manipulación visuomotora | según autor | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea ("put the red cube in the green box") y un único robot (`grabette`); no generaliza a otras tareas sin reentrenamiento.
- Depende de una cámara concreta (`cam0`) y de un formato de observación específico (3x486x648); cambios de cámara o resolución pueden degradar el rendimiento.
- No hay resultados de evaluación publicados, por lo que se desconoce la tasa de éxito real.
- Riesgo de sobreajuste al entorno de simulación o de grabación del dataset; no se documenta variabilidad de posiciones, iluminación o distractores.
- Sin capacidades lingüísticas ni de razonamiento; no es adecuado para tareas de texto, código o agentes.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de evaluación limita su uso en producción sin validación previa.
- El tamaño del repositorio (5,2 GB) es elevado en relación con el número de parámetros, probablemente por artefactos de entrenamiento; conviene revisar los archivos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SteveNguyen/simgen-pilot-v12-500-act
- Dataset de entrenamiento: https://huggingface.co/datasets/SteveNguyen/simgen-pilot-v12-500-act
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SteveNguyen/simgen-pilot-v12-500-act
