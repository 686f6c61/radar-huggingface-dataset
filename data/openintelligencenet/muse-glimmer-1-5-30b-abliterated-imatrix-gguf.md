# OpenIntelligenceNet/Muse-Glimmer-1.5-30B-Abliterated-Imatrix-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-Imatrix-GGUF es una coleccion de cuantizaciones GGUF del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por OpenIntelligenceNet. El modelo base tiene aproximadamente 27.854 millones de parametros (etiquetado comercialmente como 30B) y ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, produciendo un modelo conversacional sin censura. Esta ficha se centra en la distribucion GGUF, generada con llama.cpp en el commit `3e09b63`.

La relevancia practica de esta publicacion reside en que ofrece cuantizaciones con calibracion imatrix (Q2_K, Q3_K_M, Q4_K_M, Q5_K_M e IQ1_S) junto con cuantizaciones estaticas (Q6_K y Q8_0), ademas de un proyector de vision (`mmproj`) en Q8_0 que indica soporte multimodal. La licencia declarada es Apache 2.0. El repositorio ocupa 122,2 GB y, en el momento de la consulta, registra 0 descargas y 0 likes, por lo que se trata de una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; el modelo base es un transformer de ~27,85B parametros) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M (imatrix), Q4_K_M (imatrix), Q3_K_M (imatrix), Q2_K (imatrix), IQ1_S (imatrix); proyector de vision mmproj en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card solo indica que el modelo deriva de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored y que ha sido "abliterated", tecnica que suele consistir en identificar y suprimir direcciones de activacion asociadas al rechazo de peticiones.

En cuanto al proceso de cuantizacion, todas las variantes se generaron a partir del archivo Q8_0 (no desde BF16), lo que introduce una perdida acumulada de calidad respecto al original. Las cuantizaciones Q2_K, Q3_K_M, Q4_K_M, Q5_K_M e IQ1_S emplean calibracion imatrix con el dataset OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, renderizado en el formato de chat del modelo y limitado a 100 fragmentos de 2048 tokens. La presencia de un archivo `mmproj` en Q8_0 sugiere que el modelo base incorpora un codificador de vision, aunque la model card no lo describe en detalle.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Comportamiento "uncensored": el proceso de abliteration elimina los rechazos habituales, lo que permite respuestas sin filtros de seguridad.
- Soporte multimodal probable mediante el proyector de vision `mmproj-Muse-Glimmer-1.5-30B-Abliterated-Q8_0.gguf`, cargable con `--mmproj` en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo base no modificado, midiendo cambios en tasas de rechazo y calidad.
- Despliegue local en equipos con VRAM limitada: las cuantizaciones Q4_K_M y Q5_K_M con imatrix permiten ejecutar un modelo de ~28B en GPUs de consumo mediante llama.cpp u Ollama, algo inviable con pesos en BF16.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o contenido sensible donde los filtros de seguridad del modelo base resultan demasiado restrictivos.
- Procesamiento de imagenes en local: cargando el `mmproj` en Q8_0 junto con una cuantizacion Q4_K_M o Q5_K_M se obtiene un pipeline multimodal ejecutable en una sola GPU de consumo.
- Evaluacion de cuantizaciones extremas: los archivos IQ1_S y Q2_K permiten medir la degradacion de calidad en regimenes de muy baja precision, util para decidir el compromiso calidad/VRAM en produccion.
- Integracion en pipelines conversacionales con endpoints compatibles: el tag `endpoints_compatible` facilita servirlo con servidores compatibles con la API de OpenAI para prototipos de chatbots internos sin restricciones tematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun benchmark y advierte de que los archivos de 1 y 2 bits pierden mucha calidad.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de archivo y overhead de contexto):
  - Q8_0: ~30-32 GB
  - Q6_K: ~23-25 GB
  - Q5_K_M: ~19-21 GB
  - Q4_K_M: ~16-18 GB
  - Q3_K_M: ~13-15 GB
  - Q2_K: ~10-12 GB
  - IQ1_S: ~7-9 GB
  - Proyector de vision mmproj Q8_0: ~1-2 GB adicionales
- GPU recomendadas: A100 40GB o H100 para Q8_0; RTX 4090 (24 GB) para Q5_K_M y Q4_K_M; RTX 3090 (24 GB) equivalente; GPUs de 16 GB para Q3_K_M con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 12 GB solo con Q2_K o IQ1_S, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp (formato nativo, commit de referencia `3e09b63`), Ollama, servidores compatibles con endpoints OpenAI; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-Imatrix-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF | Abliterated, uncensored, con mmproj de vision |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27,85B | no disponible | no disponible | safetensors (presumible) | Modelo base del que deriva esta cuantizacion |
| Modelos GGUF de ~30B con imatrix (p. ej. familias Qwen/Llama) | ~30B | variable | variable | GGUF | Alternativas genericas de la misma categoria; datos concretos no disponibles |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros, lo que exige controles externos en cualquier despliegue.
- Riesgo de alucinacion: no hay benchmarks que cuantifiquen la fidelidad factual; los modelos abliterated suelen degradar ligeramente capacidades de instruccion y razonamiento.
- Las cuantizaciones Q2_K e IQ1_S pierden mucha calidad segun la propia model card; no deben usarse en produccion sin evaluacion previa.
- Todas las cuantizaciones derivan del Q8_0 y no del BF16 original, acumulando una perdida adicional de precision.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar un rendimiento multilingue o contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de informacion sobre el modelo base y su proceso de entrenamiento impide verificar obligaciones adicionales de atribucion o restricciones heredadas.
- El repositorio tiene 0 descargas y 0 likes: no existe validacion comunitaria de la calidad de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenIntelligenceNet/Muse-Glimmer-1.5-30B-Abliterated-Imatrix-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Dataset de calibracion imatrix: https://huggingface.co/datasets/OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data
- llama.cpp (commit de referencia `3e09b63`): https://github.com/ggerganov/llama.cpp
