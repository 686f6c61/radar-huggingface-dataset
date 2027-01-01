# skjo0c/gym-classifier

## Resumen

El modelo `gym-classifier`, publicado por el usuario `skjo0c`, es un clasificador de texto en inglés construido a partir de `sentence-transformers/paraphrase-MiniLM-L3-v2`. Su función concreta es categorizar preguntas relacionadas con el gimnasio (por ejemplo, "what was my last bench press") en una de 11 clases distintas. Se trata de un modelo especializado de nicho, no de un modelo generativo generalista, y su utilidad reside en su papel como componente de enrutamiento dentro de asistentes conversacionales o aplicaciones de seguimiento de entrenamiento.

El modelo tiene 17.394.059 parámetros totales, se distribuye en formatos ONNX y safetensors, y el tamaño del repositorio es de 0,1 GB. Está publicado bajo licencia Apache 2.0 y soporta únicamente inglés. Se entrenó con un conjunto de 1.170 preguntas de ejemplo, un volumen reducido que condiciona fuertemente su alcance.

Su relevancia práctica es acotada: resulta adecuado para prototipos y para integrar un módulo ligero de clasificación de intenciones en un asistente de fitness. Al tener cero descargas y cero "likes", y ninguna evaluación publicada, debe tratarse como un modelo experimental sin validación externa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT tipo MiniLM (base: `sentence-transformers/paraphrase-MiniLM-L3-v2`) |
| Parametros totales | 17.394.059 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Version cuantizada del modelo base mencionada en los tags (`base_model:quantized:sentence-transformers/paraphrase-MiniLM-L3-v2`); detalle de cuantizaciones concretas no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer tipo BERT: concretamente, `paraphrase-MiniLM-L3-v2`, una MiniLM de tres capas orientada a generar representaciones de oraciones (sentence embeddings) para tareas de similitud semántica y parafraseo. Sobre esta base se ha adaptado una cabeza de clasificación de texto para producir las 11 categorías de preguntas de gimnasio. La model card no detalla si la adaptación consistió en ajuste fino completo o en entrenamiento de la cabeza sobre embeddings congelados.

El dato de entrenamiento más relevante es la composición del conjunto: 1.170 preguntas de ejemplo etiquetadas en 11 clases, lo que supone una media de aproximadamente 106 ejemplos por clase si la distribución fuese uniforme (el autor no especifica el reparto). No se documenta el número de tokens totales, la procedencia del corpus, ni si se emplearon técnicas como RLHF o DPO; en un clasificador de este tipo lo habitual es el ajuste supervisado, pero ese extremo no está confirmado en la información disponible. Tampoco se describen innovaciones técnicas adicionales. La mención a una versión cuantizada del modelo base en los tags sugiere que se incluyeron artefactos ONNX optimizados o reducidos en precisión, aunque no se concreta el esquema (por ejemplo, INT8 dinámico o estático).

## Capacidades

- Clasificación de texto en inglés para 11 clases de preguntas relacionadas con el gimnasio.
- Detección de intención en consultas como "what was my last bench press", orientada a enrutar cada pregunta a la función correspondiente.
- Inferencia en formatos ONNX y safetensors, apta para despliegue ligero.
- No dispone de generación de texto: es un modelo discriminativo que devuelve etiquetas de clase.
- Soporte de tool calling / function calling: no disponible (no corresponde a un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Enrutamiento de intenciones en un asistente de fitness: el modelo recibe la pregunta del usuario y la asigna a una de las 11 categorías, permitiendo al sistema backend despachar a la API correspondiente (historial de entrenamientos, registro de marcas, consejos de ejercicio, etc.).
- Chatbot de atención en aplicaciones de gimnasio: integrado como primera capa de un pipeline conversacional, clasifica mensajes entrantes antes de responder, con coste de cómputo mínimo gracias a los 17,3 millones de parámetros.
- Análisis de encuestas y feedback de socios: permite agrupar preguntas y comentarios de usuarios en las 11 categorías para obtener métricas agregadas en un panel de analítica.
- Priorización de tickets de soporte: en un departamento de atención de una cadena de gimnasios, clasifica las consultas entrantes y las asigna a la cola adecuada (facturación, equipamiento, rutinas, etc.).
- Integración en pipelines de CI/CD de aplicaciones de wellness: como servicio ONNX de baja latencia para pruebas de regresión en clasificación de intenciones, o como componente de un microservicio separado del LLM principal.
- Prototipado de investigación sobre clasificación de dominio específico: sirve de punto de partida para comparar el rendimiento de fine-tuning de MiniLM frente a modelos mayores en tareas de intención con pocos ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para 17,3 millones de parámetros (aproximadamente 70 MB de pesos en FP32); con cuantización ONNX, en el orden de decenas de MB. La VRAM real depende del tamaño de lote y de la longitud de entrada, que no se documenta.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100, H100 ni RTX 4090. Una GPU consumer básica (por ejemplo, GTX 1660 o RTX 3060) cubre de sobra la carga esperada.
- Cabe en GPU consumer: sí, en cualquiera; también puede ejecutarse en CPU con latencias de milisegundos para entradas típicas.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), `transformers` con safetensors, `optimum` para exportación y ejecución optimizada. No se documenta compatibilidad con vLLM ni llama.cpp (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `skjo0c/gym-classifier` | 17,39 M | No disponible | Clasificación de preguntas de gimnasio (11 clases) | Apache 2.0 | Hugging Face |
| `sentence-transformers/paraphrase-MiniLM-L3-v2` (base) | ~17,4 M | No disponible | Embeddings de frases / similitud semántica | Apache 2.0 | Hugging Face |
| Clasificadores BERT-base de dominio general | ~110 M | No disponible | Clasificación de texto general | Variable | Hugging Face |

El modelo se distingue del base `paraphrase-MiniLM-L3-v2` por añadir una cabeza de clasificación específica de dominio, pero su rendimiento frente a este o frente a clasificadores BERT-base no ha sido evaluado públicamente. No se dispone de datos de benchmarks ni de estudios comparativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado con solo 1.170 ejemplos para 11 clases: riesgo alto de sobreajuste y de rendimiento pobre ante preguntas formuladas de manera distinta a las del conjunto de entrenamiento.
- Solo soporta inglés; cualquier consulta en otro idioma, incluido el español, no está cubierta.
- No es un modelo generativo: no puede responder preguntas, únicamente etiquetarlas; no debe usarse como sustituto de un asistente conversacional.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí de mala clasificación (falsos positivos y confusiones entre clases) especialmente en entradas ambiguas.
- Sin benchmarks ni evaluaciones externas publicadas; el modelo tiene cero descargas y cero "likes", lo que sugiere que no ha sido validado por la comunidad.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta auditar su comportamiento en dominios concretos.
- Licencia Apache 2.0 permite uso comercial con atribución y aviso de cambios; no obstante, el origen y las condiciones del dataset de entrenamiento no se detallan, por lo que conviene revisar la procedencia antes de un despliegue en producción.
- La longitud máxima de entrada no se especifica; entradas largas podrían truncarse por defecto según la configuración del tokenizador del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skjo0c/gym-classifier
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2
