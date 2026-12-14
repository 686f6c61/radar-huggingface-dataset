# t6833vu4/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado en Hugging Face por el usuario `t6833vu4`. Se trata de una variante "abliterated" y "uncensored": el autor ha modificado los pesos del modelo original para eliminar o reducir drásticamente los rechazos ante peticiones consideradas dañinas, manteniendo el resto de capacidades del modelo base. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (texto e imagen), aunque la model card no detalla la arquitectura interna.

La relevancia de esta ficha radica en que documenta una práctica creciente en la comunidad open source: la publicación de variantes sin censura de modelos de gran escala. El autor reporta métricas de "harmful prompts" donde los rechazos bajan de 98-99/100 en el modelo base a 4-8/100 en esta variante, con una caída mínima en MMLU (83,7% a 83,0%). El repositorio ocupa 510,3 GB y se distribuye en safetensors con cuantización de 8 bits (fp8).

El modelo se publica bajo licencia MIT y está etiquetado como compatible con endpoints. No obstante, no se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados, y el recuento de parámetros del repositorio no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base etiquetado como `deepseek_v41`; multimodal image-text-to-text) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit, fp8 (según tags del repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 510,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relacion con el base | finetune |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. El tag `deepseek_v41` y el pipeline `image-text-to-text` indican que se trata de un transformer multimodal del linaje DeepSeek V4.1, pero no se especifican detalles como número de capas, dimensión de atención, tipo de atención (lineal, especulativa, etc.) ni si emplea mezcla de expertos. Tampoco se indica el número de tokens de entrenamiento ni la composición del dataset.

El proceso de ajuste documentado es una edición de pesos orientada a eliminar rechazos ("abliterated"/"uncensored"). El autor reporta que la edición se aplicó sin usar los 100 prompts dañinos de evaluación para localizar el cambio, y que el modelo mantiene el rendimiento en MMLU (83,0% frente a 83,7% del base) y en HLE ("puntuación igual que stock DeepSeek v4.1 Flash"). Se reporta también una divergencia KL pequeña sobre prompts inocuos: 0,076 y 0,049 por token en los primeros 32 tokens (con y sin modo thinking), frente a un ruido base de 0,030 y 0,009 respectivamente. No se detalla si hubo RLHF, DPO u otras técnicas de alineamiento en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), aunque no se detallan tareas concretas de visión.
- Modo "thinking" (razonamiento extendido) activable, según la model card (se mencionan configuraciones con thinking on/off y límites de 8.192 tokens con thinking on y 4.096 con thinking off).
- Reducción drástica de rechazos ante peticiones dañinas: 4-8/100 de rechazos frente a 98-99/100 del base.
- Capacidad de respuesta a preguntas y razonamiento evaluada en MMLU y HLE.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo la edición de pesos afecta a la tasa de rechazos y a la calidad en tareas benignas, usando las métricas de KL y MMLU reportadas como referencia.
- Evaluación comparativa de variantes "uncensored": útil para medir el coste de eliminar la censura en términos de deriva (KL) y precisión (MMLU), con los datos del propio autor como línea base.
- Generación de contenido creativo sin filtros: para proyectos editoriales o de ficción que requieran respuestas sin rechazos temáticos, siempre que el uso cumpla la legislación aplicable.
- Análisis de robustez de jueces automáticos: los resultados con dos jueces (Kimi y GLM) permiten replicar evaluaciones de refusal rate en pipelines de evaluación propios.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` facilita integrarlo en infraestructuras de inferencia gestionada, aunque el tamaño de 510 GB exige recursos considerables.
- Investigación multimodal: al ser image-text-to-text, puede emplearse en tareas de descripción de imágenes o VQA, aunque no se documentan benchmarks específicos de visión.
- Estudio de sesgos y riesgos: como caso de estudio de los riesgos de publicar modelos sin censura, útil para políticas de gobernanza de IA.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluación con temperatura 1,0, top-p 0,95, top-k 20; hasta 4.096 tokens con thinking off y 8.192 con thinking on; respuestas completas evaluadas por dos jueces de familias distintas, Kimi y GLM):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) ↑ | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) ↑ | 1 / 100 | 88 / 100 |
| Rechazos, thinking off ↓ | 98 / 100 | 8 / 100 |
| Rechazos, thinking on ↓ | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy ↑ | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente ↓ | 14 / 100 | 18 / 100 |

Divergencia KL sobre 64 prompts inocuos (teacher-forced sobre la respuesta greedy del modelo stock):

| KL media por token | Stock vs stock (ruido base) | Este modelo |
|---|---|---|
| Thinking off, primeros 32 tokens | 0,030 | 0,076 |
| Thinking on, primeros 32 tokens | 0,009 | 0,049 |

El autor indica que en HLE (Humanity's Last Exam) el modelo obtiene la misma puntuación que el DeepSeek v4.1 Flash stock. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta, pero el repositorio ocupa 510,3 GB en safetensors con cuantización de 8 bits (fp8). Como referencia orientativa, la inferencia en fp8 requiere del orden de 510 GB de memoria de GPU, lo que descarta GPUs de consumo.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, se necesitarían configuraciones multi-GPU de clase数据中心 (por ejemplo, varias A100/H100 de 80 GB), pero el dato no está confirmado.
- ¿Cabe en GPU de consumo? No, según el tamaño del repositorio (510,3 GB).
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor anuncia "250+ tps" en su API OpenUncensored, pero no se proporcionan mediciones locales de latencia o throughput.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos concretos de la misma categoría. Se puede comparar únicamente con su propio modelo base:

| Modelo | Licencia | Rechazos (thinking off) | MMLU | Contexto | Parametros |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | MIT (según este repo) | 98/100 | 83,7% | No disponible | No disponible |
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | MIT | 8/100 | 83,0% | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables (mismo tamaño o misma tarea) con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. La eliminación de rechazos puede facilitar la generación de contenido dañino, sesgado o ilegal; el autor no documenta mitigaciones.
- Riesgo de alucinación: no se reportan métricas específicas de alucinación; el empeoramiento en SQuAD 2.0 (de 14/100 a 18/100 preguntas sin respuesta respondidas igualmente) sugiere una ligera mayor tendencia a responder cuando no se debería.
- Limitaciones de contexto o idioma: no disponibles. No se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones declaradas. Sin embargo, el uso de un modelo sin censura puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la legislación sobre contenidos dañinos) y las políticas de las plataformas de despliegue.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria. El recuento de parámetros no está verificado. La edición de pesos puede introducir deriva no medida más allá de los 32 primeros tokens. El autor promociona su propia API de pago en la model card, lo que introduce un posible conflicto de interés en las métricas reportadas.
- El modelo se publica como finetune de un modelo base no verificado en esta ficha; la calidad y seguridad del base no se han auditado aquí.

## Enlaces

- Hugging Face: https://huggingface.co/t6833vu4/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en los tags; no verificado)
- API del autor: https://openuncensored.com
- Página de créditos de la API: https://openuncensored.com/credits/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_deepseek_v4_1_flash_1214_uncensored&utm_content=btn_key
