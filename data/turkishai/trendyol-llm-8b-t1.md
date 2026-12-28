# turkishai/Trendyol-LLM-8B-T1

## Resumen
Trendyol LLM-8B-T1 es un modelo de chat de 8.190.735.360 parámetros construido por Trendyol sobre Qwen 3-8B mediante ajuste con grandes volúmenes de datos de comercio electrónico en turco. Su objetivo principal es ofrecer razonamiento avanzado en turco, conservando al mismo tiempo las capacidades en inglés que destacan al modelo base. Resuelve tareas típicas de la industria del comercio electrónico: seguimiento de instrucciones, resúmenes y parafraseo, código, clasificación de textos y reseñas, y extracción de atributos o pares clave-valor para enriquecimiento de catálogo.

La versión publicada en `turkishai/Trendyol-LLM-8B-T1` es una copia que conserva los pesos del modelo original `Trendyol/Trendyol-LLM-8B-T1`; los ejemplos y materiales visuales son de Turkish AI, que recomienda atribuir el trabajo al original. Se distribuye bajo licencia Apache 2.0, con una longitud de contexto nativa de hasta 32.768 tokens y soporte declarado para turco (tr) e inglés (en). Su relevancia actual reside en que combina un rendimiento de razonamiento general con vocabulario y tareas propios del comercio electrónico turco, en un tamaño de 8B que resulta desplegable en una GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer especulativo de Qwen 3-8B (no se han aportado detalles internos adicionales) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (32k) |
| Tipos de cuantización | no disponible en la información proporcionada (repo en safetensors) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento
El modelo es un ajuste del modelo base `Qwen/Qwen3-8B`, un transformer decodificador autorregresivo de 8B parámetros con aproximadamente 8.190.735.360 parámetros totales y contexto nativo de hasta 32k tokens. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; sí indica que se usaron grandes conjuntos de datos de comercio electrónico en turco curados por Trendyol y que se conservaron ejemplos de razonamiento en inglés para mantener las capacidades lingüísticas del base.

El modelo conserva el modo de doble operación de Qwen 3: `/think` (por defecto), en el que emite un bloque delimitado por etiquetas think antes de la respuesta final, y `/no_think`, que desactiva el razonamiento explícito cuando se añade al último turno del usuario. Esta combinación permite alternar entre cadenas de pensamiento (chain-of-thought) más costosas en tokens y respuestas concisas cuando la latencia o el coste lo exigen. No se han publicado innovaciones arquitectónicas adicionales aparte de las heredadas del base Qwen 3-8B.

## Capacidades
- Generación de texto, razonamiento y cadena de pensamiento (chain-of-thought) tanto en turco como en inglés.
- Doble modo de operación: etiquetas think para razonamiento explícito y modo conciso sin razonamiento.
- Seguimiento de instrucciones de múltiples turnos.
- Resumen y parafraseo de textos.
- Tareas de código: el modelo declara soporte para tareas relacionadas con programación.
- Clasificación de textos y reseñas: análisis de sentimiento y de categorías.
- Extracción de atributos y pares clave-valor para enriquecimiento de catálogo.
- Vocabulario especializado en comercio electrónico (moda, electrónica y otros).
- Capacidades multilingües limitadas a turco e inglés.

## Casos de uso
- Análisis de reseñas de clientes: el modelo puede descomponer una reseña en aspectos (por ejemplo, entrega y producto) y asignar una etiqueta de sentimiento a cada uno, algo útil para operaciones de atención al cliente y calidad.
- Enriquecimiento de catálogo: extracción de atributos y pares clave-valor (talla, material, color, garantía) a partir de descripciones de producto en turco, alimentando fichas de producto estructuradas.
- Atención al cliente en turco: conversaciones multi-turno sobre pedidos, envíos y devoluciones con hasta 32k tokens de contexto y modo conciso (`/no_think`) para respuestas rápidas.
- Clasificación y enrutado de tickets: categorización de solicitudes y sentimiento para dirigirlas al equipo adecuado en una plataforma de comercio electrónico.
- Resumen generativo de descripciones y reseñas: condensar textos largos en turco o traducir y resumir hacia inglés dentro del flujo de trabajo.
- Asistencia de programación en contexto de tienda: generación y explicación de fragmentos de código con el vocabulario específico del dominio recogido en la fase de ajuste.
- Modo razonamiento para análisis de negocio: consultas de seguimiento de instrucciones con cadena de pensamiento explícita (`/think`) para informes internos o evaluación de consultas complejas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: en bfloat16, alrededor de 16,4 GB de VRAM para los pesos (repo de 16,4 GB); en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones a partir del recuento de parámetros, no hay datos publicado del autor).
- GPU recomendadas: A100/H100 para bfloat16 o despliegues de alta concurrencia; RTX 4090 (24 GB) para inferencia en bfloat16 o cuantizada.
- Encaje en GPU de consumo: cabe en RTX 4090, RTX 3090 y similares con 24 GB; en tarjetas con 8-12 GB es necesario cuantizar a 8 bits o 4 bits.
- Despliegue: soporte en transformers con `torch_dtype=bfloat16` y `flash_attention_2` según el ejemplo del autor; los tags indican compatibilidad con text-generation-inference y endpoints compatibles. Alternativas habituales como vLLM, llama.cpp u Ollama no están declaradas de forma explícita en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trendyol-LLM-8B-T1 | 8,19B | 32k tokens | Turco + comercio electrónico | Apache 2.0 | Hugging Face (este repo y el original de Trendyol) |
| Qwen/Qwen3-8B (modelo base) | 8,19B | 32k tokens | Multilingüe general | Apache 2.0 | Hugging Face |
| Otros modelos específicos para turco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El model card indica que el modelo no ha sido sometido a pruebas exhaustivas en aplicaciones del mundo real; su fiabilidad en escenarios diversos está sin verificar.
- Está entrenado principalmente en turco e inglés estándar; su rendimiento con jerga, lenguaje informal u otros idiomas puede degradarse.
- Riesgo de alucinación: el propio autor advierte de que puede generar información falsa o engañosa y que las salidas deben tratarse como sugerencias, no como respuestas definitivas.
- El autor señala riesgo de uso perjudicial sin detallar políticas adicionales (el texto de la model card está truncado en la información disponible).
- Licencia Apache 2.0: permite uso comercial y de investigación, pero no se incluye ningún mecanismo de responsabilidad por parte de Trendyol o Turkish AI.
- El copy de Turkish AI no es la versión original: los pesos se mantienen, pero para citación se recomienda la versión original `Trendyol/Trendyol-LLM-8B-T1`.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/turkishai/Trendyol-LLM-8B-T1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo original de Trendyol: https://huggingface.co/Trendyol/Trendyol-LLM-8B-T1
- Tarjeta de experiencia de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/trendyol-llm-8b-t1.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Otros modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de referencia Turkish ABSA: https://huggingface.co/datasets/STNM-NLPhoenix/turkish-absa
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
