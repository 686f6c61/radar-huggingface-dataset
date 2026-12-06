# noffy/hastejev

## Resumen

Haste Jev 20m (Base) es un modelo de decisión de tipo "System-1" desarrollado por el usuario noffy, publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo generativo de texto ni un chatbot: su función es emitir decisiones tipadas (elección entre opciones predefinidas) con una puntuación de confianza asociada, pensado para integrarse en rutas de software que requieren latencia baja y comportamiento determinista, como el enrutamiento de agentes, la selección de herramientas, la clasificación de intenciones o los guardarraíles previos a la ejecución. El modelo se distribuye con 20.383.267 parámetros totales, de los cuales 3.606.051 son entrenables, y emplea una arquitectura híbrida que combina una red neuronal pequeña (d_model 256, 4 capas, 4 cabezas) con una tabla hash de 16.777.216 entradas como buffer.

La relevancia del modelo radica en su propuesta de eficiencia extrema: almacenamiento de pesos en FP32 de aproximadamente 0,4 MB para 100.000 pesos (solo almacenamiento), y una afirmación arquitectónica de sesgo cero en el orden de opciones (PICA). Sin embargo, el propio autor advierte en la model card que los pesos pueden ser prototipos ligera o totalmente no entrenados según la exportación, y que la precisión de comportamiento debe considerarse desconocida hasta evaluarla con datos etiquetados. Las métricas de latencia (p99 < 15 ms), calibración (ECE < 0,009) y precisión aritmética (99,4%) figuran explícitamente como no verificadas.

El modelo está etiquetado para extracción de características (feature-extraction) en transformers, con soporte para cuantización int8 e int4 en exportaciones recientes (versión 1.1.0 o superior), y solo declara inglés como idioma soportado. Su tamaño de repositorio es de 0,5 GB y acumula 75 descargas y 2 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: red neuronal pequeña (transformer-like, d_model 256, 4 capas, 4 cabezas) + tabla hash de 16.777.216 entradas como buffer; motor de decisión no generativo |
| Parametros totales | 20.383.267 |
| Parametros activos | No aplica (no es MoE); 3.606.051 parámetros entrenables |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16, int8 (weight-only, `weight_q`), int4 (packed, `weight_packed`) en exportaciones ≥ 1.1.0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y pytorch_model.bin (state dict FP32); variantes model_fp16.safetensors, model_int8.safetensors, model_int4.safetensors |

## Arquitectura y entrenamiento

La arquitectura combina una red neuronal de dimensiones reducidas (d_model 256, 4 capas, 4 cabezas de atención) con una tabla hash de 16.777.216 entradas almacenada como buffer. El total de parámetros (20.383.267) se descompone en 3.606.051 parámetros entrenables más los 16.777.216 elementos de la tabla hash, lo que sugiere un diseño en el que la red neuronal procesa la representación de la consulta y las opciones, mientras la tabla hash actúa como memoria o índice de apoyo. El modelo está diseñado como motor de decisión "System-1": dada una entrada textual y un conjunto de opciones, devuelve una opción seleccionada y un nivel de confianza, sin generar texto libre.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. El autor indica que los pesos pueden ser prototipos ligera o totalmente no entrenados según la exportación, por lo que el estado real de entrenamiento es incierto. La innovación técnica declarada es el sesgo cero en el orden de opciones (PICA), verificado arquitectónicamente según el autor, lo que implicaría que la posición de cada opción en la lista de candidatas no influye en la decisión. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Emisión de decisiones tipadas: selecciona una opción entre un conjunto finito de candidatas y devuelve una puntuación de confianza (`r.decision`, `r.confidence`).
- Enrutamiento de agentes: elección de la ruta o flujo de agente adecuado para una solicitud dada.
- Enrutamiento de herramientas (tool routing): selección de la herramienta o función a invocar en un pipeline.
- Clasificación de intenciones: categorización de consultas en etiquetas predefinidas.
- Guardarraíles previos a la ejecución (pre-flight guardrails): decisión de permitir o derivar una acción antes de ejecutarla.
- Selección de acciones de navegador (browser action selection) en automatización web.
- Soporte de cuantización int8 e int4 para despliegue con menor huella de memoria.
- No soporta generación de texto libre, tool calling en formato conversacional, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un texto de solicitud y una lista de colas o categorías (por ejemplo, autoservicio de autenticación, facturación, revisión de seguridad), el modelo devuelve la cola adecuada con una confianza asociada. Es adecuado porque la tarea es de clasificación cerrada y el modelo está diseñado para emitir decisiones tipadas con latencia baja.
- Selección de herramientas en un agente: en un pipeline de agente con varias funciones disponibles, el motor elige qué herramienta invocar a partir de la consulta del usuario, evitando el coste de un modelo generativo para una decisión de enrutamiento simple.
- Clasificación de intenciones en asistentes conversacionales: preprocesar cada turno del usuario para asignar una intención antes de derivar al componente generativo, reduciendo el número de llamadas a modelos grandes.
- Guardarraíles previos a la ejecución: decidir si una acción solicitada (por ejemplo, un restablecimiento de contraseña) debe ejecutarse directamente o derivarse a revisión, usando la confianza devuelta como umbral de seguridad.
- Automatización de navegador: seleccionar la siguiente acción (clic, relleno de formulario, navegación) entre un conjunto de acciones predefinidas durante la ejecución de un flujo web.
- Enrutamiento en pipelines de CI/CD o sistemas de mensajería: clasificar eventos o solicitudes entrantes en categorías de procesamiento con un modelo de 20M de parámetros que cabe en memoria de forma holgada, siempre que se valide su precisión con datos etiquetados propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye afirmaciones de latencia (p99 < 15 ms), calibración (ECE < 0,009) y precisión aritmética (99,4%) que el propio autor marca explícitamente como no verificadas y que no deben citarse. El autor recomienda medir el rendimiento en la carga de trabajo propia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 20,4M de parámetros totales, los pesos en FP32 ocupan aproximadamente 81,5 MB, en FP16 unos 40,8 MB, en int8 unos 20,4 MB y en int4 unos 10,2 MB (estimación a partir del recuento de parámetros, sin incluir la tabla hash si se almacena aparte).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada con suficiente memoria compartida pueden alojar el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 1 GB de memoria libre, y probablemente también en CPU.
- Opciones de despliegue: el paquete oficial `hastejev` (instalable desde el repositorio de GitHub) con `HasteJevEngine.from_pretrained`; al estar en formato transformers/safetensors, es compatible con cargadores estándar de PyTorch. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles de forma verificada; la afirmación de p99 < 15 ms figura como no verificada en la model card.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (motores de decisión no generativos de tamaño similar) en la información proporcionada. Como referencia de tamaño, se incluyen alternativas genéricas de clasificación, aunque la comparación directa no está documentada:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haste Jev 20m (Base) | 20,4M (3,6M entrenables) | No disponible | Decisión tipada / enrutamiento | Apache-2.0 | Hugging Face + GitHub |
| Modelos de clasificación tipo BERT-small | ~10-30M | ~512 tokens | Clasificación de texto | Variable (MIT/Apache) | Hugging Face |
| Modelos de enrutamiento basados en embeddings + kNN | Variable | No aplica | Enrutamiento | Variable | Implementación propia |

No se han publicado comparativas de rendimiento entre Haste Jev y estas alternativas en la información disponible.

## Limitaciones y advertencias

- Pesos posiblemente no entrenados: el autor advierte que según la exportación los pesos pueden ser prototipos ligera o totalmente no entrenados; la precisión de comportamiento debe considerarse desconocida hasta evaluarla con datos etiquetados.
- Métricas no verificadas: latencia p99, ECE y precisión aritmética figuran como no verificadas y no deben citarse como resultados.
- Riesgo de alucinación: al ser un motor de decisión cerrado, el riesgo no es de generación de texto libre, pero sí de seleccionar opciones incorrectas con alta confianza si el modelo no está entrenado o está mal calibrado.
- Idioma: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto: no se especifica la longitud máxima de entrada, lo que limita la planificación de integraciones con textos largos.
- Licencia: Apache-2.0 permite uso comercial, pero al tratarse de un prototipo sin evaluación publicada, su uso en producción requiere validación propia y monitorización de la calibración.
- Revisión de archivos cuantizados: revisiones antiguas de model_int8 y model_int4 pueden estar mal etiquetadas como FP32; es necesario reexportar o redescargar tras el commit indicado.
- Madurez: 75 descargas y 2 "likes" indican una adopción muy limitada; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noffy/hastejev
- Repositorio GitHub del paquete: https://github.com/racstan/hastejev
- Instalación: `pip install git+https://github.com/racstan/hastejev.git`
