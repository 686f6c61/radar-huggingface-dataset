# taewonkoo/ACT-Real-World

## Resumen

ACT-Real-World es un repositorio de tres checkpoints de política robótica basadas en Action Chunking Transformer (ACT), publicado por el usuario taewonkoo y empaquetado con la librería LeRobot de Hugging Face. No es un modelo de lenguaje, sino un conjunto de políticas de imitación entrenadas para manipulación física de cubos en un entorno real: recoger y colocar, empujar y apilar.

Cada política se entrenó sobre un dataset propio de demostraciones teleoperadas (50, 50 y 51 episodios respectivamente, 151 en total), con imágenes RGB frontal y cenital a 640 × 480 y un estado del robot de seis dimensiones a 30 fps. El backbone es una ResNet-18 y cada checkpoint ocupa unos 197 MiB, con un total de repositorio de 0,6 GB.

Su relevancia es acotada pero clara: es un ejemplo reproducible y ligero de entrenamiento de políticas de imitación con ACT sobre hardware real, con todos los artefactos de configuración, normalización y registro de entrenamiento incluidos. Resulta útil para desarrolladores de robótica que quieran inspeccionar o reutilizar el pipeline completo de LeRobot 0.4.4, no como un modelo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) con backbone ResNet-18 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación basada en imágenes RGB más estado de 6 dimensiones |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación que predice bloques (chunks) de acciones futuras en lugar de una sola acción por paso, lo que reduce el error de composición en tareas de manipulación. En este repositorio cada política usa un backbone ResNet-18 sobre dos cámaras RGB (frontal y cenital) a 640 × 480, más un vector de estado del robot de seis dimensiones. La configuración de entrenamiento indica batch size 8, learning rate 0,00001, chunk de 60 acciones y ensamblado temporal (temporal ensembling) con coeficiente 0,01. En inferencia se selecciona una acción de seis dimensiones por paso.

Los datos de entrenamiento son demostraciones reales a 30 fps: pick_and_place con 50 episodios y 16.499 frames (25.000 pasos), push_cube con 50 episodios y 18.445 frames (20.000 pasos) y stack_cube con 51 episodios y 17.674 frames (25.000 pasos). No se documenta uso de RLHF, DPO ni ajuste por preferencias; el paradigma es exclusivamente aprendizaje por imitación supervisada. El repositorio incluye historiales de entrenamiento, exportaciones de W&B y un índice de sesiones que cubre tres sesiones principales y cuatro de prueba.

## Capacidades

- Generación de secuencias de acciones robóticas de seis dimensiones a partir de observaciones visuales y del estado del robot.
- Manipulación física de cubos en tres tareas concretas: pick and place, push cube y stack cube.
- Predicción de chunks de 60 acciones con ensamblado temporal para suavizar la ejecución.
- Procesamiento de dos flujos de imagen RGB simultáneos (frontal y cenital) a 640 × 480.
- Integración nativa con LeRobot 0.4.4 mediante carpetas de política autocontenidas (pesos, configuración, normalización).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de procesamiento de audio o vídeo más allá de los frames RGB de entrada.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, ajustar hiperparámetros o validar pipelines de LeRobot con datos reales.
- Reentrenamiento con datos propios: las carpetas de política incluyen configuración y procesadores de normalización, de modo que se pueden adaptar a nuevas tareas de manipulación cambiando el dataset y reutilizando la receta.
- Prototipado de robots de escritorio: con checkpoints de 197 MiB y backbone ResNet-18, el modelo cabe en GPU de consumo y permite ciclos de iteración rápidos en laboratorio.
- Evaluación de pipelines de datos robóticos: los scripts de inspección de dataset y los informes de integridad permiten auditar la calidad de las demostraciones antes de entrenar.
- Benchmark interno de manipulación: las tres tareas (pick and place, push, stack) cubren habilidades progresivas y sirven como batería mínima para medir políticas candidatas.
- Docencia y formación: el repositorio documenta el entorno de Windows con CUDA, dependencias y autenticación, lo que facilita reproducir el flujo completo en un curso de robótica.
- Integración en celdas de pick and place controladas: con la cámara y la calibración adecuadas, la política de pick_and_place puede ejecutar ciclos repetitivos de recogida y colocación en un entorno fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las tasas de éxito físicas sobre robot no se midieron; la verificación realizada consistió en cargar los tres modelos con coincidencia estricta de tensores y comprobar que producen acciones finitas de seis dimensiones sobre entradas sintéticas en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con backbone ResNet-18 y checkpoints de 197 MiB, la huella es del orden de cientos de MB a 1-2 GB según el tamaño de lote y los buffers de imagen 640 × 480.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA es suficiente por el tamaño del modelo. La documentación de entorno menciona Windows y CUDA.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 como vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La model card solo confirma una comprobación en CPU con entradas sintéticas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACT-Real-World (taewonkoo) | Política ACT, ResNet-18, 3 tareas | no disponible (checkpoint ~197 MiB) | no aplica | Sin tasas de éxito medidas | no disponible | Hugging Face, lerobot |
| Políticas ACT de LeRobot (referencia oficial) | Política ACT | no disponible | no aplica | Depende del dataset | Apache 2.0 (según repositorio LeRobot) | GitHub y Hugging Face |
| Diffusion Policy (referencia) | Política por difusión | no disponible | no aplica | No comparable sin datos | no disponible | Repositorios académicos |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa no es posible con la información disponible: no hay métricas de éxito ni recuento de parámetros publicados para este repositorio.

## Limitaciones y advertencias

- No se han medido tasas de éxito físicas sobre robot; la única verificación publicada es numérica en CPU con entradas sintéticas.
- La licencia no está declarada, por lo que el uso comercial queda sin cobertura explícita y requiere consulta al autor.
- El modelo está especializado en tres tareas concretas de manipulación de cubos; no generaliza a otras tareas sin reentrenamiento.
- Requiere verificar la disposición de cámaras, el orden de articulaciones, la calibración y los límites de acción antes de cualquier evaluación en hardware.
- El informe de integridad del dataset solo cubre push_cube; pick_and_place y stack_cube carecen de informe equivalente en el archivo.
- Los scripts de inspección contienen rutas de Windows originales y deben ajustarse antes de ejecutarse en otra máquina.
- La sesión original de push_cube registró un error HTTP 401 al publicar tras el paso 20.000; el checkpoint final se guardó y verificó, pero conviene tenerlo en cuenta al reproducir el entrenamiento.
- Riesgo de alucinación en el sentido habitual no aplica, pero sí existe riesgo de acciones erróneas o inestables fuera de la distribución de las demostraciones.
- No se incluyen pesos intermedios ni estados de optimizador, lo que limita la reanudación del entrenamiento desde checkpoints intermedios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/taewonkoo/ACT-Real-World
- Checkpoint pick and place: https://huggingface.co/taewonkoo/ACT-Real-World/tree/main/models/pick_and_place_step_25000
- Checkpoint push cube: https://huggingface.co/taewonkoo/ACT-Real-World/tree/main/models/push_cube_step_20000
- Checkpoint stack cube: https://huggingface.co/taewonkoo/ACT-Real-World/tree/main/models/stack_cube_step_25000
- Dataset pick_and_place: https://huggingface.co/datasets/taewonkoo/pick_and_place
- Dataset push_cube: https://huggingface.co/datasets/taewonkoo/push_cube
- Dataset stack-cube: https://huggingface.co/datasets/taewonkoo/stack-cube
- Documentación de entorno (coreano): https://huggingface.co/taewonkoo/ACT-Real-World/blob/main/docs/SETUP_LEROBOT_ACT_ENV.md
- Script de inspección de dataset: https://huggingface.co/taewonkoo/ACT-Real-World/blob/main/code/inspect_dataset.py
- Informe de integridad de Push Cube: https://huggingface.co/taewonkoo/ACT-Real-World/blob/main/reports/dataset_integrity.json
- Índice de modelos: https://huggingface.co/taewonkoo/ACT-Real-World/blob/main/records/models.csv
- Índice de sesiones: https://huggingface.co/taewonkoo/ACT-Real-World/blob/main/records/runs.csv
- Historial de entrenamiento: https://huggingface.co/taewonkoo/ACT-Real-World/blob/main/records/training-history.csv
- Exportaciones de W&B: https://huggingface.co/taewonkoo/ACT-Real-World/tree/main/records/wandb
- Sumas SHA256: https://huggingface.co/taewonkoo/ACT-Real-World/blob/main/SHA256SUMS
- Repositorio LeRobot: https://github.com/huggingface/lerobot
