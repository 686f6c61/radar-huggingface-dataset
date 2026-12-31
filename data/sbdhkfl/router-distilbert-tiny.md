# sbdhkfl/router-distilbert-tiny

## Resumen

`router-distilbert-tiny` es un clasificador de intenciones de texto en inglés, afinado sobre `distilbert/distilbert-base-uncased` para actuar como enrutador rápido de tareas dentro del ecosistema de clasificación de intenciones bancarias (77 etiquetas, correspondientes al dataset PolyAI/banking77). Lo desarrolla el usuario de Hugging Face `sbdhkfl` como parte del proyecto "Laptop AI Suite", una colección de 10 modelos diminutos entrenados en un portátil Intel i7-1260P con 16 GB de RAM y sin GPU CUDA.

El modelo resuelve un problema concreto: clasificar una frase de usuario en una de 77 intenciones bancarias con una latencia baja y sin requisitos de GPU, de modo que pueda utilizarse como primera etapa de enrutamiento en un pipeline más grande (por ejemplo, dirigir cada consulta a un sub-agente, a una herramienta o a un modelo generativo mayor).

Es relevante porque demuestra que un transformer pequeño de 67 millones de parámetros puede alcanzar un 93 % de exactitud en una tarea de 77 clases con solo 1.800 ejemplos de entrenamiento y 90 pasos de optimización, lo que lo hace desplegable en CPU, en dispositivos de borde o en entornos con presupuesto de cómputo muy limitado. El repositorio pesa 0,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilación de BERT-base, 6 capas) |
| Parametros totales | 67.012.685 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base DistilBERT admite 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización posterior a través de transformers/ONNX si se convierte) |
| Idiomas soportados | no disponible en los metadatos; el modelo base es `distilbert-base-uncased` (inglés) y el dataset Banking77 es en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tarea (pipeline) | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de ajuste | PolyAI/banking77 |
| Etiquetas | 77 intenciones bancarias |
| Repo size | 0.3 GB |

## Arquitectura y entrenamiento

El modelo es un DistilBERT (`distilbert-base-uncased`) con una cabeza de clasificación de secuencias para 77 clases. DistilBERT es un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT-base, con aproximadamente 67 millones de parámetros, lo que reduce el coste computacional frente al BERT-base original (110 millones) manteniendo una calidad razonable en tareas de comprensión.

El ajuste se realizó sobre el dataset PolyAI/banking77 con 1.800 filas de entrenamiento y 300 de evaluación, durante 90 pasos de optimización. El entrenamiento completo tardó 381,2 segundos en una CPU Intel i7-1260P con 16 GB de RAM, lo que confirma que la tarea es completamente viable sin GPU. La pérdida final reportada es 0,2371 y la exactitud de evaluación es 0,93 sobre el subconjunto de 300 ejemplos. No se documenta en la información disponible el uso de RLHF, DPO, aumentación de datos ni técnicas de decodificación especulativa. Tampoco se detalla la composición exacta del dataset más allá de las 77 intenciones de Banking77.

## Capacidades

- Clasificación de texto en 77 intenciones bancarias (por ejemplo: `card_arrival`, `card_delivery_estimate`, `lost_or_stolen_card`, `card_not_working`).
- Enrutamiento rápido de tareas o intenciones para pipelines de agentes o sistemas de atención al cliente.
- Inferencia en CPU con latencia baja, adecuada para entornos sin GPU.
- Compatible con la librería `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`).
- Etiqueta `text-embeddings-inference` y `endpoints_compatible` en los metadatos, lo que indica compatibilidad con infraestructura de endpoints de Hugging Face.
- No dispone de generación de texto, razonamiento libre, tool calling, capacidades multimodales ni modo de pensamiento.
- Capacidades multilingües no documentadas; el modelo base es inglés sin distinción de mayúsculas.

## Casos de uso

- Enrutamiento de consultas en atención al cliente bancaria: el modelo clasifica la frase del usuario en una de las 77 intenciones y redirige la conversación al flujo o agente especializado correspondiente.
- Pre-filtro en pipelines con LLM: se usa como primera etapa para decidir si una consulta debe pasar a un modelo generativo mayor o resolverse con una regla o una plantilla, reduciendo el coste de inferencia.
- Clasificación de tickets de soporte: asignación automática de categoría a mensajes entrantes a partir de la intención detectada.
- Sistemas de voz o chat en tiempo real: gracias a su tamaño reducido y a la inferencia en CPU, puede ejecutarse en dispositivos de borde o en servidores modestos con baja latencia.
- Análisis de conversaciones y control de calidad: etiquetado masivo de transcripciones de chats para medir la distribución de intenciones atendidas.
- Integración con herramientas de despliegue de Hugging Face: su compatibilidad con endpoints y text-embeddings-inference permite publicarlo como servicio de clasificación sin infraestructura adicional.
- Selección de herramientas en agentes: usar la intención predicha como clave para elegir qué función o API invocar en un flujo determinista.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud de evaluación (300 ejemplos, Banking77) | 0,93 |
| Pérdida final | 0,2371 |
| Filas de entrenamiento | 1.800 |
| Filas de evaluación | 300 |
| Pasos de entrenamiento | 90 |
| Tiempo de entrenamiento | 381,2 s en Intel i7-1260P (CPU) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. Los ejemplos de evaluación de la model card muestran errores ocasionales entre intenciones próximas (por ejemplo, `card_arrival` confundido con `card_delivery_estimate` o `lost_or_stolen_card`).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 67 millones de parámetros en fp32, lo que supone aproximadamente 268 MB de pesos; en fp16 unos 134 MB. En la práctica, la inferencia puede ejecutarse en CPU con menos de 1 GB de RAM.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna. En GPU, cualquier tarjeta con al menos 1 GB de memoria (GTX 1050, RTX 3060, RTX 4090, A100, H100) es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual, incluso en iGPU o en CPU sin acelerador.
- Opciones de despliegue: `transformers` (referencia), `text-embeddings-inference`, endpoints de Hugging Face; al ser un modelo estándar de transformers, puede convertirse a ONNX o a formatos compatibles con llama.cpp/Ollama si se desea, aunque no se documenta en la ficha del autor.
- Latencia y throughput: no se han publicado mediciones de latencia o throughput en la información disponible. Como referencia, el tiempo de entrenamiento de 90 pasos fue de 381,2 s en CPU, lo que da una idea del coste por paso en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sbdhkfl/router-distilbert-tiny` | 67.012.685 | no disponible (base: 512 tokens) | Clasificación de intenciones (77 clases, Banking77) | Apache-2.0 | Hugging Face |
| `distilbert/distilbert-base-uncased` | ~66M | 512 tokens | Modelo base preentrenado (representaciones) | Apache-2.0 | Hugging Face |
| Modelos afinados en Banking77 (p. ej. variantes de BERT-base) | ~110M | 512 tokens | Clasificación de intenciones bancarias | variable según autor | Hugging Face (no disponible en esta búsqueda) |

No se dispone de resultados comparativos de benchmarks frente a alternativas en la información proporcionada. La ventaja principal frente a un BERT-base afinado en la misma tarea es el menor tamaño y la capacidad de entrenamiento e inferencia en CPU, a costa de una exactitud potencialmente menor.

## Limitaciones y advertencias

- El modelo está entrenado únicamente con 1.800 ejemplos de Banking77 y 90 pasos de optimización; la exactitud de 0,93 procede de un subconjunto de evaluación de 300 ejemplos, lo que introduce incertidumbre estadística.
- Solo cubre las 77 intenciones de Banking77 y el dominio bancario; fuera de ese dominio o con intenciones nuevas, las predicciones no son fiables.
- El modelo base es inglés; no se documenta soporte multilingüe y las consultas en otros idiomas probablemente degraden la precisión.
- Los ejemplos de la model card muestran confusiones entre intenciones semánticamente cercanas (`card_arrival` frente a `card_delivery_estimate`, `lost_or_stolen_card`, `card_not_working`), por lo que conviene revisar los umbrales de confianza en producción.
- No genera texto ni razona: es exclusivamente un clasificador. No debe usarse como LLM.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos de intención) que puede derivar en respuestas incorrectas si se usa como enrutador automático.
- La licencia Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no obstante, la ausencia de documentación detallada sobre el proceso de entrenamiento y datos aconseja validar el modelo antes de desplegarlo en producción.
- Los metadatos indican 0 descargas y 0 likes en el momento de la consulta, lo que refleja que el modelo no tiene un historial de uso público verificable.

## Enlaces

- Hugging Face: https://huggingface.co/sbdhkfl/router-distilbert-tiny
- Repositorio del proyecto (Laptop AI Suite): https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: PolyAI/banking77 (disponible en Hugging Face)
