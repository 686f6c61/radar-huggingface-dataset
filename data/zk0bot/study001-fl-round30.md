# zk0bot/study001-fl-round30

## Resumen

`zk0bot/study001-fl-round30` es el checkpoint final (ronda 30) del brazo federado del Study 001, un experimento de aprendizaje federado sobre SmolVLA. SmolVLA es una política visión-lenguaje-acción (VLA) de tamaño compacto desarrollada por Hugging Face en el ecosistema LeRobot, orientada a control robótico de extremo a extremo. El modelo parte de `lerobot/smolvla_base` y se entrenó de forma federada sobre 5 clientes (uno por tarea) durante 30 rondas con el algoritmo FedProx, sin centralizar los datos de entrenamiento en ningún momento.

El artefacto tiene 450.046.176 parámetros (unos 450 M) y se distribuye en formato `safetensors` (1.197.789.224 bytes), empaquetado con los ficheros de procesador y tokenizador propios de LeRobot. El repositorio incluye además `metrics.json` con el registro ronda a ronda del entrenamiento federado, cuyas pérdidas finales por cliente quedan en el rango 0,176–0,422 (mediana 0,222).

Es relevante por dos motivos: primero, documenta un flujo real de entrenamiento federado de un VLA con FedProx (mu=0,1 fijo) sobre un sustrato Flower serializado; segundo, sirve como referencia reproducible para quien quiera replicar o comparar entrenamiento descentralizado de políticas robóticas. Conviene subrayar que se trata de un artefacto de estudio y copia de seguridad de checkpoint, no del modelo zk0 publicado (que es `ivelin/zk0-smolvla-fl`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción sobre `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `metrics.json`, procesador y `tokenizer/` |
| Libreria | lerobot |
| Tamano del repo | 1,3 GB |
| SHA256 de pesos (local, pre-subida) | 5b1cbf290b8b4beeeb9a77473f0d03c0e3ffce8c038b7aab56bc6795fc7a84b4 |

## Arquitectura y entrenamiento

El modelo es un SmolVLA, es decir, una política VLA compacta del ecosistema LeRobot que combina un codificador visual, un componente lingüístico y una cabeza de acciones para producir comandos motores directamente a partir de observaciones e instrucciones en lenguaje natural. El checkpoint se inicializa desde `lerobot/smolvla_base` y conserva el empaquetado de LeRobot (procesador y tokenizador incluidos). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al tratarse de una política de control, el entrenamiento es de imitación supervisada sobre demostraciones, no de alineación lingüística.

El entrenamiento fue federado: 30 rondas × 5 clientes × 100 pasos por ronda, con FedProx y mu=0,1 fijo, sobre un sustrato Flower serializado. El preprocesador D-9 se empaquetó con el modelo (hash de estadísticas `a0455b5b...`), lo que garantiza que la normalización de observaciones y acciones viaja junto a los pesos. Las pérdidas finales por cliente (0,176–0,422, mediana 0,222) indican convergencia razonable pero con dispersión entre tareas, esperable al haber un cliente por tarea. La evaluación queda pendiente según la model card, por lo que no se emite ninguna afirmación de capacidad sobre este artefacto.

## Capacidades

- Control robótico visión-lenguaje-acción: genera acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural, siguiendo el paradigma SmolVLA.
- Ejecución de tareas de manipulación: el entrenamiento federado se organizó con un cliente por tarea, por lo que el checkpoint integra cinco flujos de tarea distintos.
- Procesamiento multimodal: entrada visual más instrucción textual, salida de acciones continuas.
- Empaquetado LeRobot: incluye procesador y tokenizador, lo que permite cargarlo con la librería `lerobot` sin pasos adicionales de normalización.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking ni audio.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la model card).

## Casos de uso

- Investigación en aprendizaje federado: el repositorio sirve como checkpoint de referencia para reproducir el Study 001 y comparar la convergencia de FedProx con mu=0,1 frente a entrenamiento centralizado (`zk0bot/study001-centralized-cexp`), usando `metrics.json` como registro ronda a ronda.
- Control de robots manipuladores en laboratorio: cargar la política con LeRobot y evaluar su comportamiento en las cinco tareas del estudio, aprovechando que el preprocesador D-9 va empaquetado y evita desajustes de normalización.
- Baseline para entrenamiento descentralizado: usar estos pesos como punto de partida para nuevas rondas federadas o para comparar variantes de agregación (FedAvg, FedProx con otros mu) sobre el mismo sustrato Flower.
- Docencia y divulgación: ejemplo completo y de tamaño manejable (450 M parámetros, 1,3 GB) para explicar un pipeline federado de extremo a extremo, desde la serialización de clientes hasta el checkpoint final.
- Auditoría de artefactos de ML: el SHA256 de los pesos y el registro de métricas permiten verificar integridad y trazabilidad del entrenamiento en entornos con requisitos de reproducibilidad.
- Pruebas de integración de LeRobot: validar el pipeline de carga, preprocesado y ejecución de políticas SmolVLA en una DGX Spark u otro nodo con GPU antes de desplegar el modelo publicado `ivelin/zk0-smolvla-fl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación está pendiente y que este artefacto no emite ninguna afirmación de capacidad. Los únicos datos numéricos son las pérdidas de entrenamiento federado del último ronda: rango 0,176–0,422 y mediana 0,222.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 450 M parámetros, en fp32 los pesos ocupan aproximadamente 1,8 GB y en fp16 unos 0,9 GB; a ello hay que sumar el codificador visual y los buffers de inferencia, por lo que un presupuesto de 4–8 GB de VRAM es una estimación prudente, no un dato del autor.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una DGX Spark según la ruta local indicada en la model card; para inferencia, cualquier GPU con al menos 8 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), aunque no hay confirmación oficial.
- Opciones de despliegue: la vía natural es la librería `lerobot` con el procesador y tokenizador incluidos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zk0bot/study001-fl-round30` | 450 M | no disponible | SmolVLA federado (FedProx) | apache-2.0 | Hugging Face, 73 descargas |
| `lerobot/smolvla_base` | no disponible en la información | no disponible | SmolVLA base | no disponible en la información | Hugging Face (modelo de partida) |
| `zk0bot/study001-centralized-cexp` | no disponible en la información | no disponible | SmolVLA centralizado (contraparte del estudio) | no disponible en la información | Hugging Face |
| `ivelin/zk0-smolvla-fl` | no disponible en la información | no disponible | SmolVLA federado (modelo publicado) | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de estudio, no modelo de producción: la model card lo califica explícitamente como copia de seguridad de checkpoint y aclara que el modelo zk0 publicado es `ivelin/zk0-smolvla-fl`.
- Evaluación pendiente: no hay resultados de evaluación ni afirmaciones de capacidad; no debe asumirse un rendimiento concreto en ninguna tarea.
- Dispersión entre clientes: las pérdidas finales varían entre 0,176 y 0,422, lo que sugiere un ajuste desigual entre las cinco tareas.
- Sesgos: no documentados, pero al entrenarse con demostraciones robóticas, heredará los sesgos de distribución, iluminación, objetos y entornos presentes en esos datos.
- Riesgo de alucinación: en políticas VLA el riesgo equivalente es la generación de acciones no válidas o fuera de distribución ante observaciones novedosas; no hay datos que lo cuantifiquen.
- Idiomas y contexto: no declarados; no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Licencia apache-2.0: permite uso comercial y modificación con atribución, pero el estado de artefacto sin evaluar desaconseja su uso en producción.
- Sin garantías de integridad más allá del SHA256 local indicado; conviene verificar el hash tras la descarga.

## Enlaces

- Repositorio del modelo: https://huggingface.co/zk0bot/study001-fl-round30
- Contraparte centralizada: https://huggingface.co/zk0bot/study001-centralized-cexp
- Modelo zk0 publicado: https://huggingface.co/ivelin/zk0-smolvla-fl
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Librería LeRobot: https://github.com/huggingface/lerobot
