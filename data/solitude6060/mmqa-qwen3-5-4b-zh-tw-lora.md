# solitude6060/mmqa-qwen3.5-4b-zh-tw-lora

## Resumen

El modelo `solitude6060/mmqa-qwen3.5-4b-zh-tw-lora` es un adaptador LoRA de rango 16 desarrollado por el usuario solitude6060 sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es responder preguntas en chino tradicional sobre un documento de Wikipedia proporcionado, ya sea a partir de su texto, de su imagen o de ambos. El adaptador fue entrenado mediante QLoRA sobre el conjunto de datos ysh1257/multimodal-ir-zh-tw-qa y seleccionado en el paso de optimizador 1095 por pérdida mínima de desarrollo (0,6728).

El modelo resuelve un problema concreto de question answering fundamentado en documentos (document-grounded QA) en chino tradicional, una tarea en la que el modelo base muestra debilidades notables. Según las métricas publicadas, el adaptador mejora el Token F1 de 0,517 a 0,708 en el split de test oficial y reduce la tasa de respuestas incorrectas según el juez LLM de 0,101 a 0,030. Es relevante porque demuestra que un ajuste LoRA ligero (0,1 GB de pesos) puede especializar un modelo multimodal de 4B parámetros para una tarea concreta con recursos de una sola GPU de consumo.

El modelo tiene 4.000 millones de parámetros (heredados del base), admite entrada de texto e imagen y está etiquetado únicamente para el idioma chino (zh). Se distribuye bajo licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con adaptador LoRA de rango 16 |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto de entrada de 4.096 tokens; imágenes redimensionadas a un máximo de 280 tokens visuales |
| Tipos de cuantizacion | Entrenamiento en QLoRA con pesos base en 4-bit NormalFloat con doble cuantización; el adaptador se distribuye en safetensors (precisión no especificada) |
| Idiomas soportados | Chino tradicional (zh) |
| Licencia | CC-BY-SA-4.0 (modelo base: Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atención, las proyecciones de entrada y salida de Gated DeltaNet y las proyecciones gate, up y down del feed-forward de cada capa del decodificador de lenguaje del modelo base Qwen3.5-4B. La torre de visión, el proyector, los embeddings y la cabeza de salida permanecen congelados. El adaptador tiene rango 16, alpha 32 y dropout 0.

El entrenamiento se realizó con QLoRA: pesos base en 4-bit NormalFloat con doble cuantización, cómputo en BF16, carga con Unsloth y Transformers Trainer. Se usaron 8.752 filas de entrenamiento del split oficial y 989 filas de 178 documentos reservados como conjunto de desarrollo (división a nivel de documento, semilla 42). El cronograma fue de 2 épocas, 2.188 actualizaciones del optimizador, 8 ejemplos por actualización mediante acumulación de gradientes, tasa de aprendizaje máxima de 1e-4, calentamiento lineal de 219 pasos y decaimiento coseno hasta 0, con norma máxima de gradiente 1,0. La pérdida se calculó solo sobre los tokens de respuesta y el fin de turno. El entrenamiento se ejecutó en una única NVIDIA RTX 4090. El modo de razonamiento (etiquetas think) se desactivó en la plantilla de chat.

## Capacidades

- Generación de respuestas en chino tradicional fundamentadas en un documento de texto proporcionado.
- Respuesta a preguntas sobre imágenes (image-text-to-text) mediante la torre de visión del modelo base.
- Respuesta a preguntas que combinan texto e imagen del mismo documento.
- Gestión de preguntas no respondibles: el adaptador aprende a rechazar y a explicar qué información falta (Refusal F1 de 0,991 en test oficial).
- Capacidad de respuesta breve y concisa (evaluada con el campo `answer_short` del conjunto de datos).
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingües limitadas al chino tradicional según la etiqueta de idioma.

## Casos de uso

- Atención al cliente sobre documentación interna: el modelo puede responder preguntas de empleados o clientes basándose en un documento de referencia proporcionado, rechazando explícitamente cuando la respuesta no está en el documento, lo que reduce el riesgo de alucinación en entornos corporativos.
- QA sobre artículos de Wikipedia en chino tradicional: permite construir un asistente que responde preguntas sobre el texto y las imágenes de un artículo concreto, útil para plataformas educativas o enciclopédicas.
- Extracción de información de documentos con imágenes: al soportar entrada multimodal, puede responder preguntas sobre diagramas, mapas o fotografías incluidas en un documento junto con su texto.
- Sistemas de búsqueda aumentada (RAG) con verificación de rechazo: el alto Refusal F1 (0,991) lo hace adecuado para pipelines donde es crítico que el modelo admita cuándo no tiene información, aunque el autor advierte que no se evaluó con documentos recuperados sino con el documento oro.
- Evaluación de calidad de respuestas en chino tradicional: puede usarse como componente en pipelines de anotación o verificación de respuestas generadas por otros modelos.
- Asistente educativo para estudiantes de chino tradicional: responde preguntas sobre material de estudio proporcionado (texto e imágenes) con respuestas breves y fundamentadas.
- Prototipado rápido en una sola GPU de consumo: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 4B, puede desplegarse en una RTX 4090 para experimentación e iteración sin infraestructura de servidor.

## Benchmarks y rendimiento

Los resultados comparan el modelo base con el adaptador desactivado y activado, con el documento fuente oro proporcionado, decodificación greedy y un máximo de 512 tokens nuevos.

| Split | Versión | Token F1 | Character F1 | Short-answer token F1 | LLM judge: correct | LLM judge: wrong | Refusal F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Development (989 preguntas) | base, adaptador off | 0,480 | 0,485 | 0,192 | 0,671 | 0,182 | 0,725 |
| Development (989 preguntas) | este adaptador | 0,656 | 0,658 | 0,360 | 0,709 | 0,041 | 0,983 |
| Official test (734 preguntas) | base, adaptador off | 0,517 | 0,529 | 0,212 | 0,757 | 0,101 | 0,843 |
| Official test (734 preguntas) | este adaptador | 0,708 | 0,714 | 0,349 | 0,792 | 0,030 | 0,991 |
| Official held_out (1.000 preguntas) | base, adaptador off | 0,457 | 0,467 | 0,178 | 0,621 | 0,201 | 0,623 |
| Official held_out (1.000 preguntas) | este adaptador | 0,657 | 0,665 | 0,341 | 0,662 | 0,037 | 0,977 |

Notas sobre las métricas: Token F1 usa segmentación mixta como en CMRC 2018 (cada carácter Han es un token, cada secuencia latina o de dígitos es un token). Character F1 es el solapamiento de caracteres del scorer upstream del proyecto. Short-answer token F1 se calcula contra el campo `answer_short` (las preguntas no respondibles se excluyen). El juez LLM es Claude Haiku 5.5 con rúbrica de tres niveles (correcto, parcialmente correcto, incorrecto). Refusal F1 mide la decisión de rechazo en preguntas no respondibles.

## Requisitos de hardware

- El entrenamiento se realizó en una única NVIDIA RTX 4090 con QLoRA (pesos base en 4-bit NF4).
- El adaptador ocupa 0,1 GB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8 GB de VRAM, y en 4-bit alrededor de 2-3 GB, por lo que cabe en GPUs de consumo como RTX 4090, RTX 3090 o incluso RTX 4070.
- El autor indica que la carga en BF16 no fue evaluada separadamente; el entrenamiento cargó el base en 4-bit NF4.
- Opciones de despliegue: PEFT + Transformers (según el ejemplo de uso de la model card). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparativa interna de la model card es contra el propio modelo base Qwen3.5-4B con el adaptador desactivado, cuyos resultados se incluyen en la sección de benchmarks. No se han publicado comparaciones con otros adaptadores LoRA para QA en chino tradicional ni con modelos multimodales de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Todas las puntuaciones se obtuvieron con el documento oro proporcionado; no se evaluó el rendimiento con documentos recuperados por un sistema de búsqueda.
- Se usó una sola semilla de entrenamiento y no se reportan intervalos de confianza.
- Las preguntas y respuestas de referencia fueron generadas y filtradas por modelos de lenguaje sobre documentos de Wikipedia; las métricas miden la concordancia con esas referencias, no necesariamente la corrección factual absoluta.
- El juez LLM es un único modelo ejecutado sin calibración humana.
- El adaptador está especializado en chino tradicional y en la tarea concreta de QA documental; no se documenta su comportamiento en otras tareas o idiomas.
- La licencia CC-BY-SA-4.0 del adaptador (derivada de la licencia de los datos de entrenamiento) impone obligaciones de atribución y compartir igual para uso comercial; el texto e imágenes de Wikipedia del conjunto de datos tienen sus propios términos de atribución.
- El modo de razonamiento (etiquetas think) se desactivó en la plantilla de chat durante el entrenamiento; el adaptador espera ese formato de prompt.
- El adaptador requiere el prompt de entrenamiento específico (mensaje de sistema y mensaje de usuario con imagen opcional y bloque de texto); no se garantiza el rendimiento con otros formatos de prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solitude6060/mmqa-qwen3.5-4b-zh-tw-lora
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Conjunto de datos ysh1257/multimodal-ir-zh-tw-qa: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
