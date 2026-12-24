# nvidia/scenefields

## Resumen

SceneFields (scenefields-model-v1) es un modelo de percepción compartida para robótica desarrollado por NVIDIA, presentado en el trabajo "SceneFields: Fast Scene Representation for Robotic Manipulation". Resuelve una tarea de percepción multi-salida: a partir de un par estéreo rectificado, estima disparidad (profundidad), detecta y segmenta objetos por instancia y detecta y segmenta el robot, todo con un único backbone compartido CNN–Transformer y un número reducido de parámetros (11,96 M).

Su relevancia actual radica en que unifica en un solo modelo lo que habitualmente son varias redes independientes (estereoscopía densa, detección y segmentación de instancias, y segmentación del robot), lo que reduce coste computacional y latencia en pipelines de percepción y mapeo robótico. Combinado con la calibración de cámara (intrínsecos y línea base estéreo), permite generar mapas 3D métricos calibrados a partir de imágenes estéreo, una capacidad clave para manipulación robótica.

El modelo procesa imágenes RGB estéreo sincronizadas y rectificadas de 1280 × 720 píxeles, no maneja texto ni tokenización, y se distribuye bajo la NVIDIA Open Model License con uso comercial permitido. El repositorio no contiene pesos en el momento de la consulta (tamaño 0,0 GB) y no tiene descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: CNN + Transformer con refinamiento estéreo mediante GRU convolucional |
| Parametros totales | 11,96 M (1,1957133 × 10^7) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; sin tokenización de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Checkpoint PyTorch (safetensors no indicado); runtime TensorRT |
| Entrada | Par de imágenes RGB estéreo rectificadas, tensor B × 3 × H × W, resolución 1280 × 720, píxeles escalados a [0,1]; máscara opcional de prior del robot B × (H/2) × (W/2) |
| Salidas | Mapa de disparidad/profundidad (disparidad en píxeles, profundidad calibrada en metros), cajas normalizadas [x_min, y_min, x_max, y_max] con confianza, máscaras de instancia (ROI 56 × 56) y máscara de robot (ROI 256 × 256) |
| Capacidad de detección | Hasta 24 instancias de objeto y una ROI de robot por imagen |
| Runtime | TensorRT; clase `SharedPredictor` en Python con dispositivo CUDA |
| Hardware compatible | NVIDIA Ampere, Hopper, Blackwell, Lovelace y Jetson |
| Sistemas operativos | Linux y Linux 4 Tegra |

## Arquitectura y entrenamiento

SceneFields v1 utiliza un backbone compartido de tipo CNN–Transformer que procesa el par estéreo de imágenes. Las características de la imagen izquierda alimentan un adaptador RGB superficial y una rama de segmentación, mientras que el backbone común soporta la estimación de disparidad con refinamiento iterativo mediante un GRU convolucional. La detección de objetos y de robot sigue un esquema estilo CenterNet (selección de pico central, filtrado por confianza y top-K sin NMS basado en IoU) y la segmentación se realiza con decodificadores de región de interés (ROI). El modelo incorpora nueve cabeceras de robot ("robot heads") y está pensado para integrarse en pipelines de percepción y mapeo.

El modelo trabaja con imágenes estéreo sincronizadas y rectificadas de 1280 × 720; opcionalmente acepta una máscara binaria de prior del robot (soporte de esferas proyectadas del robot) de tamaño B × (H/2) × (W/2). Para convertir la disparidad predicha en profundidad métrica se requieren los intrínsecos de la cámara y la línea base estéreo en metros, calibración que debe coincidir con la resolución procesada. La posprocesado incluye selección de pico central, filtrado por confianza, selección top-K sin NMS por IoU, conversión sigmoide de logits de máscara y remuestreo espacial a coordenadas de imagen completa.

No se dispone de información detallada sobre los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre datos de evaluación, ya que la model card se corta en la sección "Training, Testing, and Evaluation Datasets" en el material disponible. El modelo procesa pares estéreo de forma independiente para aplicaciones de vídeo, sin ventana de contexto temporal ni salida en streaming de tokens. Está optimizado para ejecutarse en sistemas acelerados por GPU NVIDIA mediante CUDA y TensorRT.

## Capacidades

- Estimación de disparidad estéreo y generación de mapas de profundidad calibrados en metros a partir de pares RGB rectificados.
- Detección de objetos con cajas normalizadas [x_min, y_min, x_max, y_max] y puntuaciones de confianza, estilo CenterNet.
- Segmentación de instancias de objetos hasta 24 instancias por imagen (máscaras ROI 56 × 56).
- Detección y segmentación del robot con una ROI por imagen (máscara 256 × 256).
- Percepción multi-salida con backbone compartido, reduciendo el coste frente a pipelines con modelos separados.
- Integración en pipelines de percepción y mapeo robótico para generar mapas 3D métricos calibrados.
- Procesamiento de vídeo mediante pares estéreo independientes (sin contexto temporal).
- Prior opcional del robot mediante máscara binaria de soporte de esferas proyectadas.
- No soporta texto ni tokenización; no aplica tool calling, agentes ni capacidades multilingües.

## Casos de uso

- **Percepción de manipulación robótica**: el modelo, a partir de imágenes estéreo de una cámara montada en el robot, genera profundidad métrica y segmentación de objetos y del robot, habilitando localización 3D de objetos de interés para planificación de agarre.
- **Mapeo 3D calibrado**: convirtiendo la disparidad en profundidad métrica con los intrínsecos y la línea base de la cámara, se construyen mapas 3D de escena que alimentan navegación y planificación de movimiento.
- **Segmentación de instancias en escenas de robot**: la detección y segmentación de hasta 24 objetos por imagen permite identificar y separar objetos individuales en el espacio de trabajo, útil para tareas de clasificación y ordenación.
- **Monitorización de vídeo en tiempo real**: al procesar pares estéreo independientes, el modelo se integra en flujos de vídeo para percepción robótica continua, con despliegue optimizado con TensorRT en GPU Ampere, Hopper o Jetson.
- **Detección y segmentación del robot**: las cabeceras dedicadas y el prior opcional del robot permiten separar el robot de los objetos manipulados, útil en entornos colaborativos o para seguimiento de la pose relativa.
- **Despliegue en plataformas embebidas Jetson**: la compatibilidad con NVIDIA Jetson y Linux 4 Tegra facilita el despliegue en robots con hardware embebido NVIDIA, aprovechando el runtime TensorRT.
- **Generación de datasets de percepción**: las salidas de disparidad, detección y segmentación pueden usarse para etiquetado automático de escenas robóticas en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 11,96 M de parámetros, el footprint de pesos es reducido, pero no se detallan valores medidos de memoria.
- GPU recomendadas: el modelo está optimizado para NVIDIA Ampere, Hopper, Blackwell, Lovelace y Jetson con aceleración CUDA/TensorRT.
- Otras GPUs consumer: no se indica compatibilidad específica con GPUs RTX consumer; solo se listan las microarquitecturas NVIDIA mencionadas.
- Opciones de despliegue: clase `SharedPredictor` de Python con CUDA y runtime TensorRT; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponibles.
- Sistemas operativos soportados: Linux y Linux 4 Tegra.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad en el material |
|---|---|---|---|---|
| SceneFields v1 | 11,96 M | Disparidad estéreo, detección y segmentación de objetos y robot | NVIDIA Open Model License | Repositorio HF; sin pesos publicados en el momento de la consulta |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; el entrenamiento se realiza sobre imágenes, por lo que podría heredar sesgos de los datasets de visión usados, no especificados.
- Riesgo de alucinación (detección incorrecta de objetos o disparidad errónea): no cuantificado; la model card indica que la integración requiere pruebas adicionales con datos específicos del caso de uso siguiendo la metodología V-model.
- Requiere calibración de cámara (intrínsecos y línea base estéreo en metros) coincidente con la resolución procesada para obtener profundidad métrica correcta.
- Resolución de entrada fija de 1280 × 720; el modelo es de visión y no procesa texto ni datos tabulares de entrada.
- Salida sin contexto temporal: el vídeo se procesa como pares estéreo independientes.
- Capacidad limitada a 24 instancias de objeto y una ROI de robot por imagen.
- Licencia: NVIDIA Open Model License permite uso comercial y no comercial; conviene revisar los términos concretos del enlace de licencia antes de producción.
- El repositorio Hugging Face muestra 0,0 GB y 0 descargas en la información disponible, por lo que no se confirma la disponibilidad pública de los pesos.
- Optimizado para hardware NVIDIA CUDA/TensorRT; el rendimiento en CPU u otras aceleradoras no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nvidia/scenefields
- Paper: https://huggingface.co/papers/2612.23382
- Código: https://github.com/nvlabs/scenefields
- Página de investigación: https://research.nvidia.com/labs/lpr/scenefields/
- Licencia NVIDIA Open Model License: https://www.nvidia.com/content/dam/en-zz/Solutions/license-agreements/enterprise-software/nvidia-open-model-license-agreements-24-10-2025.pdf
