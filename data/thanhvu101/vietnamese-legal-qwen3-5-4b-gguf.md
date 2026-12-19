# ThanhVu101/Vietnamese-Legal-Qwen3.5-4B-GGUF

## Resumen

Vietnamese Legal Qwen3.5-4B (GGUF) es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario ThanhVu101, orientado a responder preguntas de derecho civil vietnamita fundamentadas en articulos legales proporcionados en el propio prompt. El modelo cubre la fase de generacion de respuestas dentro de un sistema RAG (retrieval-augmented generation): recibe un bloque de contexto con articulos legales y una pregunta, y produce una respuesta que cita dichos articulos.

El LoRA se fusiono en los pesos y se cuantizo a Q4_K_M para su uso con Ollama y llama.cpp. El repositorio incluye el archivo de lenguaje cuantizado (2,6 GB), el proyector de vision sin modificar (mmproj-F16.gguf, 0,68 GB) y un Modelfile para crear el modelo en Ollama. El modelo base tiene 4.205.751.296 parametros y la arquitectura de Qwen3.5-4B, que combina atencion estandar y atencion lineal en sus capas de lenguaje.

Su relevancia radica en ser un ejemplo de especializacion de un modelo pequeno (4B) en un dominio juridico concreto y un idioma de bajos recursos como el vietnamita, con evaluacion cuantitativa publicada y despliegue directo en entornos locales mediante cuantizacion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B, con capas de atencion estandar y atencion lineal; incluye torre de vision (proyector mmproj) |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max); longitud maxima del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en F16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0-and-llama3.1 (other) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal (image-text-to-text) con atencion lineal en parte de sus capas. El ajuste se realizo con LoRA de rango 16 y alpha 32 aplicado a todas las capas de lenguaje (atencion, atencion lineal y MLP), dejando la torre de vision sin entrenar. Se entrenaron 2 epocas con tasa de aprendizaje 2e-4 y una longitud maxima de 4.096 tokens, seleccionando el mejor checkpoint por perdida de evaluacion (0,1936).

Los datos provienen de la configuracion `answers` (split `train`) del dataset ThanhVu101/Vietnamese-Legal-QA: 4.555 muestras de entrenamiento y 299 de evaluacion. Las respuestas fueron generadas por google/gemma-4-12b-qat y filtradas automaticamente, sin revision por parte de abogados. Los prompts de entrenamiento combinaron aproximadamente un 50% con el formato de contexto y pregunta documentado y un 50% con el formato propio de la aplicacion RAG del autor. El modelo se entreno con el modo de razonamiento desactivado (etiquetas think deshabilitadas en la API, `"think": false`).

## Capacidades

- Generacion de respuestas juridicas en vietnamita fundamentadas en articulos legales incluidos en el contexto.
- Cita de articulos del contexto proporcionado, con una tasa de recall frente al profesor de 0,898-0,909 segun el formato de prompt.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), con el proyector de vision sin ajustar.
- Conversacion multi-turno (tag `conversational`).
- Compatible con endpoints y despliegue via Ollama.
- No incluye modo de razonamiento activo: fue entrenado con el pensamiento desactivado.
- No dispone de tool calling ni de capacidades de agente documentadas.

## Casos de uso

- Asistente juridico en un sistema RAG: el modelo recibe los articulos recuperados por el retriever en el bloque de contexto y genera una respuesta que los cita; su entrenamiento especifico en este formato reduce las citas de articulos ausentes del contexto (0,5% frente al 2,4% del modelo base).
- Atencion al ciudadano en portales de derecho civil: respuestas en vietnamita sobre procedimientos civiles con trazabilidad a articulos concretos, desplegable en Ollama sobre hardware local.
- Revision de borradores legales: dado un articulo y una pregunta sobre su aplicacion, el modelo redacta una explicacion citando la norma relevante.
- Clasificacion y respuesta de consultas juridicas en mesa de ayuda: con el formato de prompt de la aplicacion RAG, el modelo atiende consultas de usuarios finales en vietnamita con temperatura 0 para respuestas reproducibles.
- Prototipado de pipelines RAG juridicos: el modelo sirve como componente de generacion en experimentos de recuperacion y evaluacion, con un coste de inferencia bajo (4B cuantizado a Q4_K_M).
- Despliegue en entornos con recursos limitados: el archivo Q4_K_M de 2,6 GB cabe en GPU de consumo y permite inferencia local sin conexion a servicios en la nube.
- Analisis de documentos con imagen (capacidad heredada): al mantener el proyector de vision, puede procesar entradas image-text-to-text, aunque el ajuste no se realizo sobre datos visuales.

## Benchmarks y rendimiento

Evaluacion sobre 210 preguntas del split `test` (70 generales, 70 de busqueda de articulo y 70 situacionales), generadas con Ollama a temperatura 0 y con el pensamiento desactivado. *ft* = este modelo; *base* = qwen3.5:4b; *few-shot* = qwen3.5:4b con 3 ejemplos; *app* y *student* = los dos formatos de prompt.

| Sistema | Recall de articulos vs. profesor | Cita articulos ausentes del contexto | Caracteres chinos en la salida |
|---|---:|---:|---:|
| ft (app) | 0,898 | 0,5% | 0,5% |
| base (app) | 0,822 | 2,4% | 0% |
| ft (student) | 0,909 | 1,0% | 0% |
| base (student) | 0,846 | 4,8% | 1,4% |
| few-shot (student) | 0,856 | 7,1% | 2,4% |

Comparacion por pares juzgada por google/gemma-4-12b-qat, con cada pregunta evaluada dos veces en orden A/B intercambiado (0,5 = empate):

| Par | Puntuacion de ft | IC 95% |
|---|---:|---|
| ft vs base (app) | 0,773 | [0,725, 0,821] |
| ft vs base (student) | 0,704 | [0,654, 0,754] |
| ft vs few-shot (student) | 0,718 | [0,664, 0,768] |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M pesa 2,6 GB; con el proyector de vision F16 (0,68 GB) y la caché KV, el consumo se situa aproximadamente entre 3,5 y 4,5 GB, dependiendo de la longitud de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060 6GB, RTX 4060 8GB).
- Opciones de despliegue: Ollama (via `Modelfile` incluido), llama.cpp; el modelo es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisito de version: necesita una version de Ollama que soporte qwen3.5:4b.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vietnamese Legal Qwen3.5-4B (ft) | 4B | 4.096 (entrenamiento) | Recall 0,898-0,909; 0,5-1,0% de citas fuera de contexto | apache-2.0-and-llama3.1 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Recall 0,822-0,846; 2,4-4,8% de citas fuera de contexto | Apache-2.0 | Pesos originales y GGUF |
| Qwen3.5-4B few-shot | 4B | no disponible | Recall 0,856; 7,1% de citas fuera de contexto | Apache-2.0 | GGUF en Ollama |

## Limitaciones y advertencias

- El juez de la evaluacion (google/gemma-4-12b-qat) es tambien el profesor que genero las respuestas de entrenamiento, por lo que puede favorecer el estilo del ajuste fino.
- Los datos de entrenamiento son generados por un LLM y filtrados automaticamente, sin revision por abogados.
- Cobertura limitada al derecho civil y al procedimiento civil vietnamitas.
- Emite ocasionalmente caracteres chinos en la respuesta (1 de 210 con el prompt de aplicacion).
- El modelo espera contexto: sin articulos legales en el prompt su rendimiento no supera al del modelo base.
- Fue entrenado con el pensamiento desactivado; debe invocarse con `"think": false`.
- No es asesoramiento legal.
- Restricciones de licencia: los pesos base son Apache-2.0, pero las preguntas del set de entrenamiento fueron generadas por Llama-3.1-8B-Instruct, sujeto a la Llama 3.1 Community License; el uso comercial debe verificar el cumplimiento de ambas licencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThanhVu101/Vietnamese-Legal-Qwen3.5-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ThanhVu101/Vietnamese-Legal-QA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
