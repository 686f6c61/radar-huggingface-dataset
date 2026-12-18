# wiltodelta/raiw-text-rewriter-4b-GGUF

## Resumen

RAIW Factual AI Text Humanizer E4B (`gemma4-e4b-v11-2-dpo`) es la versión cuantizada en formato GGUF del modelo `wiltodelta/raiw-text-rewriter-4b`, desarrollado por el usuario wiltodelta sobre la base de `google/gemma-4-E4B-it`. Su propósito es reescribir texto generado por IA para eliminar marcas estilísticas ("watermarks") típicas de los modelos de lenguaje, produciendo una salida más natural y humana sin alterar los hechos del contenido original.

El modelo se distribuye en dos cuantizaciones (Q4_K_M de 4,94 GiB y Q8_0 de 7,43 GiB) pensadas para su uso en Ollama, llama.cpp y LM Studio, con soporte para nueve idiomas (inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano). Está publicado bajo licencia Apache-2.0 y cuenta con un benchmark propio (`wiltodelta/ai-text-humanizer-bench`) y demos interactivas en Hugging Face Spaces.

Su relevancia actual radica en que aborda un problema creciente: la detección de texto generado por IA y la necesidad de reescribirlo con un tono más humano en contextos editoriales, académicos o de comunicación, manteniendo la fidelidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (basado en `google/gemma-4-E4B-it`, tag `gemma4`) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit), Q8_0 (8-bit); también existe versión MLX 4-bit (3,94 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama/LM Studio); MLX 4-bit en repo separado |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en `google/gemma-4-E4B-it` y que la variante `gemma4-e4b-v11-2-dpo` sugiere un ajuste fino mediante DPO (Direct Preference Optimization) sobre la versión instruct del modelo base. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni innovaciones arquitectónicas específicas más allá de la designación "E4B" del modelo base.

El autor proporciona un dataset de evaluación propio, `wiltodelta/ai-text-humanizer-bench`, y un leaderboard interactivo, lo que sugiere que el ajuste se orientó a métricas de "humanización" de texto. No se especifican detalles sobre el proceso de reescritura, la función de pérdida ni si se emplearon datos sintéticos o reales.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Reescritura de texto generado por IA para eliminar marcas estilísticas ("remove-ai-watermarks", "humanizer").
- Soporte multilingüe en nueve idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Ejecución local en entornos compactos mediante GGUF (llama.cpp, Ollama, LM Studio) y MLX en Apple Silicon.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Reescritura editorial de borradores generados por IA: el modelo recibe un texto producido por otro LLM y lo reformula con un estilo más natural antes de su publicación, manteniendo el contenido factual.
- Humanización de contenido para marketing y redes sociales: permite adaptar textos generados automáticamente a un tono más cercano, reduciendo las marcas estilísticas que delatan su origen sintético.
- Preprocesado en pipelines de detección de IA: como etapa de "evasión" controlada en estudios sobre detectores de texto generado, útil para investigar robustez de clasificadores.
- Generación de documentación técnica multilingüe: con soporte para nueve idiomas, puede reescribir manuales o notas de versión generadas por IA en español, alemán, francés, etc., con un registro más humano.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (4,94 GiB) y Q8_0 (7,43 GiB) permiten ejecutarlo en portátiles con 8-12 GB de RAM/VRAM mediante Ollama o LM Studio sin depender de la nube.
- Integración en flujos de atención al cliente: reescritura de respuestas automáticas para que suenen menos robóticas antes de enviarlas al usuario final.
- Evaluación comparativa de "humanización": el modelo y su benchmark asociado permiten medir la calidad de reescritura frente a otros humanizadores en el leaderboard del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor referencia un dataset de evaluación (`wiltodelta/ai-text-humanizer-bench`) y un leaderboard interactivo (`wiltodelta/ai-text-humanizer-leaderboard`), pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K ni métricas de humanización) en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada según la model card: 8 GB+ para Q4_K_M (4,94 GiB) y 12 GB+ para Q8_0 (7,43 GiB).
- Versión MLX 4-bit de 3,94 GiB para Apple Silicon (repositorio separado `wiltodelta/raiw-text-rewriter-4b-mlx-4bit`).
- Cabe en GPUs de consumo: cualquier GPU con 8 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) puede ejecutar la cuantización Q4_K_M; la Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer:4b`), llama.cpp, LM Studio y MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAIW Text Rewriter 4B (este) | 7,46 B (metadatos) | No disponible | Humanización de texto IA, 9 idiomas | Apache-2.0 | GGUF, MLX, Ollama |
| RAIW Flagship 12B (`wiltodelta/ai-text-humanizer`) | No disponible | No disponible | Humanización de texto IA (versión superior) | No disponible | GGUF |
| `google/gemma-4-E4B-it` (base) | No disponible | No disponible | Modelo instruct generalista | Apache-2.0 | Varios formatos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo de reescritura, puede introducir cambios semánticos o inventar detalles al reformular; no se documenta ninguna garantía de fidelidad factual más allá del nombre "Factual".
- Sesgos conocidos: no se documentan en la información disponible; hereda los del modelo base `gemma-4-E4B-it`.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; el soporte multilingüe se limita a los nueve idiomas listados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `google/gemma-4-E4B-it` (el autor indica Apache-2.0 para la base, aunque Gemma suele tener su propia licencia de uso; verificar antes de producción).
- Caveat de producción: el modelo está orientado a un caso de uso muy específico (humanización de texto); no es un modelo generalista y su calidad en tareas fuera de ese dominio no está evaluada.
- El número de parámetros reportado por el Hub (7,46 B) no coincide con la designación "4B" del nombre; probablemente se deba a la arquitectura del modelo base, pero no se aclara en la información.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Ollama Registry: https://ollama.com/wiltodelta/ai-text-humanizer:4b
- Leaderboard interactivo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo interactiva: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Versión MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Flagship 12B GGUF: https://huggingface.co/wiltodelta/ai-text-humanizer
- Dataset de evaluación: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
