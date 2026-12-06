# ZibinDong/G05_ActionCodec2-1st_LIBERO

## Resumen

G05_ActionCodec2-1st_LIBERO es una política vision-language-action (VLA) para robótica, publicada por ZibinDong y derivada por fine-tuning del modelo base OpenGalaxea/G05. El checkpoint está especializado en el benchmark LIBERO y utiliza el tokenizador de acciones ActionCodec2 en su variante `paper-o1-5mm-4k-2bin-1p2ms` (edición "Paper", resolución de 5 mm, presupuesto de 4.096 tokens por perfil). El modelo resuelve el problema de convertir observaciones visuales y una instrucción en lenguaje natural en secuencias de acciones motrices discretas y ejecutables, empleando un esquema de tokenización de acciones en streaming.

La relevancia de este checkpoint es doble: por un lado, demuestra la integración de un tokenizador de acciones específico (ActionCodec2) dentro de un pipeline VLA completo; por otro, el repositorio es autocontenido, incluyendo el tokenizador de acciones, los assets ajustados y el tokenizador de texto (Qwen3.5), de modo que la inferencia funciona sin conexión y sin necesidad del checkpoint base G0.5. Con 2.225.423.168 parámetros (aproximadamente 2,2 mil millones) y un peso de repositorio de 8,9 GB, es un modelo de tamaño medio orientado a control robótico en tiempo real a 20 Hz.

El modelo se distribuye bajo la licencia G0.5 Community, de uso no comercial, y está pensado para investigación en manipulación robótica, evaluación en LIBERO y experimentación con tokenizadores de acciones. Su arquitectura combina un backbone VLA con un decodificador de acciones basado en tokens, y la inferencia se realiza mediante el paquete `actioncodec2` con soporte CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con tokenizador de acciones ActionCodec2; backbone derivado de OpenGalaxea/G05 |
| Parametros totales | 2.225.423.168 (aprox. 2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el tokenizador de texto es Qwen3.5) |
| Licencia | G0.5 Community License (no comercial); assets de ActionCodec2 bajo Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una política VLA construida sobre el backbone OpenGalaxea/G05, afinada mediante fine-tuning para el benchmark LIBERO. La innovación central es el uso del tokenizador de acciones ActionCodec2, que transforma las acciones continuas del robot en tokens discretos con un presupuesto de 4.096 tokens por perfil y una resolución de 5 mm (variante "Paper"). El checkpoint incorpora además el tokenizador de texto Qwen3.5 y los assets ajustados del tokenizador de acciones, lo que permite inferencia offline.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la mención a LIBERO. Tampoco se especifica si hubo RLHF o DPO. El modelo base G05 se distribuye por separado y este checkpoint se presenta como un fine-tune del mismo, con la relación `base_model_relation: finetune`. La inferencia se ha verificado con Python 3.12, PyTorch 2.7.1 y Transformers 5.14.1, y el paquete `actioncodec2` con extra `cuda` añade Liger y Flash Linear Attention.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales y una instrucción en lenguaje natural.
- Procesamiento de dos cámaras de entrada (`observation.images.image` y `observation.images.wrist_image`) redimensionadas a 256 × 256.
- Predicción de secuencias de acción de forma `(20, 7)` con espacio de acción `delta_eef` y representación de rotación en vector de rotación.
- Control a 20 Hz, ejecutando 20 acciones antes de replanificar.
- Aceptación de estado observado de 8 valores crudos (posición del efector final en 3 ejes, orientación en 3 ejes y dos posiciones de pinza).
- Tokenización de acciones en streaming mediante ActionCodec2, con vocabulario propio vinculado a los pesos entrenados.
- Integración con el tokenizador de texto Qwen3.5 para instrucciones en lenguaje natural.
- Inferencia offline una vez descargado el repositorio completo.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación en el benchmark LIBERO: el checkpoint está afinado específicamente para LIBERO, por lo que se usaría con los clientes de evaluación incluidos en el archivo fuente de `actioncodec2` para reproducir resultados del paper.
- Investigación en tokenizadores de acciones: permite comparar la variante "Paper" de ActionCodec2 con la edición "Extended" y analizar el impacto del presupuesto de tokens y la resolución en el rendimiento de la política.
- Manipulación robótica de pick-and-place: con instrucciones como "pick up the object", el modelo genera trayectorias `delta_eef` a 20 Hz adecuadas para tareas de agarre y traslado en entornos controlados.
- Control de robots con dos cámaras: la entrada de cámara de muñeca y cámara global permite tareas que requieren percepción cercana y contextual, útil en montaje o clasificación de objetos.
- Prototipado de pipelines VLA offline: al incluir tokenizador de acciones, assets y tokenizador de texto, sirve para desplegar inferencia en entornos sin acceso a red o sin el checkpoint base.
- Experimentación con frecuencias de replanificación: los 20 pasos ejecutados antes de replanificar permiten estudiar compromisos entre latencia y reactividad en control robótico.
- Base para fine-tuning en dominios propios: al ser un fine-tune de G05 sobre LIBERO, puede servir como punto de partida para adaptar la política a otros conjuntos de tareas, siempre respetando la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,2 B de parámetros y pesos en safetensors, el repositorio ocupa 8,9 GB, por lo que en precisión completa se requiere al menos ese orden de magnitud de memoria, y menos con cuantización (no documentada).
- GPU recomendadas: no disponible; la model card solo exige una GPU compatible con CUDA.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos (8,9 GB) sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: paquete `actioncodec2` (con extra `cuda`, que añade Liger y Flash Linear Attention); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: control a 20 Hz y ejecución de 20 acciones antes de replanificar; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G05_ActionCodec2-1st_LIBERO | 2,2 B | no disponible | VLA para LIBERO | G0.5 Community (no comercial) | Hugging Face |
| OpenGalaxea/G05 (base) | no disponible | no disponible | VLA general | no disponible | Hugging Face |
| ActionCodec2 (tokenizador) | no aplica | no aplica | Tokenización de acciones | Apache-2.0 (assets) | Hugging Face / GitHub |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Licencia G0.5 Community: uso no comercial, sin derechos de despliegue comercial. Los assets de ActionCodec2 son Apache-2.0, pero los pesos modificados de G0.5 quedan sujetos a la licencia comunitaria.
- El checkpoint está especializado en LIBERO; su rendimiento fuera de ese benchmark no está documentado.
- El vocabulario del tokenizador de acciones está vinculado a los pesos entrenados: no debe sustituirse por otro tokenizador ni mezclarse con la edición "Extended".
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas; el tokenizador de texto es Qwen3.5, pero los idiomas soportados no se especifican.
- La inferencia requiere Python 3.12 o superior, compilador C++17 y GPU CUDA; no se documentan alternativas de CPU.
- No se publican resultados de benchmarks ni métricas de éxito en LIBERO en la información disponible.
- El ejemplo de inferencia usa entradas sintéticas y solo verifica la interfaz; para control real deben proporcionarse observaciones actuales, instrucción, estado y acción previa.
- La licencia del tokenizador de texto Qwen3.5 se rige por `LICENSE_QWEN3_5.txt`, con condiciones propias que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/ZibinDong/G05_ActionCodec2-1st_LIBERO
- Paper ActionCodec2: https://huggingface.co/papers/2611.15490
- arXiv: https://arxiv.org/abs/2611.15490
- Página del proyecto: https://zibindong.github.io/actioncodec2-page/
- GitHub: https://github.com/ZibinDong/actioncodec2
- Modelo base G05: https://hf-mirror.com/OpenGalaxea/G05
- Paquete actioncodec2: https://hf-mirror.com/ZibinDong/ActionCodec2/resolve/v0.1.0/actioncodec2-0.1.0.tar.gz
