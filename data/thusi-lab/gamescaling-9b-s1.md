# THUSI-Lab/GameScaling-9B-S1

## Resumen

GameScaling-9B-S1 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por THUSI-Lab (colaboración entre miHoYo Honkai AI R&D Team, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín). Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B mediante entrenamiento previo continuado (continued pre-training) orientado a agentes encarnados (embodied agents) que operan en entornos de videojuego mediante teclado y ratón.

El modelo pertenece a la familia GameScaling, presentada en el artículo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds" (ICLR 2027), y está disponible en varios tamaños (0.8B, 2B, 9B y 27B) con dos variantes de etapa (S1 y S3). La variante 9B-S1 cuenta con 9.409.813.744 parámetros y un repositorio de 18,8 GB en formato safetensors, con licencia Apache 2.0.

Su relevancia radica en que aborda un problema poco cubierto por los modelos generalistas: la interacción de un agente multimodal con entornos virtuales dinámicos a partir de observaciones visuales y la emisión de acciones discretas de teclado y ratón, lo que lo hace útil para investigación en agentes de juego, automatización de pruebas y desarrollo de NPCs o sistemas de asistencia en videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen/Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal de 9.409.813.744 parámetros, y se somete a un proceso de entrenamiento previo continuado (continued pre-training) sobre datos de interacción en videojuegos. La model card lo etiqueta como image-text-to-text con capacidades de agente de juego, agente encarnado y control mediante teclado y ratón (keyboard-mouse), lo que implica que el modelo procesa observaciones visuales del entorno y produce acciones de control.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La variante S1 corresponde a una de las dos etapas de la familia GameScaling (S1 y S3); la model card no detalla la diferencia entre ambas etapas. El proyecto está asociado a los artículos arXiv 2610.28698, 2611.30771, 2605.09965 y 2611.18397.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Control de agentes en videojuegos mediante acciones de teclado y raton (keyboard-mouse).
- Razonamiento encarnado (embodied agent) en entornos virtuales diversos.
- Capacidad conversacional (etiqueta conversational en el Hub).
- Procesamiento de observaciones visuales del entorno de juego para decidir acciones.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en agentes encarnados: el modelo sirve como politica multimodal que recibe capturas de pantalla del juego y emite acciones de teclado y raton, adecuado para experimentos de aprendizaje por refuerzo o evaluacion de agentes en entornos virtuales.
- Automatizacion de pruebas de videojuegos (QA): puede controlar un personaje para recorrer menus, validar flujos de juego o detectar regresiones visuales en builds de desarrollo.
- Desarrollo de NPCs y sistemas de asistencia: integrado como cerebro de un asistente que observa la pantalla del jugador y sugiere o ejecuta acciones, gracias a su naturaleza image-text-to-text.
- Generacion de datos sinteticos de interaccion: el modelo puede producir trayectorias de acciones etiquetadas a partir de observaciones visuales para entrenar otros agentes o modelos de menor tamano de la misma familia.
- Benchmarking de agentes en videojuegos: al existir variantes de 0.8B, 2B, 9B y 27B, permite estudiar el escalado (scaling) del rendimiento de agentes en funcion del tamano del modelo.
- Prototipado de interfaces de control por vision: en escenarios de automatizacion de escritorio o entornos simulados donde la entrada es una imagen y la salida son eventos de teclado y raton.
- Fine-tuning adicional: al estar bajo licencia Apache 2.0 y en formato transformers, puede ajustarse para dominios de juego especificos o tareas de control concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 18,8 GB solo para pesos, por lo que se necesitan del orden de 20-24 GB de VRAM considerando cache KV y overhead.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16; para cuantizacion a 8 bits o 4 bits se reduce a rangos de 10-12 GB y 6-8 GB respectivamente (estimacion orientativa, no documentada por el autor).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con margen ajustado, y en GPUs de 16 GB o menos solo con cuantizacion (no se publican pesos GGUF oficiales).
- Opciones de despliegue: transformers (libreria declarada); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, aunque al ser compatible con transformers y safetensors es plausible su integracion en servidores compatibles con la API de transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-9B-S1 | 9,41B | No disponible | Agente multimodal para videojuegos (image-text-to-text) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | No disponible | Modelo multimodal generalista | No disponible en la informacion | Hugging Face |
| GameScaling-0.8B-S1 / 2B-S1 / 27B-S1 | 0,8B / 2B / 27B | No disponible | Misma familia, distintos tamanos | Apache 2.0 | Hugging Face (THUSI-Lab) |
| GameScaling-9B-S3 | 9B (misma base) | No disponible | Variante de etapa S3 de la misma familia | Apache 2.0 | Hugging Face (THUSI-Lab) |

La comparativa más directa es con el propio modelo base Qwen/Qwen3.5-9B y con las demás variantes de la familia GameScaling; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre datos de videojuegos, cabe esperar sesgos hacia dominios y estilos visuales de esos entornos.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo multimodal puede producir descripciones o acciones incorrectas ante observaciones fuera de distribucion.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que supone un riesgo para tareas que requieran historiales largos de observaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.5-9B, cuya licencia no se detalla en la informacion proporcionada.
- Caveat para produccion: el modelo esta orientado a investigacion en agentes de juego; no se documentan garantias de robustez, latencia ni seguridad para despliegues en produccion. Las etiquetas de razonamiento (etiquetas think) no se mencionan en la model card.
- El proceso de cuantizacion no esta documentado oficialmente, por lo que el despliegue en hardware limitado requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Paper (Daily Paper): https://huggingface.co/papers/2610.28698
- arXiv: https://arxiv.org/abs/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Project page: https://gamescaling.github.io
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Articulos arXiv adicionales citados en los metadatos: arXiv 2611.30771, arXiv 2605.09965, arXiv 2611.18397
