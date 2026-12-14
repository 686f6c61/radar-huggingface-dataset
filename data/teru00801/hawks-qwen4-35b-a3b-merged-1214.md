# teru00801/hawks-qwen4-35b-a3b-merged-1214

## Resumen

Hawks-qwen4-35b-a3b-merged-1214 es un modelo multimodal de tipo image-text-to-text publicado por el usuario teru00801 en Hugging Face. Se trata de un merge de un adaptador LoRA sobre el checkpoint base Qwen/Qwen4-35B-A3B, con los pesos del adaptador ya integrados en los shards del modelo base en formato Hugging Face (safetensors). El autor indica que todo lo que el LoRA no modifico (la tabla de embeddings n-gram PLE, la cabeza MTP, el vision tower y los ficheros del tokenizer) es byte-identico al checkpoint base.

El modelo emplea la arquitectura qwen4_moe, una mezcla de expertos con 56.823.261.843 parametros totales segun los metadatos del Hub (etiquetado comercialmente como 35B-A3B, lo que sugiere aproximadamente 35.000 millones de parametros y unos 3.000 millones activos por token, aunque el dato exacto de parametros activos no esta confirmado en la informacion disponible). El repositorio ocupa 113,7 GB, coherente con pesos en precision bf16/fp16.

Su relevancia es limitada y muy especifica: se trata de un merge personal sin descargas ni likes en el momento de la consulta, sin licencia declarada y sin model card detallada sobre datos de entrenamiento, benchmarks o capacidades. Resulta util unicamente como referencia para quienes sigan el ecosistema de merges sobre Qwen4 o necesiten reproducir el proceso de fusion de LoRA descrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, transformer multimodal con vision tower y cabeza MTP) |
| Parametros totales | 56.823.261.843 (metadatos Hub); etiquetado comercial 35B-A3B |
| Parametros activos | no disponible (la etiqueta A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el autor menciona cuantizacion con oMLX oQ en Apple Silicon |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato HF, transformers) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) multimodal de la familia Qwen4, con un vision tower para entrada de imagenes, una tabla de embeddings n-gram (PLE) y una cabeza MTP (multi-token prediction). El modelo es el resultado de fusionar un adaptador LoRA sobre el checkpoint base Qwen/Qwen4-35B-A3B; el fichero merge_info.json del repositorio registra la revision base y el hash del adaptador, lo que permite auditar el proceso de merge.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni sobre el contenido o proposito del adaptador LoRA fusionado. Tampoco se detallan innovaciones tecnicas adicionales mas alla de las propias de la arquitectura base (PLE, MTP, vision tower), de las que el merge no altera nada segun el autor.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin datos especificos publicados para este merge.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el vision tower se conserva intacto respecto al checkpoint base.
- Prediccion multi-token (cabeza MTP): presente en el checkpoint base y sin modificar por el merge.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Modo thinking: no disponible.
- Cuantizacion en Apple Silicon mediante oMLX oQ, con soporte de Trust Remote Code para el tokenizer (que se distribuye como codigo Python).

## Casos de uso

- Reproduccion de merges LoRA: el repositorio sirve como referencia para verificar el proceso de fusion de un adaptador sobre Qwen4-35B-A3B, comparando merge_info.json con el checkpoint base.
- Investigacion sobre mezclas de expertos multimodales: permite estudiar el comportamiento de la arquitectura qwen4_moe con vision tower y cabeza MTP en entornos de laboratorio.
- Pruebas de cuantizacion en Apple Silicon: el autor documenta el flujo con oMLX oQ, util para validar pipelines de cuantizacion en Mac con memoria unificada.
- Experimentos de image-text-to-text: al conservar el vision tower del base, puede emplearse en tareas de descripcion de imagenes o VQA en fase de evaluacion interna.
- Benchmarking comparativo frente al checkpoint base: permite medir el efecto del LoRA fusionado en tareas concretas, siempre que se disponga de un conjunto de evaluacion propio.
- Despliegue interno con transformers: compatible con la libreria transformers y con endpoints compatibles, adecuado para entornos controlados donde no se exija licencia comercial clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: el repositorio pesa 113,7 GB, por lo que se necesita al menos ese espacio en memoria, tipicamente 2 GPU de 80 GB (A100/H100) o configuraciones equivalentes con memoria unificada.
- Cuantizacion a 8 bits: estimacion aproximada de 57 GB, viable en una A100 80 GB o H100 80 GB.
- Cuantizacion a 4 bits: estimacion aproximada de 28-30 GB, viable en una RTX 5090 (32 GB) o en Mac con memoria unificada de 32 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, RTX 5090 o configuraciones multi-GPU con suficiente VRAM agregada.
- Despliegue: transformers (libreria declarada); el autor menciona oMLX oQ para cuantizacion en Apple Silicon. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hawks-qwen4-35b-a3b-merged-1214 | 56,8B totales (etiqueta 35B-A3B) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | etiqueta 35B-A3B | no disponible | la del modelo base (no confirmada aqui) | Hugging Face |
| Alternativas MoE multimodales de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue en produccion.
- Model card minima: no hay informacion sobre datos de entrenamiento, idiomas, contexto ni evaluacion, lo que impide estimar sesgos o calidad de forma fiable.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks publicados no es posible acotar su magnitud en este merge.
- Sesgos conocidos: no documentados; al derivar del checkpoint base, hereda los sesgos de este, que tampoco se detallan.
- Limitaciones de contexto e idioma: desconocidas por falta de datos en el Hub.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria y el soporte.
- Requiere Trust Remote Code en oMLX porque el tokenizer se distribuye como codigo Python; conviene auditar dicho codigo antes de ejecutarlo.
- El merge no altera PLE, MTP, vision tower ni tokenizer, pero cualquier diferencia de comportamiento frente al base proviene exclusivamente del LoRA fusionado, cuyo contenido no se describe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teru00801/hawks-qwen4-35b-a3b-merged-1214
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
