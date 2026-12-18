# vrajnotviraj/fyno-artha-mini-onnx

## Resumen
fyno-artha-mini-onnx es un modelo de clasificación de intenciones zero-shot de 150 millones de parámetros, desarrollado por el usuario vrajnotviraj y presentado como el hermano pequeño y abierto de Artha, el primer modelo de la familia Fyno SLM. Se trata de un fine-tune de `jhu-clsp/ettin-encoder-150m` (arquitectura ModernBERT) destilado a partir de una versión anterior de Laya, pensado para enrutar mensajes de usuario hacia una lista de intenciones definida en tiempo de inferencia, sin entrenamiento adicional ni datos etiquetados.

El modelo resuelve un problema muy concreto en chatbots y sistemas de atención al cliente: decidir a qué flujo o herramienta enviar cada mensaje, incluyendo la capacidad de detectar que un mensaje no encaja en ninguna intención (out-of-scope). Su relevancia práctica radica en que se ejecuta en CPU con ONNX Runtime e int8, con una latencia p95 declarada de 160 ms en 4 hilos de CPU, y ofrece un backend opcional en MLX sobre GPU de Apple Silicon de 15 a 25 ms.

El modelo se distribuye bajo licencia Apache 2.0, solo soporta inglés y está orientado a mensajes cortos de atención al cliente en dominios como comercio electrónico, banca, seguros, telecomunicaciones y SaaS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/ettin-encoder-150m`) |
| Parametros totales | 150M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX); pesos safetensors para MLX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8), safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo parte de `jhu-clsp/ettin-encoder-150m`, un encoder de la familia ModernBERT, y se obtiene mediante destilación de conocimiento desde una versión anterior de Laya (modelo de 395M parámetros de Fyno). La model card indica que el modelo base es un fine-tune y que la destilación se realizó para reducir el tamaño de 395M a 150M manteniendo la capacidad de clasificación de intenciones.

Los datos de entrenamiento citados en las etiquetas y metadatos del repositorio incluyen `clinc_oos`, `PolyAI/banking77`, `FastFit/hwu_64`, `benayas/snips` y tres conjuntos de Bitext (customer support, retail e-commerce y retail banking). No se especifica el número total de tokens, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el diseño zero-shot: las intenciones se proporcionan en la llamada con descripciones o frases de ejemplo, y el modelo devuelve probabilidades por intención más una clase `__none__` para mensajes fuera de alcance.

## Capacidades
- Clasificación de intenciones zero-shot: recibe un mensaje y un diccionario de intenciones con descripciones o ejemplos, y devuelve la intención con mayor probabilidad.
- Detección de out-of-scope: devuelve `match: None` cuando la confianza cae por debajo del umbral (0.625 por defecto) o cuando la clase `__none__` domina.
- Enrutamiento semántico de bajo coste: pensado como router previo a un LLM, con decisión en aproximadamente 150 ms en CPU.
- Soporte de cambios de menú de intenciones en cada petición, sin reentrenamiento.
- Ejecución en CPU con ONNX Runtime y numpy, sin necesidad de GPU ni de PyTorch.
- Backend opcional MLX para GPU de Apple Silicon (Metal) con latencias de 15 a 25 ms.
- No dispone de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Enrutamiento de intenciones en chatbots y voicebots: el modelo recibe el mensaje del usuario y un menú de intenciones definido por flujo o por cliente, y devuelve la intención más probable, permitiendo cambiar el menú en cada petición sin reentrenar.
- Detección de mensajes fuera de alcance: cuando la probabilidad de `__none__` supera el umbral, el sistema puede derivar a un agente humano, a un LLM generalista o responder que no se ha entendido la solicitud.
- Router semántico delante de un LLM: en arquitecturas con múltiples herramientas o flujos, el modelo decide en unos 150 ms en CPU a qué herramienta o prompt enviar el mensaje, evitando una llamada completa al LLM para la fase de clasificación.
- Triaje de atención al cliente en comercio electrónico: clasificación de mensajes sobre estado de pedidos, cancelaciones, devoluciones o artículos incorrectos, con ejemplos como "i want to cancel my order 88213" hacia `cancel_order`.
- Triaje en banca y seguros: clasificación de consultas sobre saldo, transferencias, bloqueo de tarjeta o préstamos, usando descripciones de intención en inglés y detección de consultas no cubiertas.
- Despliegue en dispositivos de borde y portátiles: al ejecutarse con ONNX Runtime en CPU o con MLX en Apple Silicon, puede integrarse en aplicaciones de escritorio o entornos sin GPU dedicada.
- Filtrado previo en pipelines de soporte con múltiples workflows: con menús de 20 a 45 intenciones, el modelo mantiene una precisión declarada del 94,3 %, lo que permite usarlo como primera etapa de clasificación antes de modelos más costosos.

## Benchmarks y rendimiento
Los resultados declarados por el autor en el model-index (no verificados) son los siguientes:

| Metrica | Valor | Conjunto |
|---|---|---|
| Routing accuracy (umbral 0,625) | 0,949 | Held-out routing suite (1.636 mensajes, 10 workflows) |
| Out-of-scope recall | 0,986 | Held-out routing suite |
| Routing accuracy, menus de 20 a 45 intenciones | 0,943 | Held-out routing suite |
| Routing accuracy, 6 dominios no vistos | 0,920 | Held-out routing suite |

La model card compara estos resultados con la versión original de Laya, que según el autor obtenía 72,8 % de precisión de enrutamiento y 68,2 % de recall out-of-scope. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada: no aplica en el backend ONNX, que se ejecuta en CPU; el backend MLX requiere GPU de Apple Silicon con memoria unificada.
- GPU recomendadas: no se especifican GPU NVIDIA; el backend MLX está orientado a Apple Silicon (macOS, Metal).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon mediante MLX; en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime con numpy y tokenizers; MLX en Apple Silicon; el repositorio incluye `laya_intent_router.py` y un script ejecutable por línea de comandos.
- Latencia declarada: 160 ms p95 en 4 hilos de CPU con ONNX; 15 a 25 ms en GPU de Apple Silicon con MLX.
- Tamaño de descarga: aproximadamente 440 MB en la primera carga según la model card; el repositorio completo ocupa 1,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fyno-artha-mini-onnx | 150M | No disponible | 94,9 % routing accuracy; 98,6 % OOS recall | Apache 2.0 | Hugging Face, ONNX y MLX |
| Laya (versión original) | 395M | No disponible | 72,8 % routing accuracy; 68,2 % OOS recall (según el autor) | No disponible | Hugging Face (`convaiinnovations/laya`) |
| Artha (modelo interno de Fyno) | 395M (fine-tune de Laya-large) | No disponible | No disponible | No disponible (interno) | No público |

No se dispone de datos de otros modelos comparables de clasificación de intenciones zero-shot en la información proporcionada.

## Limitaciones y advertencias
- Solo soporta inglés; no está diseñado para otros idiomas.
- Está pensado para mensajes cortos de atención al cliente, no para documentos largos ni clasificación general de texto.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- Riesgo de alucinación de intención: si el umbral se ajusta a la baja, mensajes ambiguos pueden asignarse a una intención incorrecta en lugar de a `__none__`.
- La detección out-of-scope depende del umbral (0,625 por defecto); un umbral mal calibrado degrada la precisión o el recall.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento citados.
- El modelo no ofrece tool calling, razonamiento multi-paso ni capacidades multimodales.
- El backend MLX requiere macOS y Apple Silicon; en otros entornos solo está disponible ONNX en CPU.

## Enlaces
- Hugging Face: https://huggingface.co/vrajnotviraj/fyno-artha-mini-onnx
- Repositorio GitHub: https://github.com/vrajnotviraj/fyno-artha-mini
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Laya original: https://huggingface.co/convaiinnovations/laya
- MLX: https://github.com/ml-explore/mlx
