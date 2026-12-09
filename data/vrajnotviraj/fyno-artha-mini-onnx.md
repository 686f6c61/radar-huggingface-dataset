# vrajnotviraj/fyno-artha-mini-onnx

## Resumen

Artha Mini es un modelo de clasificación zero-shot de intenciones (intent detection) con detección de fuera de alcance (out-of-scope), desarrollado por el usuario vrajnotviraj y distribuido bajo licencia Apache 2.0. Se trata de un fine-tune destilado del encoder `jhu-clsp/ettin-encoder-150m`, con 150 millones de parámetros, empaquetado en formato ONNX con cuantización int8 para ejecución en CPU. Forma parte de la familia Fyno SLM, siendo el hermano pequeño y público de Artha, un modelo interno de 395M parámetros basado en Laya-large.

El problema que resuelve es concreto: enrutar mensajes de usuario hacia una lista de intenciones definida en tiempo de inferencia, sin necesidad de entrenamiento ni datos etiquetados, y decidir cuándo un mensaje no encaja en ninguna categoría. Esto lo convierte en un router semántico barato que puede colocarse delante de un LLM grande para ahorrar llamadas costosas. El modelo anterior, Laya, obtenía un 72,8% de precisión de enrutamiento y un 68,2% de recall fuera de alcance; Artha Mini reporta un 94,9% y un 98,6% respectivamente sobre un conjunto de validación de 1.636 mensajes.

La relevancia actual radica en su perfil de despliegue: 160 ms de latencia p95 en 4 hilos de CPU, sin GPU ni PyTorch, con un backend opcional MLX para Apple Silicon que baja a 15-25 ms. Está pensado exclusivamente para mensajes cortos en inglés de atención al cliente en dominios como e-commerce, banca, seguros, telecomunicaciones y SaaS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin-150M) |
| Parametros totales | 150 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX); pesos safetensors en el repo |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime onnxruntime), MLX opcional para Apple Silicon, safetensors |
| Pipeline | zero-shot-classification |
| Tamano del repo | 1,1 GB |
| Modelo base | jhu-clsp/ettin-encoder-150m |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT de 150M parámetros, derivado de Ettin-encoder-150m, adaptado a clasificación zero-shot de intenciones. La inferencia se realiza mediante comparación semántica entre el mensaje de entrada y las descripciones o ejemplos de cada intención proporcionados en la llamada, con una clase especial `__none__` para mensajes fuera de alcance. El umbral de decisión por defecto es 0,625 y es configurable.

El entrenamiento se basa en destilación de conocimiento (knowledge distillation) desde un modelo mayor de la familia (Artha, 395M parámetros, fine-tune de Laya-large). Los datasets citados en la model card incluyen clinc_oos, PolyAI/banking77, FastFit/hwu_64, benayas/snips y tres conjuntos de Bitext (customer support, retail e-commerce y retail banking). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo se distribuye con un script Python (`laya_intent_router.py`) que gestiona la descarga de pesos y la tokenización, y admite backend ONNX en CPU o MLX en GPU de Apple Silicon.

## Capacidades

- Clasificación zero-shot de intenciones: acepta un diccionario de intenciones con descripciones o frases de ejemplo definidas en cada petición, sin reentrenamiento.
- Detección de fuera de alcance: devuelve `None` cuando el mensaje no encaja en ninguna intención o la confianza está por debajo del umbral.
- Enrutamiento semántico de bajo coste: pensado como router previo a llamadas a LLM.
- Ejecución en CPU sin GPU ni PyTorch, mediante onnxruntime y numpy.
- Backend MLX opcional para Apple Silicon (GPU, Metal), con selección automática mediante `backend="auto"`.
- Soporte de umbral configurable por petición.
- No soporta tool calling, agentes multi-paso, visión, audio ni razonamiento generativo: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de chatbots y voicebots: cada flujo o cliente puede definir su propio menú de intenciones en la llamada, y el modelo decide en 160 ms en CPU, lo que permite menús dinámicos sin reentrenar.
- Detección de fuera de alcance en atención al cliente: cuando el mensaje no encaja en ninguna intención, el sistema deriva a un humano, a un LLM o a una respuesta de fallback, reduciendo falsos positivos frente a clasificadores cerrados.
- Router semántico delante de un LLM: filtrar y clasificar mensajes baratos antes de invocar un modelo grande, con lo que se reducen coste y latencia en producción.
- Triaje de soporte en e-commerce: clasificar mensajes como `cancel_order`, `order_status` o `wrong_item` con ejemplos como los de la model card, integrable en sistemas de ticketing.
- Triaje en banca y seguros: clasificar consultas sobre saldo, transferencias, bloqueo de tarjeta o préstamos usando descripciones en inglés, sin datos etiquetados propios.
- Despliegue en edge y on-device: al ejecutarse en CPU con ONNX int8 y en GPU de Apple Silicon con MLX, puede correr en portátiles y dispositivos sin acelerador dedicado.
- Filtrado previo en pipelines de moderación o enrutamiento de correo: descartar mensajes irrelevantes (`qwewqeqw`, consultas fuera de dominio) antes de procesarlos con modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Precision de enrutamiento (umbral 0,625) | 94,9% |
| Recall fuera de alcance | 98,6% |
| Precision de enrutamiento, menus de 20 a 45 intenciones | 94,3% |
| Precision de enrutamiento, 6 dominios no vistos | 92,0% |

Conjunto de evaluación: suite de validación propia de 1.636 mensajes y 10 flujos de trabajo. El autor compara con Laya original (72,8% de precisión y 68,2% de recall fuera de alcance), aunque no se aportan resultados de benchmarks estándar como MMLU o HumanEval, que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX int8 ocupa aproximadamente 440 MB en disco tras la descarga y se ejecuta en RAM de CPU.
- GPU recomendadas: no necesarias. En Apple Silicon, el backend MLX usa la GPU integrada (Metal).
- Cabe en cualquier equipo consumer: CPU de 4 hilos basta para 160 ms p95; en Mac con MLX, 15-25 ms.
- Opciones de despliegue: onnxruntime (CPU), MLX (Apple Silicon), script `laya_intent_router.py` y repositorio GitHub con importación directa.
- Latencia: 160 ms p95 en 4 hilos de CPU; 15-25 ms con MLX en Apple Silicon. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artha Mini (este) | 150M | no disponible | Zero-shot intent routing + OOS, ONNX int8/MLX | Apache 2.0 | Hugging Face, GitHub |
| Laya (convaiinnovations) | no disponible | no disponible | Intent routing | no disponible | Hugging Face |
| Artha (interno, Fyno) | 395M | no disponible | Fine-tune de Laya-large | no publico | Interno |

No se dispone de datos de benchmarks comparables de Laya ni de Artha en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en mercados no anglófonos.
- Diseñado para mensajes cortos de atención al cliente; no es un clasificador general de documentos largos.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); conviene validarlos en el dominio propio antes de producción.
- Riesgo de alucinación de intención: con umbrales bajos puede asignar mensajes ambiguos a una intención incorrecta; el umbral de 0,625 es un valor por defecto que debe calibrarse.
- El comportamiento fuera de alcance depende de la calidad de las descripciones de intenciones proporcionadas en cada llamada.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ettin-150M debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/vrajnotviraj/fyno-artha-mini-onnx
- Repositorio GitHub: https://github.com/vrajnotviraj/laya-intent-router
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Laya (modelo previo): https://huggingface.co/convaiinnovations/laya
- MLX: https://github.com/ml-explore/mlx
