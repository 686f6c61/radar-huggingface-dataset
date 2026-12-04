# vv1-dev1/train

## Resumen

vv1-dev1/train es una política de robótica entrenada con LeRobot que implementa ACT (Action Chunking with Transformers), un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir acciones paso a paso, el modelo genera fragmentos cortos de acciones (action chunks), lo que reduce el error de composición acumulado y suele elevar las tasas de éxito en tareas de manipulación aprendidas a partir de datos de teleoperación.

El artefacto es un checkpoint de 51.668.614 parámetros (aproximadamente 51,7 M) almacenado en safetensors, con un tamaño de repositorio de 0,2 GB. Está pensado para controlar robots tipo SO-100/SO-101 mediante el ecosistema LeRobot de Hugging Face, y se ha entrenado sobre el dataset vv1-dev1/Dec2_3cams, que según el nombre sugiere tres cámaras de entrada.

Es relevante para quien trabaje en aprendizaje por imitación de bajo coste: ACT es uno de los métodos de referencia para políticas visuomotoras ligeras que caben en GPUs de consumo y que se pueden entrenar y evaluar con la cadena de herramientas lerobot-train y lerobot-record. La licencia Apache 2.0 facilita su reutilización comercial, aunque el modelo es un checkpoint concreto ligado a un dataset y a una configuración de robot específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones con chunks |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; no hay ventana de contexto de texto publicada) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo visuomotor, sin interfaz de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que combina un backbone visual (codificador de imágenes) con un transformer encoder-decoder que predice secuencias de acciones en lugar de acciones individuales. La innovación central es el "action chunking": el modelo emite un bloque de k acciones futuras por cada observación, lo que mitiga el problema de la varianza en la predicción paso a paso y reduce el error acumulado. El paper original (Zhao et al., 2023) también introduce una técnica de ensamblado temporal (temporal ensembling) para suavizar las transiciones entre chunks durante la inferencia.

En este checkpoint concreto no se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO; se trata de aprendizaje supervisado por imitación a partir de demostraciones de teleoperación. El dataset de entrenamiento es vv1-dev1/Dec2_3cams, y por el nombre se infiere el uso de tres cámaras, aunque la model card no detalla la resolución, la frecuencia de control ni el número de episodios. El entrenamiento se realizó con la herramienta lerobot-train, que escribe checkpoints en outputs/train/<repo>/checkpoints/.

## Capacidades

- Control visuomotor de robots manipuladores: predice acciones de articulaciones a partir de observaciones de cámara.
- Aprendizaje por imitación: reproduce tareas demostradas mediante teleoperación.
- Predicción de action chunks: genera bloques de acciones de forma conjunta, lo que estabiliza el control.
- Integración con el ecosistema LeRobot: entrenamiento con lerobot-train y evaluación con lerobot-record.
- Compatibilidad con robots SO-100/SO-101 (el ejemplo de la model card usa so100_follower).
- Entrada multimodal visual (varias cámaras según el dataset de entrenamiento).
- No dispone de tool calling, function calling, agentes de texto ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos de razonamiento explícito ni etiquetas think.

## Casos de uso

- Manipulación de laboratorio con SO-100: desplegar la política en un brazo SO-100 follower para reproducir tareas de pick-and-place aprendidas del dataset Dec2_3cams, usando lerobot-record para grabar episodios de evaluación y medir la tasa de éxito.
- Investigación en aprendizaje por imitación: usar el checkpoint como línea base reproducible para comparar variantes de ACT (distinto número de cámaras, frecuencia de control o tamaño de chunk) dentro del mismo pipeline de LeRobot.
- Prototipado rápido de políticas visuomotoras: al tener unos 51,7 M de parámetros y 0,2 GB de pesos, permite iterar entrenamiento e inferencia en una sola GPU de consumo sin infraestructura dedicada.
- Evaluación comparativa de datasets: sirve para contrastar el rendimiento de políticas entrenadas con tres cámaras frente a configuraciones de una o dos cámaras sobre el mismo robot.
- Automatización de tareas repetitivas de banco de trabajo: tareas de recogida y colocación de objetos que no requieran razonamiento simbólico, aprovechando la naturaleza reactiva de la política.
- Docencia y formación en robótica: ejemplo completo de flujo train → eval con LeRobot que ilustra el ciclo de vida de una política de imitación, desde la teleoperación hasta la evaluación con episodios.
- Reentrenamiento con datos propios: partir de este checkpoint o de la receta ACT para ajustar la política a un nuevo robot o a nuevas posiciones de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para los 51,668 M de parámetros (unos 207 MB de pesos); con activaciones y buffers de cámara, el consumo real es moderado, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el cuello de botella habitual es la latencia de captura de cámara, no el cómputo del modelo.
- Cabe holgadamente en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: lerobot-record para evaluación en robot real; el checkpoint en safetensors se puede cargar con la librería lerobot. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Dependen de la frecuencia de control del robot, del número de cámaras y del hardware; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / control | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vv1-dev1/train (ACT) | 51,7 M | no disponible | Imitación con action chunks | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (Zhao et al.) | del orden de decenas de millones (no confirmado en la información disponible) | no disponible | Imitación con action chunks | código de referencia, licencia no verificada aquí | Paper y repositorio públicos |
| Diffusion Policy | no disponible | no disponible | Políticas de difusión para control | no disponible | Repositorios públicos |
| Políticas VLA tipo RT-2/OpenVLA | miles de millones | contexto de lenguaje | Visión-lenguaje-acción | no disponible | Publicaciones y pesos abiertos |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de las filas distintas de la primera son referencias generales y no cifras verificadas en esta ficha.

## Limitaciones y advertencias

- Sesgos y sobreajuste al dataset: al entrenarse sobre vv1-dev1/Dec2_3cams, la política está especializada en la distribución de ese dataset (posición de cámaras, iluminación, objetos y robot); su generalización fuera de ese entorno no está documentada.
- Riesgo de fallo silencioso: en políticas de imitación, el modelo puede producir acciones plausibles pero incorrectas sin señal de incertidumbre; no hay mecanismo de abstención documentado.
- Sin capacidades de lenguaje: no procesa texto ni instrucciones; no debe evaluarse con benchmarks de LLM.
- Limitaciones de contexto e idioma: no aplican en el sentido habitual, pero no hay información sobre el número de cámaras, resolución ni frecuencia de control soportadas más allá del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; conviene verificar la procedencia y licencia del dataset de entrenamiento antes de un despliegue comercial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros ni de evaluación independiente.
- Fechas del repositorio inconsistentes (creado en 2026-12-03 según los metadatos); conviene tratar los metadatos con cautela.
- Para producción: requiere integración con el stack LeRobot y un robot compatible; no se documentan pruebas de robustez, seguridad ni cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vv1-dev1/train
- Dataset de entrenamiento: https://huggingface.co/datasets/vv1-dev1/Dec2_3cams
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
