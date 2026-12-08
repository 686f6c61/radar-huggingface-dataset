# ZibinDong/G05_ActionCodec2-2nd_SimplerEnv

## Resumen

G05_ActionCodec2-2nd_SimplerEnv es una política visión-lenguaje-acción (VLA) para control robótico, desarrollada por ZibinDong y publicada en Hugging Face. Se trata de un ajuste fino del modelo base OpenGalaxea/G05 sobre el conjunto de datos Bridge, empleando el tokenizador de acciones ActionCodec2 en su variante «2nd» y la configuración `paper-o2-5mm-4k-2bin-1p2ms` (edición Paper, resolución de 5 mm, presupuesto de 4096 tokens por perfil). El objetivo es la evaluación sobre WidowX en el entorno SimplerEnv.

El modelo resuelve el problema de generar secuencias de acciones motrices a partir de instrucciones en lenguaje natural e imágenes de cámara, es decir, traduce observaciones visuales y texto en comandos de control del efector final. Su relevancia actual radica en que integra un tokenizador de acciones en streaming que discretiza el movimiento continuo, lo que permite reutilizar la arquitectura de un modelo de lenguaje multimodal para la predicción de acciones en bucle cerrado.

Con 2.221.181.760 parámetros (aproximadamente 2,22 mil millones) y un tamaño de repositorio de 8,9 GB, el checkpoint incluye sus propios activos de tokenización (tokenizador de acciones, activos ajustados y tokenizador de texto), de modo que la inferencia funciona sin conexión tras la descarga completa, sin necesidad del checkpoint base G0.5 ni de otro repositorio de tokenizadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (VLA) basada en G0.5 con tokenizador de acciones ActionCodec2 |
| Parámetros totales | 2.221.181.760 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | G0.5 Community License (no comercial; sin derechos de despliegue comercial) |
| Formato de pesos | safetensors |
| Modelo base | OpenGalaxea/G05 (ajuste fino) |
| Tokenizador de acciones | `paper-o2-5mm-4k-2bin-1p2ms` (edición Paper, 5 mm, 4096 tokens por perfil) |
| Tamaño de imagen de entrada | 256 × 256 |
| Forma de acción devuelta | (10, 7) |
| Frecuencia de control | 5 Hz |
| Espacio de acción | delta_eef |
| Representación de rotación | euler_xyz |
| Acciones ejecutadas antes de replanificar | 5 |
| Estado observado | no requerido |
| Cámaras | `observation.images.image_0` (una cámara, en ese orden) |
| Tamaño del repositorio | 8,9 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLA OpenGalaxea/G05 sobre el dataset Bridge, orientado a la evaluación con WidowX en SimplerEnv. La innovación principal reside en el tokenizador de acciones ActionCodec2, descrito en el artículo «ActionCodec2: A Streaming Action Tokenizer». Este tokenizador discretiza el movimiento continuo del robot en tokens con un presupuesto de 4096 tokens por perfil y una resolución de 5 mm en la edición Paper. El adaptador del modelo convierte las acciones devueltas (a 5 Hz) al límite de 15 Hz propio del tokenizador.

El checkpoint incorpora de forma autocontenida el tokenizador de acciones, los activos ajustados y el tokenizador de texto (basado en Qwen3.5), de manera que no depende del checkpoint base para inferir. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset más allá de Bridge, ni si se emplearon técnicas de RLHF o DPO. La inferencia se ha verificado con Python 3.12, PyTorch 2.7.1 y Transformers 5.14.1, y el paquete `actioncodec2[cuda]` añade Liger y Flash Linear Attention.

## Capacidades

- Generación de secuencias de acciones motrices para control de robot manipulador a partir de imágenes RGB e instrucción en lenguaje natural.
- Predicción en bucle cerrado con replanificación cada 5 acciones ejecutadas.
- Procesamiento de instrucciones de tarea en texto (por ejemplo, «pick up the object»).
- Control del efector final en espacio `delta_eef` con rotación en `euler_xyz`.
- Uso de acción previa (`previous_action`, vector de longitud 7) como contexto de movimiento.
- No requiere estado observado del robot para predecir.
- Inferencia sin conexión una vez descargado el repositorio completo.
- Capacidades multilingües: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Evaluación de referencia en SimplerEnv: el modelo está diseñado específicamente para la evaluación de WidowX en SimplerEnv, por lo que sirve como punto de comparación reproducible de políticas VLA sobre tareas de manipulación simuladas.
- Manipulación robótica de recogida y colocación: con una instrucción textual y una imagen de cámara, el modelo genera una secuencia de 10 acciones de las que se ejecutan 5 antes de replanificar, adecuado para tareas de pick-and-place en entornos controlados.
- Investigación en tokenización de acciones: al incorporar el tokenizador ActionCodec2 con vocabulario vinculado a los pesos, permite estudiar el efecto de la discretización de acciones en streaming sobre el rendimiento de políticas VLA.
- Prototipado de pipelines VLA en laboratorio: la API `load_policy` y `policy.predict` facilita integrar el modelo en scripts de investigación con observaciones sintéticas o reales.
- Control de brazo WidowX en simulación: la configuración de cámara única, frecuencia de 5 Hz y espacio delta_eef encaja con el montaje de WidowX en SimplerEnv para experimentos de imitación.
- Reproducibilidad de resultados académicos: al fijar una revisión concreta (`revision="<commit>"`) y ser autocontenido, permite replicar experimentos sin depender de artefactos externos.
- Despliegue offline en entornos aislados: al no requerir el checkpoint base ni repositorios de tokenizadores adicionales, es viable en máquinas sin acceso a red tras la descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,22 mil millones de parámetros en precisión completa (fp32) se estiman en torno a 8,9 GB solo para pesos, a los que se suman activaciones y activos del tokenizador. La model card no publica cifras de VRAM.
- GPU recomendadas: la model card exige una GPU con soporte CUDA; no especifica modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por tamaño de pesos es plausible en GPUs con 12-16 GB o más, pero no se aporta dato verificado.
- Opciones de despliegue: paquete `actioncodec2` (extra `cuda`) con `load_policy` y `policy.predict`; requiere Python 3.12 o superior, compilador C++17, PyTorch 2.7.1 y Transformers 5.14.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G05_ActionCodec2-2nd_SimplerEnv | 2,22 mil millones | no disponible | VLA con tokenizador ActionCodec2 | G0.5 Community (no comercial) | Hugging Face |
| OpenGalaxea/G05 (base) | no disponible | no disponible | VLA | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos VLA en la información proporcionada.

## Limitaciones y advertencias

- Licencia G0.5 Community: uso no comercial y sin derechos de despliegue comercial. Cualquier uso en producción comercial está restringido.
- Los activos de ActionCodec2 incluidos usan Apache-2.0, y el tokenizador de texto Qwen3.5 tiene su propia licencia (`LICENSE_QWEN3_5.txt`); es necesario revisar ambas.
- Los IDs de token están vinculados a los pesos entrenados: no se debe sustituir el vocabulario incluido por el de la edición Extended ni por otro tokenizador.
- El modelo está ajustado para Bridge y evaluado en SimplerEnv con WidowX; su generalización a otros robots, cámaras o entornos no está documentada.
- Requiere proporcionar `previous_action` en cada predicción; usar un vector de ceros solo es válido cuando se sabe que el movimiento precedente es nulo.
- Frecuencia de control de 5 Hz y replanificación cada 5 acciones: no adecuado para tareas que exijan control de alta frecuencia sin adaptación.
- Una sola cámara (`observation.images.image_0`): no aprovecha configuraciones multi-cámara.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; en políticas VLA el riesgo se traduce en acciones incorrectas ante observaciones fuera de distribución.
- Idiomas soportados: no disponible.
- No se publican benchmarks ni métricas de éxito en SimplerEnv en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZibinDong/G05_ActionCodec2-2nd_SimplerEnv
- Modelo base: https://huggingface.co/OpenGalaxea/G05
- Artículo (arXiv): https://arxiv.org/abs/2611.15490
- Página del paper en HF: https://huggingface.co/papers/2611.15490
- Código: https://github.com/ZibinDong/actioncodec2
- Página del proyecto: https://zibindong.github.io/actioncodec2-page/
- Paquete ActionCodec2: https://huggingface.co/ZibinDong/ActionCodec2
- Configuración de la política: https://huggingface.co/ZibinDong/G05_ActionCodec2-2nd_SimplerEnv/blob/main/policy_config.json
