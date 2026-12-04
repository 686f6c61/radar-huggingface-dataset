# SenturkAI/SenturkMini-0.6B-TR-Instruct-v0.1

## Resumen

SenturkMini-0.6B-TR-Instruct-v0.1 es un modelo de lenguaje compacto de 605.945.856 parámetros (aproximadamente 0,6B) desarrollado por SenturkAI, construido sobre el modelo base Qwen/Qwen3-0.6B-Base. Está especializado en tareas corporativas en turco y no en conversación general, con una ventana de contexto de 16.384 tokens y un vocabulario ampliado a 161.600 tokens mediante la adición de 10.000 tokens específicos del turco. El modelo se distribuye bajo licencia Apache-2.0 en formatos safetensors (BF16) y GGUF (BF16 y Q8_0), además de una definición para Ollama.

El modelo ha sido entrenado mediante un pipeline de tres etapas: entrenamiento continuo (CPT) sobre un corpus amplio de turco, ajuste supervisado (SFT) multi-etapa con datos destilados de modelos de mayor tamaño y, finalmente, alineación de preferencias mediante RPO (Relative Preference Optimization). El autor lo presenta explícitamente como un resultado de I+D, con enfoques experimentales y sin pretensión de ausencia de errores, orientado a cubrir la escasez de modelos abiertos funcionales en turco en el rango de los 0,6B para tareas empresariales.

Su relevancia actual radica en la combinación de tamaño reducido, contexto de 16K y un tokenizador optimizado para turco, lo que permite desplegar tareas de clasificación, extracción de entidades, resumen, RAG o Text-to-SQL en hardware muy limitado. El modo de razonamiento (thinking) está desactivado por diseño: el modelo genera respuestas directas sin rellenar el bloque de etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, 28 capas, hidden size 1024) |
| Parametros totales | 605.945.856 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (16K) |
| Tipos de cuantizacion | BF16 (safetensors y GGUF) y Q8_0 (GGUF); el autor menciona Q4 para la variante 1.7B, no para este modelo |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, aproximadamente 1,21 GB), GGUF BF16 (aproximadamente 1,22 GB), GGUF Q8_0 (aproximadamente 650 MB) y Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 28 capas y un tamaño oculto de 1024, sobre el que se ha realizado una expansión del vocabulario de 10.000 tokens turcos hasta alcanzar los 161.600, de modo que sufijos y raíces del turco se procesan sin fragmentación excesiva. El entrenamiento se organiza en tres fases: un entrenamiento continuo (CPT) multi-etapa sobre un corpus extenso de turco, un ajuste supervisado (SFT) multi-etapa con datos destilados de modelos de referencia en cada tarea y una fase final de alineación de preferencias mediante RPO (Relative Preference Optimization).

Como innovación destacable, el autor indica que durante el SFT se dejaron vacías las etiquetas de razonamiento, de forma que el modelo aprende a producir directamente la respuesta final sin bloque de pensamiento. El formato de conversación es ChatML, con tokens especiales `<|im_start|>` (ID 151644) y `<|im_end|>` (ID 151645, eos_token), además de tokens de llamada a herramientas (`<tool_call>`, `<tool_response>`), tokens de razonamiento (IDs 151667 y 151668, desactivados en la práctica) y tokens de relleno de código FIM y de visión heredados del vocabulario base. El autor no publica el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto en turco con respuestas directas, sin modo de razonamiento activo.
- Clasificación de texto y análisis de sentimiento en dominios corporativos.
- Extracción de entidades nombradas (NER) y extracción de palabras clave.
- Resumen de documentos y soporte a pipelines de RAG con contexto de 16K.
- Text-to-SQL y generación de salidas estructuradas (structured output).
- Soporte declarado de tool calling / function calling mediante los tokens especiales de herramienta.
- Capacidades multilingües limitadas al turco según la model card.
- Tokenizador específico para turco que reduce la fragmentación de morfemas.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede etiquetar automáticamente consultas entrantes por categoría y urgencia en turco, aprovechando su ajuste específico para clasificación y su bajo coste de inferencia en CPU o GPU modesta.
- Extracción de entidades en documentos empresariales: identificación de nombres, organizaciones, fechas e importes en contratos o facturas en turco, con salidas estructuradas que se integran directamente en bases de datos.
- Resumen de documentación interna: condensación de informes y actas de reunión de hasta 16K tokens, gracias a la ventana de contexto ampliada para un modelo de este tamaño.
- RAG sobre bases documentales turcas: el contexto de 16.384 tokens permite inyectar varios fragmentos recuperados y generar respuestas fundamentadas, con el tokenizador turco reduciendo el consumo de tokens frente a tokenizadores genéricos.
- Text-to-SQL en herramientas de business intelligence: traducción de preguntas en lenguaje natural a consultas SQL sobre esquemas corporativos, apoyándose en la capacidad de salida estructurada.
- Análisis de sentimiento y monitorización de opiniones: procesamiento por lotes de reseñas o menciones en redes en turco, donde el coste por token es determinante para volúmenes altos.
- Despliegue en entornos con hardware restringido: al ocupar aproximadamente 650 MB en Q8_0, puede ejecutarse en servidores pequeños o en local con Ollama para tareas de preprocesamiento lingüístico.

## Benchmarks y rendimiento

La model card incluye una evaluación comparativa con protocolo de test ciego y puntuación por un modelo juez (LLM-as-a-Judge) sobre un benchmark corporativo en turco. La tabla compara SenturkMini-0.6B (BF16 y Q8) con SenturkMini-1.7B (BF16, Q8, Q4), Qwen3-4B-Instruct-2507, Kumru-2B y Llama-3.2-3B-Instruct, pero la información proporcionada no incluye las puntuaciones numéricas de la tabla, por lo que no es posible reproducirlas.

| Benchmark | Resultado |
|---|---|
| Benchmark corporativo turco (test ciego, juez LLM) | puntuaciones no disponibles en la informacion proporcionada |
| MMLU, HumanEval, GSM8K u otros estándar | no disponibles |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB en BF16 y aproximadamente 0,7 GB en Q8_0 para los pesos; añadir espacio para caché KV según longitud de contexto.
- Cabe en cualquier GPU de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) y también puede ejecutarse en CPU.
- GPU de datacenter (A100, H100) innecesarias para este tamaño; resultan sobredimensionadas salvo para servir muchos lotes concurrentes.
- Opciones de despliegue: transformers, llama.cpp, Ollama (incluye Modelfile), Text Generation Inference (tag text-generation-inference) y endpoints compatibles.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible. El autor recomienda los siguientes parámetros de generación: max_new_tokens 1024, temperature 0.10, top_p 0.90, top_k 40, min_p 0.05 y repetition_penalty 1.10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SenturkMini-0.6B-TR-Instruct-v0.1 | 0,6B | 16K | Apache-2.0 | Especializado en turco corporativo, vocabulario ampliado |
| Qwen3-0.6B-Base (modelo base) | 0,6B | no disponible en la informacion | Apache-2.0 | Modelo base sin ajuste específico para turco |
| SenturkMini-1.7B (variantes BF16/Q8/Q4) | 1,7B | no disponible en la informacion | no disponible en la informacion | Misma familia, mayor tamaño, incluido en la comparativa del autor |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | no disponible en la informacion | Incluido en la comparativa del autor |
| Kumru-2B | 2B | no disponible en la informacion | no disponible en la informacion | Incluido en la comparativa del autor |
| Llama-3.2-3B-Instruct | 3B | no disponible en la informacion | no disponible en la informacion | Incluido en la comparativa del autor |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la model card los referencia pero no incluye las puntuaciones.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo es fruto de I+D con enfoques experimentales y de que puede producir errores o salidas inesperadas; no se garantiza su corrección.
- No está diseñado como asistente conversacional general; su uso previsto son tareas corporativas concretas en turco.
- Idioma limitado al turco; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos de 0,6B, especialmente en generación abierta y tareas de conocimiento factual.
- El modo de razonamiento está desactivado; no debe esperarse cadena de pensamiento explícita.
- Posibles sesgos derivados de los datos de destilación y del corpus turco de entrenamiento, no documentados por el autor.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3-0.6B-Base conviene verificar las condiciones del modelo base.
- La expansión del vocabulario implica que herramientas y tokenizadores deben cargar el tokenizer del repositorio, no el original de Qwen.
- No se han publicado cifras de benchmarks estándar ni de latencia/throughput, lo que dificulta una evaluación objetiva previa a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SenturkAI/SenturkMini-0.6B-TR-Instruct-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
