# suryavanshi/halo-order-changes

## Resumen

Halo-order-changes es un adaptador LoRA de extracción de información desarrollado por el usuario suryavanshi para la competición White Circle Halo. Se construye sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (4.000 millones de parámetros) y está especializado en una tarea muy concreta: extraer de una transcripción de atención al cliente tres campos finales relativos a un pedido, a saber, la velocidad de envío solicitada, la petición de envoltorio de regalo y la solicitud de cancelación.

El adaptador resuelve el problema de consolidar cambios de pedido expresados de forma conversacional, incluyendo correcciones, retractaciones y menciones a otros pedidos distintos. El modelo debe resolver la ambigüedad del diálogo y devolver únicamente el estado final de los tres campos, lo que lo hace útil como componente de un pipeline de gestión de pedidos asistido por IA.

Es relevante por su enfoque de dominio estrecho: en lugar de un modelo generalista, se opta por un ajuste fino supervisado sobre un modelo pequeño y eficiente, entrenado con diálogos sintéticos en inglés generados a partir de plantillas. El repositorio es de tamaño reducido (0,1 GB), lo que refleja que solo se distribuyen los pesos del adaptador y no el modelo base completo. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros, en la revisión cdbee75f17c01a7cc42f958dc650907174af0554. La técnica empleada es LoRA mediante la librería PEFT, lo que implica que solo se entrenan y distribuyen las matrices de bajo rango, manteniendo congelados los pesos del modelo base.

El entrenamiento consistió en un ajuste fino supervisado con pérdida calculada únicamente sobre la completación (completion-only supervised fine-tuning), es decir, sin penalizar los tokens del prompt. Los datos son diálogos sintéticos en inglés generados a partir de plantillas, con particiones de entrenamiento y evaluación construidas a partir de plantillas de diálogo y formulaciones de petición escritas de forma separada. Los diálogos incluyen cambios explícitos, correcciones, retractaciones y menciones a otros pedidos, lo que entrena al modelo para distinguir el pedido objetivo y resolver el estado final de cada campo. No se menciona en la información disponible el uso de RLHF, DPO ni innovaciones de decodificación específicas.

## Capacidades

- Extracción de campos estructurados a partir de transcripciones de atención al cliente: velocidad de envío final, envoltorio de regalo y cancelación.
- Resolución de cambios, correcciones y retractaciones a lo largo de un diálogo multi-turno.
- Desambiguación entre el pedido objetivo y menciones a otros pedidos distintos.
- Generación de texto en inglés orientada a la tarea de extracción.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del propio diálogo.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Automatización de gestión de cambios de pedido: el adaptador procesa la transcripción de un chat de soporte y devuelve los tres campos finales, que un sistema de gestión de pedidos puede revisar y aplicar, reduciendo la intervención manual en cambios repetitivos.
- Triaje de solicitudes de cancelación: al extraer explícitamente la petición de cancelación, permite enrutar automáticamente estos casos a un flujo específico antes de que un agente humano los valide.
- Detección de cambios de velocidad de envío: útil en comercio electrónico para actualizar la opción de envío elegida por el cliente cuando este la modifica durante la conversación, evitando errores por leer solo el primer mensaje.
- Procesamiento de peticiones de envoltorio de regalo: extrae la preferencia final de envoltorio para pasarla al sistema de preparación de pedidos, con verificación posterior.
- Asistencia a agentes humanos: el resultado de extracción se muestra al agente como resumen estructurado del estado del pedido, acelerando la revisión de conversaciones largas con correcciones.
- Prototipado rápido de pipelines de extracción: al ser un adaptador LoRA pequeño sobre un modelo de 4B, permite desplegar y evaluar la tarea en infraestructura modesta antes de invertir en modelos mayores.
- Investigación sobre ajuste fino con datos sintéticos: sirve como ejemplo reproducible de entrenamiento completion-only con plantillas separadas para train y eval en una tarea de extracción de dominio cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 0,1 GB en disco; el requisito real de VRAM lo determina el modelo base Qwen3-4B-Instruct-2507.
- Inferencia en precisión completa (fp16/bf16) del modelo base de 4B: en torno a 8-10 GB de VRAM, estimación orientativa no confirmada en la información disponible.
- Cuantización a 8 bits: aproximadamente 4-5 GB de VRAM; a 4 bits: aproximadamente 2,5-3 GB, estimaciones orientativas.
- GPU recomendadas: A100 o H100 para despliegues con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16; GPUs consumer de 8 GB o más podrían alojar el modelo base cuantizado a 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y fusionar o aplicar el adaptador; compatible con frameworks que soportan PEFT, como Hugging Face Transformers con PEFT, vLLM (con soporte de LoRA) o TGI. No se distribuye en formato GGUF, por lo que su uso en llama.cpp u Ollama requeriría conversión previa no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suryavanshi/halo-order-changes | 4B (base) + LoRA | no disponible | Extracción de campos de pedido | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Generación general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de extracción de entidades genéricos | variable | variable | NER / extracción | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad; el adaptador es de nicho y no existen alternativas directamente equivalentes documentadas en la información disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con diálogos sintéticos en inglés; el rendimiento sobre conversaciones reales no está validado en la información disponible.
- El propio autor advierte que la salida es un resultado de extracción para revisión y que un sistema de gestión de pedidos debe verificarlo antes de aplicar cambios.
- Riesgo de alucinación inherente a los modelos generativos: puede inferir valores de campos no expresados o confundir el pedido objetivo con otros mencionados.
- Cobertura limitada a tres campos (velocidad de envío, envoltorio de regalo, cancelación); no está diseñado para otras extracciones.
- Solo soporta inglés; no se documenta comportamiento en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B-Instruct-2507, que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan evaluaciones cuantitativas, por lo que no es posible estimar precisión o recall de la extracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryavanshi/halo-order-changes
- Dataset de entrenamiento: https://huggingface.co/datasets/suryavanshi/halo-order-changes
- Writeup de la competición: https://huggingface.co/spaces/suryavanshi/halo-order-changes
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
