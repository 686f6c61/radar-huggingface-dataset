# wengkd/MedPick-3B-v2

## Resumen

MedPick-3B-v2 es una política robótica (policy) construida sobre la arquitectura GR00T N1.7 de LeRobot, publicada por el usuario wengkd. No es un modelo de lenguaje generalista, sino un modelo de control visuomotor entrenado para una tarea concreta: la manipulación de cinco tipos de medicamentos con un brazo robótico SO-101. El modelo recibe observaciones multimodales (dos cámaras RGB a 640 × 480 y un vector de estado articular de seis dimensiones) junto con una instrucción en chino, y predice secuencias de acciones de 16 pasos para el brazo.

El modelo cuenta con 3.144.016.000 parámetros, un tamaño de repositorio de 12,6 GB y se distribuye en formato safetensors dentro del ecosistema LeRobot. Es un fine-tune del modelo wengkd/MedPick-3B-v1, entrenado sobre un dataset combinado de 555 episodios de demostración (con 65 de validación) y publicado en el checkpoint 3.474 con una loss de validación de 0,02253.

Su relevancia es acotada pero clara: demuestra un flujo de empaquetado reproducible para políticas robóticas, con verificación tensorial estricta de los pesos y un entrypoint de despliegue (`rollout_verified.py`) que sustituye el cargador por defecto de LeRobot. La licencia no está disponible y el único idioma declarado es el chino, lo que limita su uso fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (LeRobot), política visuomotora sobre backbone Cosmos-Reason2-2B |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors en la raíz del repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de LeRobot, una política visuomotora que combina un procesador de visión (tokenizer y configuración de imagen de nvidia/Cosmos-Reason2-2B, revisión 9ce19a195e423419c349abfc86fd07178b230561) con un cabezal de predicción de acciones. La entrada por paso de inferencia consta de dos imágenes RGB sincronizadas (`observation.images.table` y `observation.images.wrist`, 640 × 480), un vector de estado de seis dimensiones (`observation.state`) y un prompt de tarea en chino. La salida es una secuencia de 16 pasos, cada uno con seis dimensiones de acción (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper), donde el brazo usa acciones relativas y el gripper posición absoluta.

El entrenamiento se realizó sobre un dataset combinado de las fuentes d08, d09 y d13, con 555 episodios de entrenamiento y 65 de validación, partiendo del modelo base MedPick-3B-v1. No se documenta el número de tokens, la composición detallada del dataset, ni si hubo RLHF/DPO (no aplica en el mismo sentido que en LLM, pero no se especifica). La innovación técnica destacable es el proceso de verificación: el entrypoint carga primero los pesos completos en CPU, los mueve al dispositivo de despliegue y compara tensor a tensor contra el checkpoint antes de permitir la conexión con el brazo. La validación reportada compara cinco observaciones (una por tarea) con el mismo ruido y obtiene 480 valores de salida idénticos entre versiones.

## Capacidades

- Control visuomotor de un brazo robótico SO-101 para tareas de pick-and-place de cinco medicamentos concretos: Andsodhcd, 精神好, 淡安眼藥水, 埃康眼液 y 金妮雅.
- Predicción de secuencias de acción de 16 pasos con seis grados de libertad por paso.
- Percepción multimodal: procesa simultáneamente cámara de mesa y cámara de muñeca, más estado articular.
- Interpretación de instrucciones de tarea en chino con la plantilla "從藍色藥盤取出〈藥名〉到灰色藥盤" (sacar el medicamento indicado de la bandeja azul a la bandeja gris).
- Verificación determinista de pesos en el arranque (comparación tensor a tensor contra el checkpoint).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso general, generación de texto libre ni visión general fuera del pipeline de control.

## Casos de uso

- Automatización de dispensación en farmacia hospitalaria: el modelo puede ejecutar la secuencia de recogida y depósito de medicamentos entre bandejas con el brazo SO-101, usando el prompt en chino para seleccionar el fármaco objetivo entre los cinco entrenados.
- Prototipado de políticas visuomotoras en laboratorio: sirve como referencia reproducible para validar un pipeline GR00T N1.7 de LeRobot con verificación estricta de pesos antes de operar hardware real.
- Investigación en manipulación robótica de precisión: el uso de cámara de muñeca más cámara de mesa permite estudiar el efecto de la percepción multimodal en tareas de agarre fino.
- Despliegue en entornos con hardware limitado a SO-101: al ser una política de 3,1 B de parámetros con entrada de dos cámaras y estado de seis dimensiones, encaja en estaciones de trabajo con una GPU de gama media-alta.
- Validación de pipelines de empaquetado de modelos robóticos: el entrypoint `rollout_verified.py` y la comparación SHA-256 del `model.safetensors` permiten auditar la integridad de un despliegue antes de conectarlo a un brazo físico.
- Formación y docencia en robótica de imitación: el dataset de 555 episodios y el checkpoint 3.474 con loss 0,02253 sirven como caso de estudio de fine-tuning sobre un modelo base v1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la loss de validación de 0,02253 en el checkpoint 3.474, junto con la verificación de 480 valores de salida idénticos entre la versión pública y la revisión de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,1 B de parámetros en float32 el peso de los pesos ronda los 12,6 GB, por lo que se requiere al menos una GPU con 16 GB de VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas: no disponible en la documentación; por tamaño, una RTX 4090 (24 GB) o una A100/H100 cubrirían la carga completa. No se confirma compatibilidad con GPUs de 8-12 GB.
- Cabe en consumer GPU: probablemente en RTX 4090 y modelos con 16 GB o más, aunque el autor no lo confirma.
- Opciones de despliegue: entorno LeRobot con soporte GR00T N1.7 (versión verificada 0.7.1, commit aa2cdaeffedf0919f8a9e3ca26fa21d5fdbb3cea), PyTorch, CUDA y PyAV. El entrypoint es `python rollout_verified.py --config_path=/absolute/path/to/your/deploy.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedPick-3B-v2 | 3,14 B | no disponible | Pick-and-place SO-101 (5 medicamentos) | no disponible | Hugging Face (35 descargas) |
| MedPick-3B-v1 | no disponible | no disponible | Pick-and-place SO-101 | no disponible | Modelo base, referenciado pero no público según la model card |
| Políticas GR00T N1.7 genéricas de LeRobot | variable | no disponible | Manipulación general | según LeRobot | Disponibles en el ecosistema LeRobot |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparativa se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para cinco medicamentos y una tarea concreta; no generaliza a otros objetos, bandejas ni instrucciones fuera de la plantilla documentada.
- El único idioma soportado es el chino; los prompts en otros idiomas no están contemplados.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial. Cualquier despliegue en producción requiere aclarar este punto con el autor.
- El repositorio no incluye el dataset, los vídeos de demostración ni los pesos privados de v1, lo que dificulta la reproducibilidad completa del entrenamiento.
- El modelo requiere un brazo SO-101 calibrado y un YAML de despliegue propio (calibración, cámaras, puertos y tarea); no funciona como un servicio genérico.
- Riesgo de alucinación en el sentido de predicción de acciones fuera de distribución: si la escena difiere de las condiciones de entrenamiento, las secuencias de 16 pasos pueden ser incorrectas sin aviso explícito.
- La verificación tensor a tensor detecta discrepancias de pesos, pero no garantiza el comportamiento seguro del brazo; se recomienda supervisión física durante la operación.
- El modelo se publicó con fecha 2026-12-08 y cuenta con 35 descargas y 0 likes, por lo que no hay evidencia comunitaria de robustez en producción.
- No se documentan sesgos demográficos ni lingüísticos más allá de la restricción al chino y al vocabulario cerrado de medicamentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wengkd/MedPick-3B-v2
- Modelo base v1: https://huggingface.co/wengkd/MedPick-3B-v1
- Tokenizer y configuración de imagen: nvidia/Cosmos-Reason2-2B (revisión 9ce19a195e423419c349abfc86fd07178b230561)
- LeRobot (versión verificada 0.7.1, commit aa2cdaeffedf0919f8a9e3ca26fa21d5fdbb3cea): https://github.com/huggingface/lerobot
- Revisión de referencia de la versión pública anterior: 262bf31d2fb90ec3f52e1b5ce6179ebf3efdb409
- SHA-256 del `model.safetensors`: 2f44c54ceff52d52d77f64d0b8f292ce2f1cf397fd55d099e0ee2ed33c165d97
