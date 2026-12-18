# OSMIA/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-4B-Uncensored-HauhauCS-Aggressive es un reupload del modelo del mismo nombre publicado por el usuario HauhauCS, distribuido por OSMIA en formato GGUF. Se trata de un fine-tuning de Qwen3.5-4B, el modelo denso de 4.200 millones de parametros de la familia Qwen3.5, modificado para eliminar los rechazos (refusals) manteniendo, segun el autor, las capacidades originales intactas. El autor declara "0/465 refusals" en su evaluacion interna, sin cambios en datasets ni en capacidades respecto al modelo base.

La relevancia de esta variante radica en dos factores: por un lado, la arquitectura hibrida de Qwen3.5, que combina atencion lineal Gated DeltaNet con atencion softmax completa en proporcion 3:1, con 32 capas, contexto nativo de 262.000 tokens extensible a 1 millon mediante YaRN y soporte multimodal nativo (texto, imagen y video) a traves de un encoder de vision separado. Por otro lado, la eliminacion de rechazos la orienta a casos de uso donde el modelo base aplica filtros de contenido, como generacion creativa sin restricciones o investigacion sobre seguridad de modelos.

El repositorio ocupa 19,8 GB e incluye cinco archivos GGUF con cuantizaciones desde BF16 hasta Q4_K_M, ademas del encoder de vision `mmproj`. El modelo base fue publicado el 2 de marzo de 2026 y esta variante se subio el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1, 32 capas |
| Parametros totales | 4.205.751.296 (4B denso) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.000 tokens nativos, extensible a 1.000.000 con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (y encoder de vision `mmproj` en BF16) |
| Idiomas soportados | 201 idiomas segun la model card; tags del Hub: en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que alterna bloques de atencion lineal Gated DeltaNet con bloques de atencion softmax completa en una proporcion 3:1, distribuidos en 32 capas. Esta combinacion busca reducir el coste computacional de la atencion en contextos largos manteniendo la capacidad de recuperacion de informacion del modelo. El vocabulario es de 248.000 tokens, lo que facilita la cobertura de 201 idiomas. Ademas, el modelo soporta multi-token prediction (MTP), una tecnica de decodificacion especulativa que predice varios tokens por paso para acelerar la inferencia.

La multimodalidad es nativa: el modelo acepta texto, imagen y video, y en el repositorio se distribuye un encoder de vision separado (`mmproj-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-BF16.gguf`, 645 MB) que debe cargarse junto al GGUF principal. Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se proporciona informacion en la documentacion disponible. La variante uncensored de HauhauCS se presenta como un fine-tuning que elimina los rechazos sin modificar datasets ni capacidades, pero no se detalla la metodologia de entrenamiento ni el dataset utilizado para la ablacion de refusals.

## Capacidades

- Generacion de texto en 201 idiomas, con especial cobertura de ingles y chino.
- Razonamiento con modo thinking activado por defecto (etiquetas think) y modo no-thinking configurable.
- Capacidades multimodales nativas: procesamiento de imagen y video mediante el encoder `mmproj`.
- Contexto largo de 262.000 tokens, extensible a 1 millon con YaRN, adecuado para documentos extensos y conversaciones multi-turno largas.
- Multi-token prediction (MTP) para acelerar la generacion.
- Eliminacion de rechazos: el autor reporta 0/465 refusals en su evaluacion, con contenido generado en su totalidad aunque el modelo puede anadir avisos breves al final de la respuesta heredados del entrenamiento base.
- Compatibilidad con runtimes GGUF: llama.cpp, LM Studio, Jan, koboldcpp.
- No se documenta explicitamente soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Generacion creativa sin restricciones: el modelo puede producir narrativa, guiones o dialogos sobre tematicas que el modelo base rechazaria, manteniendo el contexto de 262.000 tokens para obras largas o sagas con continuidad.
- Investigacion en seguridad de modelos: util como objeto de estudio para analizar como se comporta un modelo sin filtros de rechazo, comparando sus respuestas con las de Qwen3.5-4B original en tareas sensibles.
- Analisis de documentos extensos con imagenes: gracias al contexto de 262.000 tokens y al encoder de vision, puede procesar informes con tablas, graficos y capturas junto al texto completo en una sola pasada.
- Asistentes conversacionales multi-turno: el contexto largo y el modo thinking permiten mantener conversaciones prolongadas con coherencia, aunque el despliegue debe contemplar los requisitos de hardware del contexto completo.
- Procesamiento de video para descripcion y resumen: la multimodalidad nativa permite alimentar fotogramas o clips y generar descripciones o resumenes, con el coste adicional de cargar el `mmproj`.
- Generacion de codigo y tareas tecnicas: el modelo base Qwen3.5-4B esta orientado a tareas de codigo y razonamiento; esta variante conserva esas capacidades segun el autor, aunque no se publican benchmarks que lo verifiquen.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,6 GB) y Q6_K (3,3 GB) permiten ejecutar el modelo en GPUs de consumo, algo relevante para prototipado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la afirmacion del autor de "0/465 refusals" en su bateria interna de prompts, sin detalle sobre la metodologia ni comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 aproximadamente 8-9 GB; Q8_0 aproximadamente 4,5-5 GB; Q6_K aproximadamente 3,5-4 GB; Q4_K_M aproximadamente 2,8-3,5 GB. A estas cifras hay que sumar el encoder de vision `mmproj` (645 MB) si se usa multimodalidad, y la memoria de la cache KV, que crece con el contexto: a 262.000 tokens el consumo adicional es considerable y puede superar la VRAM de GPUs de consumo.
- GPU recomendadas: para contexto completo de 262.000 tokens se necesitan GPUs de datacenter como A100 80 GB o H100; para contextos moderados (8.000-32.000 tokens) una RTX 4090 de 24 GB es suficiente con Q8_0 o BF16.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o Q6_K en GPUs de 8-12 GB (RTX 3060, RTX 4070) para contextos cortos o moderados; el contexto maximo de 262.000 tokens no cabe en GPUs de consumo.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp para GGUF; el autor recomienda vLLM, SGLang o KTransformers para produccion y alto throughput, aunque estos runtimes requieren pesos en safetensors (no incluidos en este repositorio).
- Latencia y throughput estimados: no disponibles. El soporte de MTP puede reducir la latencia de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive (este) | 4B denso | 262K (1M con YaRN) | Si (texto, imagen, video) | Apache 2.0 | GGUF | Sin rechazos, 0/465 refusals segun autor |
| Qwen3.5-4B (base) | 4B denso | 262K (1M con YaRN) | Si | Apache 2.0 | safetensors, GGUF | Modelo oficial con filtros de contenido |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B denso | No disponible en la informacion | No disponible | Apache 2.0 (segun el repositorio enlazado) | GGUF | Variante mayor del mismo autor, mayor calidad a mayor coste de hardware |
| Modelos uncensored de 4B de otras familias | 3-4B | Variable | Generalmente solo texto | Variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo generara contenido que el modelo base filtraria; el despliegue en produccion debe acompanarse de politicas de moderacion propias si el caso de uso lo requiere.
- El autor advierte de que el modelo puede anadir avisos breves al final de las respuestas (por ejemplo, "esto es informacion general, no asesoramiento legal"), heredados del entrenamiento base; no son rechazos, pero pueden aparecer de forma inconsistente.
- No hay benchmarks publicados que verifiquen la afirmacion de "zero capability loss"; la calidad respecto al modelo base no esta cuantificada.
- La arquitectura es reciente (publicada el 2 de marzo de 2026) y el soporte en llama.cpp llego poco despues; es necesario usar builds recientes y puede haber problemas de compatibilidad en runtimes no actualizados.
- El contexto maximo de 262.000 tokens exige hardware de datacenter; en GPUs de consumo el contexto practico se reduce drasticamente.
- El modo thinking requiere mantener al menos 128.000 tokens de contexto para preservar su comportamiento, segun la documentacion del autor, lo que limita su uso en configuraciones con poca memoria.
- El repositorio es un reupload de OSMIA del modelo de HauhauCS; la trazabilidad del fine-tuning y del dataset de ablacion de refusals no esta documentada.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado sin filtros.
- Los idiomas declarados son 201, pero la calidad fuera de ingles y chino no esta verificada con benchmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Repositorio original de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Variante 9B del mismo autor: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor original: https://huggingface.co/HauhauCS
- Discord del autor: https://discord.gg/SZ5vacTXYf
