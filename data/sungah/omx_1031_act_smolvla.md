# Sungah/omx_1031_act_smolvla

## Resumen

`Sungah/omx_1031_act_smolvla` es un repositorio de robótica que agrupa 45 checkpoints de políticas visuomotoras para una tarea concreta de manipulación: extraer una caja de una estantería de dos columnas y depositarla en una cesta blanca, más una variante inversa de inserción. Lo publica el usuario Sungah sobre la librería LeRobot 0.4.4 y combina dos familias de modelos: ACT (Action Chunking Transformer, con backbone ResNet18) y SmolVLA (un VLA ligero basado en SmolVLM2-500M). No es un modelo de lenguaje general, sino un artefacto de investigación reproducible con código de inferencia y entrenamiento incluido.

El interés técnico está en la comparación sistemática de variantes de entrada: estado articular de 6 dimensiones, one-hot del número de caja, corriente del gripper en mA y mapas de profundidad monocular estimados con MoGe-2 ViT-B. Cada variante se entrena con 5.000 pasos (ACT) o 1.000 pasos (SmolVLA) sobre 16 demostraciones y 13.527 fotogramas a 30 fps. El autor documenta que la mejor variante en pruebas físicas fue la ACT E (todas las entradas) a 5.000 pasos.

El repositorio pesa 16,3 GB porque incluye los 45 checkpoints y utilidades. Es relevante ahora como ejemplo práctico de cómo añadir profundidad estimada y condicionamiento por instrucción a políticas de imitación de bajo coste, y por documentar con detalle el pipeline de datos y el despliegue sobre hardware real (Dynamixel + GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18 preentrenado en ImageNet; SmolVLA basado en SmolVLM2-500M-Video-Instruct con experto de acción |
| Parametros totales | no disponible (el repo agrupa 45 checkpoints; SmolVLA parte de un modelo de 500M) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política visomotora; horizonte de acción de 100 pasos en ACT y 50 en SmolVLA) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización documentada) |
| Idiomas soportados | no aplica (instrucciones de tarea en inglés para SmolVLA) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer de predicción de trozos de acción (chunking) que consume dos cámaras (`top` y `wrist`), opcionalmente un mapa de profundidad `top_depth`, y un vector de estado. El estado base tiene 6 dimensiones (5 articulaciones más posición del gripper); las variantes añaden corriente del gripper en mA (7 dimensiones) o un one-hot de 4 posiciones de caja (10 u 11 dimensiones). El backbone visual es ResNet18 con pesos de ImageNet y el entrenamiento usa aumento de imagen (color, nitidez, rotación ±5°, traslación ±5°), batch efectivo de 256 (32×8), 5.000 pasos (unas 95 épocas sobre los datos), learning rate cosine con máximo 4e-5 (1e-5 en el codificador de imagen), warmup de 100 pasos y gradient clipping de 10. El horizonte de acción es de 100 pasos y la inferencia predice en bloques de 50 (`n_action_steps=50`).

SmolVLA parte de `lerobot/smolvla_base`, congela el codificador visual y entrena solo el experto de acción durante 1.000 pasos con batch 256 (128×2), learning rate máximo 1e-4 cosine y horizonte de 50. Recibe una instrucción en lenguaje natural que identifica la caja (cuatro frases distintas) en lugar de un one-hot. La profundidad se estima en tiempo de ejecución con MoGe-2 ViT-B (1.200 tokens, rango 0,69–2,46 m, escala de grises donde lo cercano es blanco) y solo se recalcula en los fotogramas que la política predice de nuevo, con un coste de 31–46 ms por imagen en una RTX A6000. La variante G (inserción) se entrena reproduciendo al revés las 16 demostraciones de extracción, invirtiendo vídeos, articulaciones y corrientes y desplazando la acción 6 fotogramas para conservar el desfase líder-seguidor de 3 fotogramas.

## Capacidades

- Generación de trayectorias de acción de 6 grados de libertad (5 articulaciones más gripper) a partir de dos vistas de cámara y estado propioceptivo.
- Condicionamiento por número de caja mediante one-hot en el vector de estado (variantes B, E, F, G) o mediante instrucción en lenguaje natural (SmolVLA).
- Uso opcional de profundidad monocular estimada al vuelo con MoGe-2 para desambiguar cajas con la misma vista inicial.
- Uso opcional de corriente del gripper como señal de contacto (variantes C y E).
- Ejecución de tareas de extracción y de inserción (esta última aprendida por reproducción inversa).
- No soporta tool calling, agentes multi-paso ni capacidades multilingües: es una política cerrada a una tarea y un entorno.
- Inferencia sobre GPU (cuda) con LeRobot 0.4.4 y robots Dynamixel.

## Casos de uso

- Investigación en imitación visomotora: el repositorio sirve como banco de comparación controlada entre variantes de entrada (estado, one-hot, corriente, profundidad) manteniendo datos y presupuesto de entrenamiento, lo que permite aislar el efecto de cada modalidad.
- Manipulación de estanterías en almacén: la variante E (top + depth + wrist + estado 11) extrae cajas de cuatro posiciones distintas con una sola política, útil en picking de huecos con oclusión parcial.
- Prototipado de políticas con profundidad barata: el pipeline MoGe-2 demuestra cómo añadir depth monocular a un ACT sin cámara estéreo, con coste medido de 31–46 ms por fotograma en A6000.
- Evaluación de VLA ligeros frente a ACT: SmolVLA con 500M de parámetros y solo 1.000 pasos permite comparar condicionamiento por lenguaje frente a one-hot en la misma tarea y hardware.
- Tareas de inserción y colocación: la variante G, entrenada por reproducción inversa, sirve para estudiar si el data augmentation temporal (vídeo al revés) es suficiente para aprender colocación sin demostraciones específicas.
- Reproducción de experimentos de robótica: el repositorio incluye `training/` con scripts (`make_datasets.sh`, `train_act.sh`, `train_smolvla.sh`, `reverse_episodes.py`) y `infer.sh` para desplegar sobre el robot real, lo que facilita replicar el setup en un laboratorio con un OMX y Dynamixel.
- Docencia en robótica de aprendizaje: los 45 checkpoints etiquetados por número y paso permiten estudiar curvas de aprendizaje y el efecto del número de pasos (1.000 a 5.000) sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la variante E (ACT, 5.000 pasos) fue la mejor en pruebas físicas sobre 35 demostraciones, pero señala que las tasas de éxito se registrarán tras las pruebas y no aporta cifras.

## Requisitos de hardware

- GPU con CUDA obligatoria para la inferencia (`infer.sh` ejecuta todo en cuda).
- VRAM estimada: no disponible. Los checkpoints ACT con ResNet18 son pequeños, pero el repositorio completo ocupa 16,3 GB; SmolVLA parte de un modelo de 500M de parámetros.
- GPU de referencia del autor: RTX A6000, donde MoGe-2 ViT-B tarda 31–46 ms por mapa de profundidad a 1.200 tokens.
- Cabe previsiblemente en GPU de consumo (RTX 4090, 3090, 4080) por el tamaño reducido de ACT, aunque no hay mediciones publicadas de VRAM ni de throughput.
- Despliegue mediante LeRobot 0.4.4 (`pip install "lerobot[dynamixel]==0.4.4"` y `lerobot[smolvla]`), con scripts `infer.sh`, `inference.sh` e `inference_smolvla.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Dependencias adicionales para profundidad: `opencv-python-headless`, `scipy`, `trimesh` y MoGe instalado desde GitHub con `--no-deps`.
- Latencia: la política ACT predice cada 50 fotogramas (unos 1,7 s a 30 fps); la duración de ejecución por defecto es de 60 s (las demostraciones duran 23–41 s).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT de este repo (variantes A–G) | no disponible (ResNet18 + transformer) | top + wrist (+ depth, estado 6–11) | chunk 100, predice cada 50 | Apache 2.0 | Hugging Face, 45 checkpoints |
| SmolVLA de este repo (26–35) | ~500M (base SmolVLM2-500M) | top + wrist + instrucción | chunk 50 | Apache 2.0 | Hugging Face, 10 checkpoints |
| `lerobot/smolvla_base` | ~500M | visión + instrucción | no disponible | no disponible en la información | Hugging Face (referencia del autor) |
| ACT original (paper Zhao et al.) | no disponible | visión + estado | chunking | no disponible en la información | Repositorio público (no citado en la información) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política de tarea única: solo extrae o inserta cajas en una estantería de dos columnas concreta; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Las variantes sin número de caja (A, C, D) no pueden distinguir las cajas 1, 3 y 4, que comparten vista inicial; el autor lo advierte explícitamente.
- La variante G se entrena con vídeo invertido y no con demostraciones reales de inserción; la fricción y los enganches al empujar la caja pueden diferir del entrenamiento y requieren validación física.
- La variante G espera empezar cerca del pinky con la caja ya colocada; arrancar desde la pose home es una situación no vista en entrenamiento.
- La variante F se entrenó interrumpidamente por un fallo de servidor y se reanudó desde el checkpoint de 4.000 pasos con `--resume=true`; puede haber diferencias sutiles frente a un entrenamiento continuo.
- No hay tasas de éxito publicadas; la afirmación de que E es la mejor se basa en observación cualitativa sobre 35 demostraciones.
- La profundidad se estima en tiempo de ejecución y solo en los fotogramas que la política predice; en el resto se guarda el último mapa, lo que puede introducir desajustes si el entorno cambia entre predicciones.
- El repositorio no documenta sesgos sociales ni evaluación multilingüe porque no es un modelo de lenguaje; el riesgo principal es de sobreajuste al entorno de recogida y a la iluminación de las demostraciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de robustez ni de seguridad física; cualquier despliegue real requiere supervisión y parada de emergencia.
- El tamaño del repo (16,3 GB) y la necesidad de descargar pesos adicionales de MoGe y SmolVLM2 en el primer arranque complican el despliegue en entornos sin internet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sungah/omx_1031_act_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/Sungah/omx_1031_JH_v1_success
- Pesos de profundidad MoGe-2 ViT-B: https://huggingface.co/Ruicheng/moge-2-vitb-normal
- Repositorio de MoGe: https://github.com/microsoft/MoGe
- Utilidades 3D de MoGe: https://github.com/EasternJournalist/utils3d
- Modelo base de SmolVLA: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Librería LeRobot: https://github.com/huggingface/lerobot
