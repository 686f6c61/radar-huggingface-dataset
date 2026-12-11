# so101-team/act_160_aruco_clean

## Resumen

`act_160_aruco_clean` es una política de control robótico basada en ACT (Action Chunking with Transformers) entrenada por el equipo `so101-team` para el brazo manipulador SO-101. No se trata de un modelo de lenguaje: es un modelo de imitación que traduce observaciones visuales (una cámara frontal de 640×480) en secuencias de acciones de bajo nivel para ejecutar una tarea concreta de pick-and-place. Con 51.668.614 parámetros, es un modelo compacto pensado para inferencia en tiempo real a 30 fps.

El modelo resuelve una única tarea: recoger un cubo y colocarlo en una caja. Para ello se entrenó sobre el dataset `so101-team/pick_place_merged_160_aruco_new`, compuesto por 160 episodios a 30 fps con una sola cámara. Un aspecto diferencial es el preprocesado de imagen: las observaciones se corrigen mediante una transformación de perspectiva con marcadores ArUco (vista cenital) y se aplica una máscara en escala de grises que aísla el cubo y la caja, reduciendo la variabilidad visual irrelevante.

Es relevante para quienes trabajan en robótica de manipulación con el ecosistema LeRobot, ya que demuestra un pipeline completo de entrenamiento de políticas ACT con preprocesado geométrico explícito. La licencia no está declarada en la información disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Entrada sensorial | 1 cámara (`observation.images.front`, 640×480) |
| Frecuencia de datos | 30 fps |
| Pasos de entrenamiento | 200.000 (batch size 8) |
| Checkpoints | cada 20.000 pasos (`020000/` a `200000/`) |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que predice *chunks* de acciones futuras (varias acciones consecutivas por inferencia) en lugar de una sola acción por paso, lo que mejora la estabilidad y reduce el error acumulado en tareas de manipulación. El modelo consume la imagen de la cámara frontal y produce comandos de control para el brazo SO-101. Se entrenó con `--policy.type=act` durante 200.000 pasos con batch size 8, guardando checkpoints cada 20.000 pasos; el directorio raíz contiene el modelo final.

El entrenamiento se realizó sobre un subconjunto de los 160 episodios del dataset (la lista exacta está en `train_episodes_160_new.txt`), a 30 fps y con una única vista de cámara. La innovación técnica destacable no está en la arquitectura sino en el preprocesado: corrección de perspectiva mediante ArUco para obtener una vista cenital consistente y una máscara en escala de grises que conserva únicamente la región circular del cubo y el rectángulo de la caja. No se documenta uso de RLHF, DPO ni datos adicionales.

## Capacidades

- Control robótico de pick-and-place: recoger un cubo y depositarlo en una caja (`Pick up the cube and place it in the box`).
- Predicción de chunks de acciones para el brazo SO-101 a partir de una imagen de cámara.
- Procesamiento de observaciones visuales de 640×480 con preprocesado ArUco y máscara de grises.
- Inferencia en tiempo real compatible con el ecosistema LeRobot.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni agentes conversacionales.
- No tiene capacidades multilingües, de visión general, audio ni modo de razonamiento.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un cubo y colocarlo en una caja sobre el brazo SO-101, adecuado para prototipos de manipulación de bajo coste.
- Reproducción de experimentos de imitación: sirve como referencia de un pipeline ACT completo (dataset, entrenamiento, checkpoints) para investigadores que comparan políticas de imitación.
- Base para fine-tuning en tareas similares: al ser compacto (51,7 M de parámetros), puede reentrenarse sobre nuevos datasets con el mismo formato y preprocesado.
- Validación de preprocesado geométrico: útil para estudiar el efecto de la corrección ArUco y las máscaras de grises en la robustez de la política frente a cambios de iluminación o posición.
- Docencia en robótica: ejemplo didáctico de entrenamiento de políticas con LeRobot, desde la captura de episodios hasta el despliegue.
- Benchmark interno de manipulación: punto de partida para medir tasas de éxito en tareas de agarre y colocación con el SO-101 antes de introducir mejoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos en safetensors, el modelo es muy ligero y cabe holgadamente en GPUs de consumo (estimación orientativa por debajo de 1 GB en precisión completa, sin contar buffers de preprocesado).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; para tiempo real a 30 fps basta con una GPU de gama media o incluso CPU, aunque no se documentan latencias medidas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX o equivalente.
- Opciones de despliegue: LeRobot con `--policy.path=so101-team/act_160_aruco_clean`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_160_aruco_clean | 51,7 M | no aplica | Pick-and-place SO-101 | no disponible | Hugging Face (LeRobot) |
| Otras políticas ACT de LeRobot | no disponible | no aplica | Manipulación genérica | variable | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación | variable | Hugging Face |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de tarea única: solo ejecuta el pick-and-place para el que fue entrenado; no generaliza a otras tareas ni objetos.
- Dependencia estricta del preprocesado: la inferencia exige aplicar la misma corrección ArUco y máscara de grises que en entrenamiento; sin ellas el rendimiento se degrada.
- Una sola cámara: no usa información de profundidad ni vistas adicionales, lo que limita la robustez ante oclusiones.
- Riesgo de sobreajuste al entorno: entrenado con 160 episodios en un entorno concreto; cambios de iluminación, fondo o posición pueden provocar fallos.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Sin datos de benchmarks ni de tasa de éxito: no hay evidencia publicada de su rendimiento real.
- Sin soporte de lenguaje, tool calling ni agentes: no es adecuado para tareas conversacionales o de razonamiento simbólico.
- Sesgos conocidos: no documentados, pero al ser un modelo de imitación hereda los sesgos de las demostraciones humanas del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/so101-team/act_160_aruco_clean
- Dataset de entrenamiento: https://huggingface.co/datasets/so101-team/pick_place_merged_160_aruco_new
- LeRobot (librería): https://github.com/huggingface/lerobot
- Paper de ACT (Action Chunking with Transformers): no disponible en la informacion proporcionada
