# solitude6060/mmqa-gemma-4-e4b-zh-tw-lora

## Resumen

`solitude6060/mmqa-gemma-4-e4b-zh-tw-lora` es un adaptador LoRA de rango 16 entrenado sobre el modelo multimodal `google/gemma-4-E4B-it` para responder preguntas en chino tradicional fundamentadas en un documento de Wikipedia proporcionado (texto, imagen o ambos). Lo desarrolla el usuario de Hugging Face `solitude6060` y se publica bajo licencia CC-BY-SA-4.0, heredada del conjunto de datos de entrenamiento.

El adaptador resuelve un problema concreto de QA documental multimodal en chino tradicional: dado un documento fuente y una pregunta, el modelo debe responder solo con información del documento o rechazar explícitamente cuando la respuesta no está presente. Se entrenó con QLoRA (4-bit NF4 con doble cuantización, cómputo en BF16) sobre 8.752 filas del split oficial de entrenamiento de `ysh1257/multimodal-ir-zh-tw-qa`, con un presupuesto de contexto de 4.096 tokens e imágenes redimensionadas a un máximo de 280 tokens visuales.

Es relevante porque demuestra un flujo de ajuste eficiente (una única RTX 4090) para especializar un modelo multimodal de tamaño pequeño en una tarea de QA con rechazo calibrado, con mejoras medibles en F1 de tokens y en F1 de rechazo frente al modelo base sin adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base multimodal `google/gemma-4-E4B-it`; rango 16, alpha 32, dropout 0, aplicado a proyecciones de atención (q, k, v, o) y a las proyecciones gate, up y down del feed-forward de cada capa del decodificador de lenguaje |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en el repositorio; los parámetros del modelo base no se detallan en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (presupuesto de entrada usado en entrenamiento); la longitud máxima del modelo base no se indica |
| Tipos de cuantizacion | Entrenamiento en QLoRA con pesos base en 4-bit NormalFloat (NF4) con doble cuantización y cómputo en BF16; el adaptador se distribuye en safetensors |
| Idiomas soportados | Chino tradicional (`zh`) |
| Licencia | CC-BY-SA-4.0 (el modelo base es Apache-2.0; los datos de entrenamiento son CC-BY-SA-4.0) |
| Formato de pesos | `adapter_model.safetensors` (PEFT/LoRA); el modelo base se carga por separado desde `google/gemma-4-E4B-it` |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/gemma-4-E4B-it`, un modelo multimodal de tipo image-text-to-text. El adaptador LoRA congela el vision tower, el proyector, los embeddings y la cabeza de salida, y solo entrena las proyecciones de atención (q, k, v, o) y las proyecciones gate, up y down del feed-forward de cada capa del decodificador de lenguaje. La arquitectura interna detallada del modelo base (tipo de atención, número de capas, etc.) no se describe en la información proporcionada.

El entrenamiento usó QLoRA con pesos base en 4-bit NormalFloat y doble cuantización, cómputo en BF16, carga con Unsloth y `Transformers Trainer`. Se partió de 8.752 filas del split oficial de entrenamiento y se reservaron 989 filas de 178 documentos apartados a nivel de documento (semilla 42) como conjunto de desarrollo. La programación fue de 2 épocas, 2.188 actualizaciones del optimizador, 8 ejemplos por actualización mediante acumulación de gradientes, tasa de aprendizaje máxima de 1e-4 con calentamiento lineal de 219 pasos y decaimiento coseno hasta 0, y norma máxima de gradiente de 1.0. La pérdida se calculó solo sobre los tokens de respuesta y el fin de turno. El checkpoint publicado (paso 2188) se seleccionó por pérdida mínima de desarrollo (0.6935), evaluada cada 219 pasos. Todo el entrenamiento se realizó en una única NVIDIA RTX 4090. El modo de razonamiento (etiquetas think) se desactivó en la plantilla de chat.

## Capacidades

- Respuesta a preguntas en chino tradicional fundamentadas en un documento de Wikipedia proporcionado, usando solo el texto, solo la imagen o ambos.
- Capacidad multimodal image-text-to-text heredada del modelo base Gemma 4 E4B.
- Rechazo explícito cuando la respuesta no está en el documento, con la fórmula «提供的資料沒有提到……» y una breve indicación de la información ausente.
- Manejo de preguntas sin respuesta (unanswerable) con una decisión de rechazo calibrada (F1 de rechazo de 0.997 en el split de test oficial).
- Entrada con presupuesto de contexto de 4.096 tokens e imágenes de hasta 280 tokens visuales.
- Modo de razonamiento (etiquetas think) desactivado en la plantilla de chat usada en entrenamiento.
- No se documentan capacidades de tool calling, function calling ni uso como agente multi-paso en la información proporcionada.

## Casos de uso

- QA documental sobre artículos de Wikipedia en chino tradicional: el adaptador responde preguntas usando únicamente el texto del documento proporcionado, con rechazo cuando la respuesta no aparece, lo que lo hace adecuado para asistentes de consulta sobre corpus enciclopédicos.
- Preguntas sobre imágenes de Wikipedia: al aceptar imagen y texto en la misma entrada, puede responder preguntas cuya respuesta esté en la ilustración del artículo (por ejemplo, identificar elementos de una fotografía o diagrama del documento).
- Sistemas de búsqueda aumentada (RAG) con verificación de respuestas: el F1 de rechazo de 0.997 en el split de test oficial lo hace útil como capa de abstención cuando el documento recuperado no contiene la respuesta; no obstante, el autor advierte que las respuestas sobre documentos recuperados no se evaluaron específicamente.
- Evaluación de pipelines de QA multimodal: sirve como referencia reproducible para medir el efecto de un adaptador LoRA de rango 16 sobre un modelo base multimodal en una tarea de QA con rechazo, con métricas de F1 de tokens, F1 de caracteres y juicio por LLM.
- Asistencia a la lectura de documentación técnica en chino tradicional: dado un documento y una pregunta concreta, el modelo extrae la respuesta literal del texto con un F1 de tokens de 0.718 en el test oficial.
- Prototipado en hardware de consumo: el adaptador se entrenó en una RTX 4090 y el modelo base puede cargarse en 4-bit NF4, lo que permite desplegar el sistema completo en una GPU de gama alta de consumo para pruebas y demostraciones.
- Filtrado de preguntas sin respuesta en bases de conocimiento: la alta F1 de rechazo permite descartar consultas que el documento fuente no puede responder antes de escalarlas a un humano o a otra fuente.

## Benchmarks y rendimiento

Los resultados comparan el mismo checkpoint base con el adaptador desactivado y activado, con el documento fuente de referencia proporcionado, decodificación greedy y un máximo de 512 tokens nuevos.

| Split | Version | Token F1 | Character F1 | Short-answer token F1 | LLM judge: correct | LLM judge: wrong | Refusal F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Development (989 preguntas) | base, adaptador off | 0.542 | 0.542 | 0.294 | 0.624 | 0.131 | 0.790 |
| Development (989 preguntas) | este adaptador | 0.660 | 0.664 | 0.310 | 0.714 | 0.036 | 0.988 |
| Official test (734 preguntas) | base, adaptador off | 0.593 | 0.598 | 0.334 | 0.717 | 0.054 | 0.900 |
| Official test (734 preguntas) | este adaptador | 0.718 | 0.724 | 0.330 | 0.822 | 0.023 | 0.997 |
| Official held_out (1.000 preguntas) | base, adaptador off | 0.536 | 0.542 | 0.300 | 0.583 | 0.133 | 0.741 |
| Official held_out (1.000 preguntas) | este adaptador | 0.657 | 0.663 | 0.304 | 0.680 | 0.048 | 0.973 |

Definiciones de las métricas según el autor: Token F1 con segmentación mixta como en CMRC 2018 (cada carácter Han es un token, cada secuencia latina o de dígitos es un token); Character F1 de solapamiento de caracteres del scorer upstream del proyecto; Short-answer token F1 frente al campo `answer_short` del dataset (las preguntas sin respuesta se excluyen); LLM judge con Claude Haiku 5.5 (esfuerzo bajo) y rúbrica de tres niveles (correcto, parcialmente correcto, incorrecto); Refusal F1 de la decisión de rechazo en preguntas sin respuesta.

## Requisitos de hardware

- El adaptador se entrenó en una única NVIDIA RTX 4090 con QLoRA (pesos base en 4-bit NF4 y cómputo en BF16).
- El adaptador en sí ocupa 0,1 GB; el modelo base debe cargarse por separado desde `google/gemma-4-E4B-it`.
- El autor indica que el entrenamiento cargó el modelo base en 4-bit NF4; la carga en BF16 no se evaluó por separado.
- No se proporcionan estimaciones de VRAM para inferencia ni latencia o throughput.
- Opciones de despliegue: carga mediante `peft.PeftModel` con `transformers` (`AutoModelForImageTextToText` y `AutoProcessor`), con `device_map="auto"` y `torch_dtype="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se indica si el modelo completo cabe en GPUs de consumo distintas de la RTX 4090 usada en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `solitude6060/mmqa-gemma-4-e4b-zh-tw-lora` | No disponible (adaptador LoRA rango 16 sobre Gemma 4 E4B) | 4.096 tokens (presupuesto de entrenamiento) | QA documental multimodal en chino tradicional con rechazo | CC-BY-SA-4.0 | Hugging Face, 40 descargas |
| `google/gemma-4-E4B-it` (base) | No disponible en la información | No disponible en la información | Modelo multimodal image-text-to-text generalista | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA para QA en chino tradicional | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantitativa disponible es la del adaptador frente al mismo modelo base con el adaptador desactivado (ver tabla de benchmarks). No se han identificado en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Todas las puntuaciones se obtuvieron con el documento de referencia proporcionado; no se evaluaron respuestas sobre documentos recuperados por un sistema de búsqueda.
- Se usó una única semilla de entrenamiento y no se reportan intervalos de confianza.
- Las preguntas y respuestas de referencia fueron generadas y filtradas por modelos de lenguaje sobre documentos de Wikipedia; las métricas miden la concordancia con esas referencias.
- El juicio por LLM (Claude Haiku 5.5) se ejecutó con un único modelo y sin calibración humana.
- El adaptador está especializado solo en chino tradicional (`zh`); no se documenta soporte para otros idiomas.
- La licencia CC-BY-SA-4.0 impone obligaciones de atribución y compartición bajo la misma licencia; el texto y las imágenes de Wikipedia del dataset tienen sus propios términos de atribución.
- El modo de razonamiento (etiquetas think) está desactivado en la plantilla de chat usada en entrenamiento; usarlo con el modo activado puede degradar el comportamiento.
- El prompt de entrenamiento es específico (mensaje de sistema en chino tradicional y bloque de texto con título, cuerpo y pregunta); desviarse de ese formato no está evaluado.
- El adaptador se entrenó con el modelo base en 4-bit NF4; el rendimiento con el modelo base en BF16 no se evaluó por separado.
- El repositorio tiene 40 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/solitude6060/mmqa-gemma-4-e4b-zh-tw-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa
- Repositorio del dataset (árbol): https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
- Repositorio del modelo base (árbol): https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
