# THUSI-Lab/GameScaling

## Resumen

GameScaling es una familia de modelos de lenguaje y visión (image-text-to-text) especializada en actuar como agente encarnado dentro de entornos de videojuego, controlando teclado y ratón directamente desde la observación visual de la pantalla. La desarrolla un equipo conjunto de miHoYo (Honkai AI R&D Team), la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, NUS y la Universidad de Pekín. El modelo se construye mediante preentrenamiento continuado (continued pre-training) sobre la familia Qwen3.5, en cuatro tamanos: 0.8B, 2B, 9B y 27B.

El problema que aborda es la brecha entre los modelos de lenguaje generales y la interacción con interfaces graficas dinamicas: jugar requiere percibir fotogramas, razonar sobre el estado del juego y emitir acciones de teclado y ratón con baja latencia. GameScaling propone escalar el preentrenamiento sobre datos de multiples mundos virtuales para transferir capacidades de agente encarnado, en lugar de depender unicamente de ajuste fino supervisado sobre un unico titulo.

La relevancia actual reside en que demuestra que el escalado de datos de juego durante el preentrenamiento mejora la generalizacion a titulos no vistos, y publica los pesos en abierto bajo licencia Apache 2.0 en ocho variantes (S1 y S3 por cada tamano). El repositorio ocupa 162,4 GB y acumula 1082 descargas y 86 likes desde su publicacion en octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (derivada de Qwen3.5) |
| Parametros totales | 0.8B, 2B, 9B y 27B (cuatro variantes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

GameScaling parte de los checkpoints Qwen3.5-0.8B, Qwen3.5-2B, Qwen3.5-9B y Qwen3.5-27B y aplica preentrenamiento continuado sobre datos de interaccion en videojuegos, con modalidad image-text-to-text. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del corpus, pero el enfasis esta en la diversidad de mundos virtuales y en el control mediante teclado y raton como interfaz de accion. La relacion declarada con el modelo base es `finetune`, aunque la metodologia descrita es continued pre-training.

El proyecto introduce dos etapas de entrenamiento etiquetadas como S1 y S3, publicadas como checkpoints separados para cada tamano. No se especifica en la informacion disponible si se emplearon RLHF, DPO u otras tecnicas de alineacion, ni innovaciones de decodificacion como decodificacion especulativa o atencion lineal. La contribucion tecnica central, segun el titulo del trabajo, es el escalado de datos de juego durante el preentrenamiento para agentes encarnados en entornos diversos.

## Capacidades

- Percepcion visual de fotogramas de juego y respuesta en modalidad image-text-to-text.
- Control de agente mediante acciones de teclado y raton (tag `keyboard-mouse`).
- Razonamiento de agente encarnado y multi-step sobre el estado del entorno.
- Generalizacion a titulos de videojuego no vistos gracias al preentrenamiento continuado multi-mundo.
- Generacion de texto y razonamiento heredados del modelo base Qwen3.5.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Agentes de prueba automatizada de videojuegos: el modelo puede jugar titulos no vistos para detectar bugs de progresion o bloqueos, ya que fue preentrenado sobre multiples mundos virtuales y generaliza a entornos nuevos.
- Investigacion en agentes encarnados: sirve como baseline reproducible con pesos abiertos para estudiar transferencia entre juegos y escalado de datos de interaccion.
- Generacion de trajectories sinteticas: al operar teclado y raton desde pixeles, puede producir datos de demostracion para entrenar otros agentes o sistemas de imitacion.
- Evaluacion de modelos multimodales en tareas dinamicas: proporciona un banco de pruebas de percepcion y decision en tiempo real, mas exigente que benchmarks estaticos de VQA.
- Prototipado de asistentes in-game: la variante 0.8B permite iterar rapidamente en local sobre un unico titulo antes de escalar a los modelos 9B o 27B.
- Control de aplicaciones de escritorio mediante vision: el pipeline teclado-raton es reutilizable para automatizacion de GUI en tareas que requieran interpretar la pantalla y actuar sobre ella.
- Estudio de escalado de parametros en agentes: la familia de cuatro tamanos permite analizar la relacion entre escala y rendimiento en el mismo entorno de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,6 GB (0.8B), 4 GB (2B), 18 GB (9B) y 54 GB (27B); en cuantizacion de 4 bits se reduce a cerca de 0,5 GB, 1,2 GB, 5 GB y 15 GB respectivamente (estimaciones por tamano, no confirmadas por el autor).
- GPU recomendadas: RTX 4090 o A100/H100 para las variantes 9B y 27B; RTX 3060 en adelante para 0.8B y 2B.
- Cabe en GPU de consumo: las variantes 0.8B y 2B con holgura; la 9B en cuantizacion de 4 bits en GPUs de 8-12 GB; la 27B requiere cuantizacion agresiva o GPUs de 24 GB o mas.
- Opciones de despliegue: transformers es la libreria declarada; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El control de juego en tiempo real exige latencias bajas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling (esta ficha) | 0.8B-27B | no disponible | Agente encarnado en juegos, image-text-to-text | Apache 2.0 | Hugging Face |
| Qwen3.5 (modelo base) | 0.8B-27B | no disponible | LLM multimodal generalista | no disponible | Hugging Face |
| Modelos de agente de juego especializados | no disponible | no disponible | Control de un unico titulo | no disponible | no disponible |

La comparacion mas directa es con la propia familia Qwen3.5, de la que GameScaling hereda arquitectura y tokenizador pero anade preentrenamiento continuado sobre datos de juego. No se dispone de datos publicados de otros agentes encarnados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion en la descripcion del estado del juego: el modelo puede generar acciones incoherentes si la percepcion visual es ambigua.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento de juego.
- El repositorio de 162,4 GB agrupa todas las variantes; la descarga completa es costosa y conviene seleccionar un unico checkpoint.
- La longitud de contexto no esta publicada, lo que dificulta planificar tareas que requieran memoria de episodios largos.
- No se confirma soporte de tool calling ni de modos de razonamiento extendido, por lo que integrarlo en pipelines de agentes genericos requiere validacion previa.
- Las variantes S1 y S3 implican etapas de entrenamiento distintas; el comportamiento entre ambas puede diferir y no se detalla cual es la recomendada para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Pagina del proyecto: https://gamescaling.github.io/
- Checkpoints por tamano y etapa: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Referencias adicionales citadas en los tags: arxiv:2611.30771, arxiv:2605.09965, arxiv:2611.18397
