# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r5

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r5 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318 y orientado a tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. El modelo actúa como "lector" (reader) dentro de un pipeline RAG: recibe una pregunta junto con fragmentos de contexto recuperados y devuelve una respuesta junto con el identificador del fragmento que la respalda, en formato JSON con las claves `answer` y `chunk_id`.

Con 873.438.784 parámetros (aproximadamente 0,87 mil millones) y un repositorio de 1,8 GB en safetensors, se trata de un modelo compacto pensado para inferencia ligera y despliegue en entornos con recursos limitados. Su relevancia radica en la especialización: en lugar de un modelo generalista, ofrece una salida estructurada y verificable que facilita la trazabilidad de las respuestas en sistemas de preguntas y respuestas documentales.

El entrenamiento se realizó sobre 5.480 ejemplos construidos a partir de los conjuntos JSQuAD y JEMHopQA, con contexto de recuperación incluido y exclusión de ejemplos correspondientes a artículos del conjunto de evaluación propio. La licencia es Apache-2.0 y el idioma declarado es únicamente japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,87 mil millones de parámetros, y se ajusta mediante LoRA con rango 32, tasa de aprendizaje 2e-4, dos épocas, precisión bf16 y semilla 0, usando flash-linear-attention 0.5.2. Posteriormente los pesos LoRA se fusionan con el modelo base, de modo que el artefacto publicado es un modelo completo listo para inferencia estándar.

Los datos de entrenamiento consisten en 5.480 ejemplos con contexto de recuperación, construidos a partir de los splits de entrenamiento de JSQuAD (JGLUE) y JEMHopQA. Para cada ejemplo, el fragmento de evidencia se seleccionó como el chunk con mayor solapamiento con el párrafo original, y en las preguntas de dos saltos se incluyó en el contexto la evidencia de todos los artículos recorridos. Se excluyeron los ejemplos correspondientes a artículos presentes en el conjunto de evaluación propio del autor y no se utilizó el fichero de preguntas del concurso. La entrada replica el formato `answer_prompt` del notebook de entrega, y la salida esperada es un JSON con las claves `answer` y `chunk_id`. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de respuestas extractivas y abstractivas sobre contexto documental en japonés.
- Salida estructurada en JSON con la respuesta y el identificador del fragmento de evidencia (`{"answer", "chunk_id"}`).
- Razonamiento multi-salto sobre preguntas que requieren combinar evidencia de varios artículos (entrenado con JEMHopQA).
- Localización de evidencia: identifica qué chunk del contexto respalda la respuesta.
- Seguimiento de un formato de prompt específico (`answer_prompt`) diseñado para pipelines RAG.
- Procesamiento de contexto recuperado compuesto por múltiples fragmentos de Wikipedia en japonés.
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente sobre base documental en japonés: el modelo recibe la pregunta del usuario junto con fragmentos recuperados de manuales o FAQs y devuelve la respuesta con el identificador del fragmento fuente, lo que permite mostrar citas verificables al usuario.
- Sistemas de preguntas y respuestas sobre Wikipedia japonesa: integrado tras un recuperador (por ejemplo, búsqueda léxica o densa sobre chunks), resuelve preguntas factuales y devuelve el chunk exacto que respalda cada respuesta.
- Verificación y trazabilidad de respuestas: al emitir `chunk_id` junto a la respuesta, permite auditar automáticamente si la respuesta está anclada en el contexto recuperado, reduciendo el riesgo de alucinación en producción.
- Preguntas multi-salto en dominios documentales: gracias al entrenamiento con JEMHopQA, puede combinar evidencia de varios fragmentos para responder preguntas que requieren encadenar hechos de distintos artículos.
- Extracción de respuestas en pipelines de análisis documental: procesamiento por lotes de preguntas sobre corpus internos en japonés, con salida JSON directamente consumible por sistemas posteriores.
- Prototipado y evaluación de pipelines RAG: su tamaño reducido (0,87 mil millones de parámetros) permite iterar rápidamente sobre estrategias de recuperación y prompts sin costes elevados de inferencia.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo, es adecuado para demos locales o servicios de baja concurrencia donde un modelo mayor resultaría inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1,8-2 GB solo para pesos, más overhead de activaciones y caché KV; con contexto largo, prever 3-4 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1 GB para pesos; en 4 bits, en torno a 0,5-0,6 GB (las cuantizaciones no están publicadas por el autor y requerirían conversión propia).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, con mayor throughput en las de gama alta.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas (RTX 30xx/40xx, e incluso iGPUs con suficiente memoria compartida en cuantización de 4 bits).
- Opciones de despliegue: transformers con PyTorch, vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF, y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r5 | 873 M | no disponible | Apache-2.0 | RAG japonés con salida JSON y chunk_id |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Modelo generalista multilingüe |
| Otros lectores RAG pequeños en japonés | no disponible | no disponible | variable | no disponible |

La comparación cuantitativa de rendimiento con alternativas no está disponible, ya que el autor no publica resultados de benchmarks ni métricas del conjunto de evaluación propio.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japonés; no se garantiza un comportamiento correcto en otros idiomas.
- Entrenado únicamente para el formato de prompt `answer_prompt` y la salida JSON `{"answer", "chunk_id"}`; usos fuera de ese contrato pueden degradar la calidad.
- Riesgo de alucinación si el contexto recuperado no contiene la respuesta; el `chunk_id` ayuda a detectarlo, pero no lo elimina.
- El conjunto de entrenamiento procede de JSQuAD y JEMHopQA (CC BY-SA 4.0), por lo que las obligaciones de atribución y compartir-igual de esas fuentes deben revisarse al redistribuir derivados de los datos, aunque los pesos se publican bajo Apache-2.0.
- El modelo se entrenó excluyendo artículos del conjunto de evaluación propio del autor; su generalización a dominios distintos de Wikipedia japonesa no está documentada.
- No hay información sobre sesgos específicos, robustez ante prompts adversarios ni comportamiento en contextos muy largos.
- La longitud de contexto soportada no está documentada; conviene validar empíricamente el tamaño máximo de contexto recuperado antes de usarlo en producción.
- Con solo 4 descargas y 0 likes en el momento de la consulta, no existe validación comunitaria independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
