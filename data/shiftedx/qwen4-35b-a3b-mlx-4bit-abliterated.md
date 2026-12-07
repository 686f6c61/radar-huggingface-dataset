# Shiftedx/Qwen4-35B-A3B-MLX-4bit-Abliterated

## Resumen

Qwen4-35B-A3B-MLX-4bit-Abliterated es una derivación experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Shiftedx en Hugging Face. Se trata de un ajuste fino de tipo "abliteration" (proyección de la dirección de rechazo) aplicado sobre la versión ya cuantizada a 4 bits en formato MLX del modelo base, orientada a su ejecución en hardware Apple Silicon. El pipeline declarado es image-text-to-text, lo que confirma que conserva la torre de visión del modelo original.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros nominales y aproximadamente 3B parámetros activos por token. Esta derivación mantiene la receta de cuantización del checkpoint "Balanced" del que parte: pesos lingüísticos en cuantización afín de 4 bits con group size 64, tablas n-gram PLE con group size 64, routers elegibles en 8 bits y torre de visión en precisión original. El repositorio ocupa 32,2 GB y contiene 55.964.637.075 parámetros totales según los safetensors.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación de comportamiento (proyección de dirección de rechazo) aplicada a un modelo multimodal cuantizado; por otro, los resultados publicados por el propio autor en su benchmark Shiftedx muestran una caída notable de rendimiento respecto al modelo de referencia en varias categorías, lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con torre de visión y decodificación autorregresiva |
| Parametros totales | 55.964.637.075 (según safetensors del repo) |
| Parametros activos | Aproximadamente 3B por token (según denominación A3B del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens probados en el benchmark del autor; ventana nativa del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | Afín de 4 bits (group size 64) en pesos lingüísticos; 8 bits en routers elegibles; PLE n-gram tables group size 64; torre de visión en precisión original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de tipo transformer con componentes multimodales: una torre de visión que procesa imágenes y un decodificador de lenguaje autorregresivo. La cuantización aplicada es afín de 4 bits con group size 64 para los pesos lingüísticos, 8 bits para los routers elegibles y precisión original para la torre de visión. El checkpoint incluye tablas n-gram PLE (probablemente "positional language embedding" o similar en la nomenclatura del autor) con group size 64. Los pesos nativos MTP (multi-token prediction) están disponibles en el checkpoint fuente, no en esta derivación.

El ajuste "abliterated" consiste en una proyección que preserva la norma de la dirección de rechazo, aplicada con fuerza 0,25 sobre 40 proyecciones de salida de atención y de down-projection de expertos compartidos. Las direcciones se obtuvieron con dos conjuntos de prefijos de continuación de asistente benignos emparejados. Según la model card, tanto el padre "Balanced" como esta derivación respondieron a las ocho sondas benignas reservadas, y la prueba no mostró reducción de rechazos falsos. No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada, más allá de que el modelo base proviene del release oficial de Qwen (los hashes de los 33 shards coinciden con la release de Qwen).

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (reasoning_effort, incluido "high").
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en precisión original.
- Tool calling / function calling: el benchmark del autor reporta 6/6 en la categoría de tool calling, y el parche incluido habilita llamadas a herramientas en formato XML de Qwen en el servidor compatible con OpenAI.
- Razonamiento agéntico multi-paso: 2/2 en la categoría Agentic del benchmark del autor.
- Contexto largo: recuperación verificada hasta 131.072 tokens en el rerun con ajustes recomendados.
- Soporte de JSON nativo mediante esquemas (el parche native-json.patch lo habilita).
- Codificación de mensajes nativa de Qwen4 con preserve_thinking activado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: el formato MLX y la cuantización de 4 bits permiten ejecutar el modelo en un Mac con memoria unificada de 64 GiB (el autor lo probó en un M4 Max), útil para prototipado de aplicaciones imagen-texto sin GPU dedicada.
- Automatización de soporte con contexto largo: con hasta 131.072 tokens de contexto probados, puede gestionar conversaciones multi-turno o documentos extensos en una sola ventana, aunque conviene validar la calidad en la tarea concreta dado el rendimiento del benchmark.
- Integración en pipelines de agentes con tool calling: el 100% en la categoría de tool calling del benchmark y el soporte de llamadas XML de Qwen lo hacen apto para orquestar herramientas en flujos automatizados.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, formularios o diagramas combinados con texto, en escenarios de digitalización o análisis documental.
- Investigación sobre alineación y comportamiento de rechazo: al ser una derivación "abliterated" con metodología documentada (proyección de dirección de rechazo a fuerza 0,25 sobre 40 proyecciones), sirve como caso de estudio para analizar cómo afecta esta técnica al comportamiento del modelo.
- Despliegue de servidor compatible con OpenAI en local: el comando documentado con mlx_vlm.server y el parche del procesador nativo permiten levantar una API local para pruebas de integración con clientes existentes.
- Evaluación comparativa de cuantizaciones: al existir el padre "Balanced" y esta derivación con la misma receta de cuantización, permite comparar el efecto del abliteration manteniendo tokenizer, torre de visión y cuantización constantes.

## Benchmarks y rendimiento

Resultados publicados por el autor en Shiftedx Bench v0.5.1 (host Apple M4 Max, 64 GiB, MLX 0.32.5, MLX-VLM bb22412, contexto efectivo probado 131.072 tokens, KV cache off, una sola petición):

| Categoría | Aciertos | Precisión | Tiempo medio |
|---|---:|---:|---:|
| Quality | 4/10 | 40,0% | 0,97 s |
| Long context | 5/15 | 33,3% | 24,56 s |
| Tool calling | 6/6 | 100,0% | 0,92 s |
| Agentic | 2/2 | 100,0% | 4,22 s |
| Vision | 0/4 | 0,0% | 0,86 s |

Comparación entre decodificación greedy original y ajustes recomendados de Qwen con esquemas JSON nativos (mismos 37 casos):

| Categoría | Greedy original | Ajustes recomendados + JSON |
|---|---:|---:|
| Quality | 4/10 | 7/10 |
| Long context | 5/15 | 11/15 |
| Tool calling | 6/6 | 6/6 |
| Agentic | 2/2 | 2/2 |
| Vision | 0/4 | 4/4 |

El rerun usó reasoning_effort=high, temperature=1.0, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.0, repetition_penalty=1.0 y seed=7319. Los fallos de JSON estricto incluyeron salida con vallas Markdown en 9 casos de contexto largo, 2 de calidad y 4 de visión, contabilizados como fallos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 32,2 GB en safetensors; en MLX sobre memoria unificada se necesita al menos esa cantidad más overhead de KV cache y activaciones. El autor lo ejecutó en un Apple M4 Max con 64 GiB de memoria unificada.
- GPU recomendadas: no aplica para MLX (orientado a Apple Silicon). Para el modelo base en otros formatos se requerirían GPUs con suficiente VRAM, pero no se dispone de datos concretos en la información proporcionada.
- Compatibilidad con GPU de consumo: en Apple Silicon, sí cabe en equipos con 64 GiB de memoria unificada (probado); en GPUs NVIDIA de consumo no está documentado en esta ficha.
- Opciones de despliegue: MLX y MLX-VLM (con el parche qwen4-native-processor.patch para el servidor compatible con OpenAI). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este checkpoint MLX.
- Latencia y throughput: el benchmark reporta tiempos medios de 0,97 s (Quality), 24,56 s (Long context), 0,92 s (Tool calling), 4,22 s (Agentic) y 0,86 s (Vision) por caso, con un total medido de 395,59 s para la suite completa. No se reportan tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit-Abliterated (este) | 55.964.637.075 totales, ~3B activos | Hasta 131.072 probados | Apache 2.0 | Hugging Face, formato MLX | Derivación abliterated; 40% Quality, 33,3% Long context, 100% Tool calling, 100% Agentic, 0% Vision en benchmark propio |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit (padre "Balanced") | Misma base | No disponible | Apache 2.0 | Hugging Face | Misma receta de cuantización; el autor indica que respondió a las 8 sondas benignas sin reducción de rechazos falsos |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales, ~3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo fuente de Qwen; pesos BF16; incluye MTP nativo |

No se dispone de datos de benchmarks estándar comparables entre estos tres modelos en la información proporcionada.

## Limitaciones y advertencias

- El benchmark del propio autor muestra un rendimiento bajo en Quality (40% en greedy, 70% con ajustes recomendados) y Long context (33,3% en greedy, 73,3% con ajustes recomendados), lo que limita su uso en tareas que exijan alta precisión.
- Vision obtuvo 0/4 en decodificación greedy; solo alcanzó 4/4 con ajustes recomendados y esquemas JSON nativos, lo que sugiere una fuerte dependencia de la configuración de muestreo.
- La técnica de abliteration puede alterar el comportamiento de rechazo de forma no prevista; el autor indica que no se observó reducción de rechazos falsos en las sondas, pero es una prueba limitada a ocho casos.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan evaluaciones específicas de factualidad en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Los resultados del benchmark son específicos de la revisión del modelo, la revisión del benchmark, el contrato de ejecución y el host; cambiar precisión de pesos, precisión de KV cache, modo de razonamiento, plantilla o profundidad especulativa genera un candidato de benchmark distinto.
- Requiere aplicar un parche al servidor MLX-VLM para el procesador nativo de Qwen4 y las llamadas a herramientas XML; sin el parche, el tool calling puede no funcionar correctamente.
- Licencia Apache 2.0 permite uso comercial, pero al ser una derivación experimental conviene validar el comportamiento antes de desplegarla en producción.
- El estado de 260.096 tokens no fue probado ("not run") y queda fuera de la puerta de cuantización ligera del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit-Abliterated
- Modelo base (padre Balanced): https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Release original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mirror BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Commit de MLX-VLM usado: https://github.com/Neywa-Labs/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Dataset del benchmark Shiftedx: https://huggingface.co/datasets/Shiftedx/shiftedx-bench
- Revisión del modelo evaluada: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit-Abliterated/tree/d0f18ed6636e7bd4ea40212a06f228015b5224f8
