# onecanvas/OneCanvas-Qwen3-VL-2B

## Resumen

OneCanvas-Qwen3-VL-2B es un modelo de visión-lenguaje especializado en comprensión de escenas 3D, desarrollado por Bartłomiej Baranowski (TU Munich), Dave Zhenyu Chen (Huawei) y Matthias Nießner (TU Munich). Se construye sobre el backbone Qwen3-VL-2B-Instruct afinado mediante LoRA en dos etapas, y resuelve el problema de responder preguntas sobre una escena tridimensional a partir de vistas RGB-D con pose conocida. Su innovación central es la reproyección panorámica: cada parche de imagen se eleva al punto 3D desde el que fue observado y se distribuye sobre un único lienzo equirectangular visto desde un punto de vista elegido, que el modelo lee junto a la pregunta.

El modelo está pensado para GPUs modestas: con 2.127 millones de parámetros (2B) y un repo de 5,0 GB, ofrece una alternativa al hermano OneCanvas-Qwen3-VL-8B con un coste de inferencia sustancialmente menor, a cambio de una caída moderada de precisión (SQA3D 59,76 EM@1 frente a 65,53 del 8B). Emplea un extractor de características congelado, incrusta posición angular e índice de fotograma en el MRoPE del backbone y añade una pequeña embedding aprendida para coordenadas 3D métricas; solo se entrenan los adaptadores LoRA y esa embedding.

El trabajo se presenta en NeurIPS 2026 (Spotlight) y se publica con licencia MIT, código de inferencia propio y checkpoints de ambas etapas de entrenamiento. Es relevante ahora porque demuestra que la comprensión de escenas 3D puede abordarse sin arquitecturas 3D dedicadas, reutilizando un VLM estándar con una representación de entrada cuidadosamente diseñada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL-2B-Instruct) con LoRA y reproyección panorámica equirectangular |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 5,0 GB; incluye `lineage.json`, `resolved_config.json` y `depth_embedding.pt`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct congelado en su mayor parte. Un extractor de características congelado codifica cada vista de entrada; la profundidad y la pose de cámara elevan cada parche a 3D, y cada parche elevado conserva su longitud y latitud continuas sobre un lienzo equirectangular construido alrededor del origen elegido. Las observaciones solapadas permanecen como tokens separados, sin fusión ni remuestreo. La posición angular y el índice del fotograma fuente entran a través del MRoPE del backbone, y una pequeña embedding aprendida aporta coordenadas 3D métricas.

El entrenamiento sigue dos etapas: un currículo de etapa 1 (`train_stage1_curriculum.sh`) y un ajuste de QA de etapa 2 (`train_stage2_qa.sh`). El checkpoint liberado corresponde al paso 30.000 de la etapa 1 y al paso 3.500 de la etapa 2, seleccionado por precisión en VSI-Bench sobre una muestra fija de 1.500 preguntas (plana desde el paso 2.500). Solo se entrenan los adaptadores LoRA y la embedding de posición 3D. Un detalle específico del backbone 2B: al inicio de la etapa 2 la compuerta de geometría se reescala una vez contra la norma típica de características visuales del backbone; para el 8B el valor es 20,3 y para el 2B es 28,2, valor con el que se entrenó este modelo. El modelo indexa los fotogramas fuente por su índice bruto en el eje temporal del MRoPE (`temporal_raw_frame_index: true`), a diferencia del 8B que usa el índice normalizado.

## Capacidades

- Respuesta a preguntas visuales sobre escenas 3D (visual question answering) a partir de vistas RGB-D con pose.
- Razonamiento espacial: conteo de objetos, relaciones espaciales y métricas de la escena.
- Comprensión de escenas interiores tipo ScanNet y ARKitScenes.
- Integración de profundidad y pose de cámara como entradas explícitas.
- Reproyección panorámica equirectangular de parches observados en múltiples vistas.
- Capacidades heredadas del backbone Qwen3-VL-2B-Instruct (generación de texto y comprensión visual general), aunque el ajuste está orientado a QA 3D.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inventario de mobiliario en interiores: dado un conjunto de fotogramas RGB-D de una habitación con sus poses, el modelo responde preguntas como "¿cuántas sillas hay en esta sala?", aprovechando la reproyección panorámica para no perder objetos observados desde ángulos distintos.
- Asistencia a robots móviles de interior: un agente que ya dispone de mapas y poses puede consultar al modelo sobre la disposición espacial de la escena antes de planificar una trayectoria, con la ventaja de que el 2B cabe en GPUs de gama media.
- Análisis de escenas capturadas con escáneres de consumo (ARKitScenes): reconstrucción de respuestas sobre distancias y relaciones entre objetos a partir de secuencias de profundidad y pose.
- Evaluación de modelos 3D en investigación: servir como referencia ligera para reproducir los resultados de SQA3D, VSI-Bench y SPBench con los scripts de `training/run_benchmarks.py`.
- Prototipado en entornos con VRAM limitada: al necesitar solo 5,0 GB de pesos y un backbone de 2B, permite iterar sobre pipelines de QA 3D en estaciones de trabajo sin GPUs de datacenter.
- Docencia y experimentación con representaciones 3D: el par de checkpoints de etapa 1 y etapa 2 permite estudiar el efecto del currículo y del ajuste de QA sobre el mismo backbone.
- Despliegue en el borde (edge) para tareas de percepción 3D en dispositivos con acelerador moderado, siempre que se disponga de profundidad y pose.

## Benchmarks y rendimiento

| Benchmark | Métrica | OneCanvas-Qwen3-VL-2B | OneCanvas-Qwen3-VL-8B |
|---|---|---:|---:|
| SQA3D | EM@1 | 59,76 | 65,53 |
| VSI-Bench | Media de ocho categorías | por añadir | 71,16 |
| SPBench (zero-shot) | Media de puntuaciones SI y MV | 73,41 | 74,41 |

Los resultados corresponden al modelo descargable sobre los conjuntos de test completos, medidos con los comandos de la sección Evaluate de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de pesos ocupa 5,0 GB en safetensors, por lo que en precisión nativa se requiere al menos esa cantidad más el estado de activaciones y del extractor de características.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo se presenta explícitamente "para GPUs más pequeñas" frente al 8B.
- ¿Cabe en GPU de consumo? No confirmado, pero el tamaño (2B parámetros, 5,0 GB de pesos) es compatible con GPUs de consumo de gama alta con suficiente VRAM.
- Opciones de despliegue: requiere el código de OneCanvas (`pip install -e .` sobre el repositorio de GitHub) y no un `AutoModel` estándar; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SQA3D EM@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| OneCanvas-Qwen3-VL-2B | 2,13B | no disponible | 59,76 | MIT | Hugging Face |
| OneCanvas-Qwen3-VL-8B | no disponible (8B nominal) | no disponible | 65,53 | no disponible | Hugging Face |
| Qwen3-VL-2B-Instruct (base) | 2B nominal | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría (VLM para comprensión de escenas 3D) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no se carga con `AutoModel`: requiere el código de OneCanvas y los ficheros `lineage.json`, `resolved_config.json` y `depth_embedding.pt`. Cargar solo los pesos produce un canal de geometría inicializado aleatoriamente y respuestas métricas silenciosamente erróneas.
- El nombre del directorio debe contener `Qwen3-VL`, porque el runner selecciona la clase de modelo a partir del nombre de la ruta.
- Las profundidades deben expresarse en milímetros con la convención de PNG de sensor; un formato incorrecto degrada las respuestas.
- El modelo está especializado en QA sobre escenas 3D con pose y profundidad; su uso como VLM general no está garantizado por el ajuste.
- El checkpoint 2B usa índice bruto de fotograma en el eje temporal del MRoPE, distinto del 8B; mezclar configuraciones entre ambos modelos produce resultados incorrectos.
- Para reentrenar la etapa 2 sobre el backbone 2B hay que usar el valor de reescalado de compuerta 28,2, no el 20,3 del 8B.
- Sesgos conocidos, riesgo de alucinación específico, idiomas soportados y latencia no están documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del backbone Qwen3-VL-2B-Instruct del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onecanvas/OneCanvas-Qwen3-VL-2B
- Modelo 8B: https://huggingface.co/onecanvas/OneCanvas-Qwen3-VL-8B
- Paper: https://arxiv.org/abs/2606.19253
- Página del proyecto: https://baranowskibrt.github.io/onecanvas/
- Vídeo: https://www.youtube.com/watch?v=NIaHLB9gA7s
- Código: https://github.com/baranowskibrt/onecanvas
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
