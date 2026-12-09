# tiagozip/undyne

## Resumen

undyne es un modelo de clasificación de tokens (token classification) de 33,2 millones de parámetros desarrollado por tiagozip, cuyo objetivo es extraer y resaltar los fragmentos de un párrafo que responden a una pregunta, o identificar las afirmaciones centrales cuando no se proporciona pregunta alguna. Se trata de un modelo BERT destilado a partir de microsoft/MiniLM-L12-H384-uncased (12 capas, 384 dimensiones ocultas), reentrenado específicamente para la tarea de "highlighting" o resaltado de spans relevantes, lo que lo convierte en una pieza útil para sistemas de búsqueda, resumen extractivo y interfaces de lectura asistida.

El modelo resuelve un problema concreto: dado un texto y una consulta, devolver los offsets de caracteres de los fragmentos más relevantes, en lugar de generar una respuesta libre. Esto lo hace especialmente adecuado para pipelines de recuperación aumentada (RAG) donde se necesita señalar la evidencia en la fuente original, o para interfaces que resaltan pasajes clave en documentación. Su tamaño reducido (0,4 GB de repo, 133 MB en fp32 y hasta 21 MB en la variante ONNX ligera) permite desplegarlo en CPU y en entornos con recursos limitados.

Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) a los grandes modelos generativos para tareas de extracción de evidencia, con exportaciones ONNX optimizadas para inferencia en producción. No obstante, su alcance es limitado: solo inglés, entrenado sobre texto de estilo búsqueda/enciclopédico, y sin capacidades generativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MiniLM-L12-H384-uncased destilado) |
| Parámetros totales | 33.213.315 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32, int8 (ONNX), variante "light" ONNX |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

undyne se basa en microsoft/MiniLM-L12-H384-uncased, un transformer BERT de 12 capas y 384 dimensiones ocultas obtenido mediante destilación de conocimiento. Sobre esta base, el autor ha realizado un ajuste fino para token classification orientado a la detección de spans relevantes, con una cabeza de clasificación que etiqueta cada token como parte o no del fragmento a resaltar. El modelo se distribuye en formato safetensors y también en ONNX (fp32, int8 y una variante "light" de 21 MB).

Los datos de entrenamiento provienen de párrafos de GooAQ, MS MARCO, Natural Questions, ELI5, texto de artículos de Encyclopaedia Britannica y SQuAD v1.1. Esta composición está orientada a texto de estilo búsqueda, entradas enciclopédicas y respuestas de asistente. No se especifica en la información disponible el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de clasificación de este tipo). La innovación principal es la especialización en la tarea de resaltado con y sin pregunta, junto con las exportaciones ONNX cuantizadas para despliegue eficiente.

## Capacidades

- Extracción de spans relevantes: dado un párrafo y una pregunta, devuelve los offsets de caracteres de los fragmentos que responden a la consulta.
- Resaltado sin pregunta: identifica las afirmaciones centrales de un párrafo cuando no se proporciona consulta.
- Salida en Markdown: el método `highlight` devuelve el texto con los spans envueltos en `** **`.
- Clasificación de tokens a nivel de carácter: útil para interfaces de lectura y resaltado.
- Soporte de inferencia en CPU mediante exportaciones ONNX (fp32, int8 y light).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo generativo).
- Capacidades multilingües limitadas: solo inglés; funciona de forma aproximada en francés y español, pero no fue entrenado en esos idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Resaltado de evidencia en RAG: tras recuperar un pasaje, undyne señala el fragmento exacto que responde a la consulta del usuario, permitiendo citar la fuente con precisión y reducir la carga cognitiva en interfaces de lectura.
- Búsqueda con resaltado de resultados: en un motor de búsqueda interno o en una base documental, el modelo devuelve los spans relevantes para cada consulta, mejorando la experiencia frente a un simple listado de enlaces.
- Resumen extractivo ligero: sin pregunta, identifica las afirmaciones centrales de un párrafo, lo que permite generar resúmenes de una o dos frases a partir de artículos enciclopédicos o documentación.
- Asistentes de lectura y estudio: integrado en una extensión o lector, resalta automáticamente las ideas clave de un texto o las respuestas a preguntas del estudiante, con inferencia en CPU gracias a las variantes ONNX.
- Moderación y verificación de afirmaciones: localizar la frase concreta que sustenta una aseveración en un documento para tareas de fact-checking o auditoría de contenido.
- Preprocesado en pipelines de NLP: como paso previo a un modelo generativo, undyne extrae los spans candidatos y reduce el contexto enviado al LLM, ahorrando tokens y coste.
- Atención al cliente basada en base de conocimiento: resaltar el fragmento exacto de la FAQ o manual que responde a la consulta del cliente, con despliegue en CPU y baja latencia.

## Benchmarks y rendimiento

La model card incluye métricas de las variantes ONNX, pero no especifica qué métrica corresponde (probablemente una medida de calidad del resaltado, como F1 o exactitud). Se presentan tal cual:

| Archivo | Tamaño | Con pregunta | Sin pregunta |
|---|---|---|---|
| `onnx/model.onnx` | 133 MB | fp32 | fp32 |
| `onnx/model_int8.onnx` | 34 MB | 0.716 | 0.497 |
| `onnx/model_light.onnx` | 21 MB | 0.709 | 0.505 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo de clasificación de tokens de este tipo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (33 M de parámetros, ~133 MB de pesos); ~34 MB en int8 y ~21 MB en la variante light.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona sin problema en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque el modelo está claramente orientado a CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde; también se ejecuta en CPU con latencias bajas.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, y potencialmente integración en pipelines con Hugging Face Inference Endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en CPU para párrafos típicos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiagozip/undyne | 33,2 M | no disponible | Resaltado de spans / QA extractivo | Apache 2.0 | Hugging Face |
| microsoft/MiniLM-L12-H384-uncased | ~33 M | 512 tokens (típico BERT) | Representaciones de frases | MIT | Hugging Face |
| Modelos QA extractivos tipo BERT-base (p. ej. deepset/bert-base-cased-squad2) | ~110 M | 512 tokens | QA extractivo | MIT/Apache 2.0 | Hugging Face |

undyne se diferencia de MiniLM en que está especializado en resaltado con y sin pregunta, y de los modelos QA extractivos clásicos en que devuelve múltiples spans y funciona también sin consulta, con un tamaño tres veces menor que BERT-base.

## Limitaciones y advertencias

- Solo inglés: el rendimiento en otros idiomas, incluido el español, es aproximado y no fiable.
- Entrenado sobre texto de estilo búsqueda y enciclopédico; degrada en código fuente, tablas densas y poesía.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto), pero puede seleccionar spans irrelevantes o incompletos si el texto se aleja de la distribución de entrenamiento.
- Sin datos publicados sobre sesgos; al entrenarse con datasets como MS MARCO o Natural Questions, puede heredar sesgos de dominio y de estilo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de origen (SQuAD v1.1 es CC BY-SA 4.0) si se redistribuyen datos derivados.
- No es un modelo generativo: no responde preguntas por sí mismo, solo resalta fragmentos; requiere integrarse en un pipeline.
- Longitud de contexto no documentada; al derivar de MiniLM, es probable que herede el límite de 512 tokens, pero no se confirma en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiagozip/undyne
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Banner del modelo: https://raw.githubusercontent.com/gist/tiagozip/97059a8531487a75c470a8396dcb0e05/raw/cf0096dee53f8e2a75466271dc5227bf670ff138/banner.svg
- SQuAD v1.1 (Rajpurkar et al., 2016): https://rajpurkar.github.io/SQuAD-explorer/
- GooAQ: https://github.com/allenai/gooaq
- MS MARCO: https://microsoft.github.io/msmarco/
- Natural Questions: https://ai.google.com/research/NaturalQuestions
- ELI5: https://facebookresearch.github.io/ELI5/
