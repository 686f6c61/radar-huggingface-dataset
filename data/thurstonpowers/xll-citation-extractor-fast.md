# thurstonpowers/xll-citation-extractor-fast

## Resumen

xll-citation-extractor-fast es un modelo experimental especializado en la extracción de citas legales, desarrollado por thurstonpowers mediante un ajuste fino de pesos completos (full fine-tune) durante una única época sobre NVIDIA Nemotron 3 Nano 4B BF16. El modelo recibe como entrada el texto fuente de un documento legal y devuelve un array JSON de objetos con los campos `quote`, `start`, `end` y `kind`, identificando el texto de cada cita, su tipo y los desplazamientos de caracteres en el documento original.

El modelo parte de la arquitectura híbrida Nemotron-H de NVIDIA, con aproximadamente 3.970 millones de parámetros, y está orientado a un contrato de entrada/salida muy estricto: el prompt de sistema debe cargarse byte a byte desde el fichero `SYSTEM_PROMPT.txt` y la plantilla de chat debe aplicarse con `enable_thinking=False`. Su relevancia radica en que aborda una tarea concreta y difícil (detección de citas en actos, proyectos de ley, reglamentos y estatutos) con un modelo pequeño que supera ampliamente a su versión sin entrenar y se aproxima al rendimiento de modelos propietarios de gran escala en reconocimiento de citas.

La licencia es la NVIDIA Nemotron Open Model License, lo que condiciona su uso comercial. El modelo está publicado en Hugging Face con 637 descargas y sin likes, y su repo ocupa 8,0 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer híbrido, etiqueta `nemotron_h` en transformers) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Tipo de ajuste | full fine-tune, 1 época, 8.015 ejemplos |
| Dataset de entrenamiento | thurstonpowers/xll-citation-extractor-fast |
| Tarea | extracción de citas legales (text-generation con salida JSON estructurada) |
| Requiere código personalizado | sí (`custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del modelo base de NVIDIA, una familia de transformers híbridos que combina capas de atención con mecanismos de estado recurrente (SSM) para reducir el coste computacional en secuencias largas. El ajuste se realizó sobre los pesos completos en BF16 durante una sola época, con 8.015 ejemplos efectivamente utilizados para el fine-tuning, según declara el autor en la model card. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de que proviene de documentos legales federales (actos, proyectos de ley, reglas propuestas, reglamentos y estatutos).

La innovación principal no está en la arquitectura sino en el contrato de inferencia: el modelo está entrenado para producir un array JSON de citas con desplazamientos en índices de caracteres Unicode, y el autor documenta explícitamente que los campos `start` y `end` generados no son fiables, por lo que recomienda verificar `raw[start:end] == quote` y localizar las citas por su texto. El prompt de sistema tiene un SHA-256 fijado (`8e2451afcf15498b0aab55b490fd0536342fcf097ce5dc3abd99958556de4f85`) y debe cargarse byte a byte junto con la plantilla de chat y los pesos desde la misma revisión inmutable. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Extracción de citas legales: devuelve un array JSON de objetos `{quote, start, end, kind}` a partir del texto fuente.
- Clasificación del tipo de cita (`kind`) mediante etiquetas aprendidas del profesor (por ejemplo `statutes_at_large`, `act`).
- Manejo de ocurrencias repetidas: cada aparición de una cita se registra como un registro separado.
- Predicción de lista vacía (`[]`) cuando no hay citas en el documento.
- Procesamiento de documentos legales federales: actos, proyectos de ley, reglas propuestas, reglamentos y estatutos.
- Salida JSON estructurada apta para procesamiento downstream.
- Soporte de conversación mediante plantilla de chat con `enable_thinking=False`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Extracción de citas en pipelines de revisión legal: el modelo procesa el texto completo de un documento y devuelve las citas con su tipo, lo que permite alimentar sistemas de verificación de referencias normativas sin intervención manual.
- Indexación de corpus legislativo: al extraer citas de actos y estatutos, se puede construir un grafo de referencias cruzadas entre normas para motores de búsqueda jurídica.
- Enriquecimiento de bases de datos documentales: los campos `quote` y `kind` permiten etiquetar automáticamente documentos federales y vincularlos a taxonomías posteriores (el autor indica que los alias de taxonomía y el enlace de destinos son tareas downstream separadas).
- Control de calidad de borradores normativos: detectar qué citas aparecen en un texto propuesto y de qué tipo, para revisar la coherencia de las referencias antes de su publicación.
- Preprocesamiento para sistemas de resumen legal: extraer primero las citas y pasarlas como metadatos a un modelo generativo de mayor tamaño, reduciendo el riesgo de que el resumen omita referencias críticas.
- Análisis de reglamentos y reglas propuestas: el modelo está evaluado específicamente en estas categorías, por lo que es adecuado para procesar documentos regulatorios y separar las citas de tipo `act`, `statutes_at_large` u otras etiquetas aprendidas.
- Alimentación de herramientas de resaltado en interfaz: aunque los offsets no son fiables, la aplicación puede localizar cada `quote` en el texto original y resaltar las coincidencias, con desambiguación de ocurrencias repetidas.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre un cohorte congelado de 200 documentos federales con referencias silver (consenso de profesores), midiendo reconocimiento exacto de citas (F1) e ignorando los offsets generados. Todos los documentos, incluidos fallos, 31 topes de salida y 19 timeouts, permanecen en el denominador.

| Tipo de documento | Documentos | Nemotron sin entrenar | GPT-6.1 Sol | Fine-tuned original | Fine-tuned + reintentos por timeout |
| --- | ---: | ---: | ---: | ---: | ---: |
| Acts | 37 | 3,32% | 23,21% | 55,76% | **61,88%** |
| Bills | 44 | 0,73% | 13,19% | 49,01% | **49,01%** |
| Proposed rules | 37 | 0,88% | 31,43% | 32,58% | **32,58%** |
| Regulations | 44 | 0,59% | 30,01% | 38,08% | **34,15%** |
| Statutes | 38 | 1,33% | 17,57% | 43,64% | **43,64%** |
| **Global (micro)** | **200** | **1,31%** | **23,18%** | **44,23%** | **44,55%** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8 GB solo para pesos (3,97B parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para comodidad.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits: aproximadamente 2 GB, aunque el autor no publica versiones cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y potencialmente en GPUs de 12 GB con cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo requiere `custom_code`); no se documenta soporte oficial en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación menciona 19 timeouts por documento, lo que sugiere que la generación puede ser lenta en documentos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en extracción de citas (F1 micro) | Licencia | Disponibilidad |
| --- | ---: | --- | ---: | --- | --- |
| xll-citation-extractor-fast | ~4B | no disponible | 44,55% | NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron 3 Nano 4B (base sin entrenar) | ~4B | no disponible | 1,31% | NVIDIA Nemotron Open Model License | Hugging Face |
| GPT-6.1 Sol | no disponible | no disponible | 23,18% | propietaria | API |

No se dispone de información sobre otros extractores de citas legales comparables de código abierto en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y de un único fine-tune de una época; no hay garantías de robustez en producción.
- Offsets no fiables: los campos `start` y `end` generados pueden no corresponder al texto de la cita; es obligatorio verificar `raw[start:end] == quote` o localizar la cita por su texto.
- Riesgo de alucinación: puede generar citas que no existen en el documento o atribuir tipos incorrectos; las referencias son silver (consenso de profesores), no oro.
- Dependencia estricta del contrato de entrada: requiere el prompt de sistema exacto (SHA-256 fijado), la plantilla de chat con `enable_thinking=False`, tokenización con `add_special_tokens=False` y carga desde la misma revisión inmutable; cualquier desviación puede degradar la salida.
- Solo inglés: no se documenta soporte multilingüe.
- Timeouts y topes de salida: la evaluación registra 31 topes de salida y 19 timeouts por documento, lo que indica problemas de generación en documentos largos.
- Limitaciones de licencia: la NVIDIA Nemotron Open Model License impone condiciones para uso comercial; es necesario revisar sus términos antes de desplegar.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo.
- Tareas downstream separadas: la normalización de destinos, los alias de taxonomía y la validez legal de las citas no forman parte del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-citation-extractor-fast
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-citation-extractor-fast
- Prompt de sistema: https://huggingface.co/thurstonpowers/xll-citation-extractor-fast/blob/main/SYSTEM_PROMPT.txt
- Ejemplo de entrada visto: https://huggingface.co/thurstonpowers/xll-citation-extractor-fast/blob/main/examples/seen-section-input.txt
- Ejemplo de salida visto: https://huggingface.co/thurstonpowers/xll-citation-extractor-fast/blob/main/examples/seen-section-output.json
- Registro completo del ejemplo: https://huggingface.co/thurstonpowers/xll-citation-extractor-fast/blob/main/examples/seen-section.json
- Comparativa completa por tipo de documento: https://huggingface.co/thurstonpowers/xll-citation-extractor-fast/blob/main/evaluation/comparison-by-document-type.md
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
