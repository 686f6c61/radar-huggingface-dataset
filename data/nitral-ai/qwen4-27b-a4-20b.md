# Nitral-AI/Qwen4-27B-A4.20B

## Resumen

Qwen4-27B-A4.20B es una variante podada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Nitral-AI. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con backbone de lenguaje de 26,98B parametros y 27.425.871.728 parametros totales en el checkpoint (incluyendo tabla Engram, pesos de vision y cabeza MTP). La poda se realizo con la implementacion REAP de Unsloth con modificaciones locales, eliminando 64 de los 256 expertos enrutados por capa y ajustando el top-k de enrutamiento de 8 a 15 expertos por token.

El modelo conserva 192 de 256 expertos enrutados en cada una de las 40 capas del backbone de lenguaje, mas un experto compartido por capa. El checkpoint en BF16 incluye pesos de vision, la tabla completa de embeddings n-gram (Engram, con 20,48B pesos escalares que ocupan unos 40,96 GB) y una cabeza de prediccion multi-token (MTP) podada tambien a 192 expertos. El resultado es un ahorro de 16,52 GB de almacenamiento (aproximadamente un 14,5%) respecto al modelo original de 113,65 GB.

La relevancia de esta ficha es limitada por la ausencia de evaluaciones publicadas: la propia model card indica que los resultados comparativos de calidad, contexto largo, vision y throughput estan pendientes. El modelo mantiene el limite de contexto upstream de 1.048.576 tokens, aunque la longitud practica dependera del runtime y la memoria disponible. La licencia es "other" y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con vision, Engram y cabeza MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 27.425.871.728 (checkpoint completo, incluye Engram, vision y MTP) |
| Parametros activos | A4.20B (estimacion tensorial de pesos activos del backbone de lenguaje por token, excluye embeddings de entrada, Engram, vision y MTP) |
| Longitud de contexto | 1.048.576 tokens (limite upstream de configuracion) |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint BF16) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es una variante podada de Qwen4-35B-A3B, un MoE con 40 capas en el backbone de lenguaje. Cada capa conserva 192 expertos enrutados de los 256 originales, mas un experto compartido. El enrutamiento selecciona 15 expertos enrutados por token (frente a los 8 del modelo original), lo que anade aproximadamente 881M de pesos de expertos enrutados por token a estas dimensiones de capa. La cabeza MTP tambien fue podada de 256 a 192 expertos enrutados.

La poda se realizo con la implementacion REAP de Unsloth con cambios locales: una calibracion por capas puntuo los expertos enrutados y el export elimino 64 por capa de lenguaje. El checkpoint incluye ademas la tabla Engram completa (20,48B pesos escalares, unos 40,96 GB en BF16) y pesos de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en esta variante; la model card solo describe propiedades del checkpoint y tamanos de fichero medidos.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y generacion de codigo: capacidades heredadas del backbone Qwen4, aunque no se publican evaluaciones especificas de esta variante.
- Vision: el checkpoint incluye pesos de vision, por lo que se espera soporte de entrada multimodal, si bien la model card no detalla el modo de uso ni la calidad.
- Prediccion multi-token (MTP): cabeza podada incluida en el checkpoint, orientada a decodificacion especulativa.
- Embeddings n-gram via tabla Engram.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Procesamiento de documentos largos en ingles: el limite de contexto de 1.048.576 tokens permite ingerir libros completos, expedientes o bases de codigo extensas en una sola pasada, aunque la longitud practica dependera de la memoria del runtime.
- Generacion de codigo asistida: el backbone Qwen4 y la cabeza MTP favorecen decodificacion especulativa, util en asistentes de IDE donde importa el throughput por token.
- Experimentacion en investigacion sobre poda MoE: el modelo sirve como caso de estudio reproducible de REAP con top-k ampliado, comparando comportamiento frente al Qwen4-35B-A3B original.
- Pipelines multimodales ligeros: al incluir pesos de vision, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion de documentos escaneados, previa validacion de calidad.
- Despliegue en infraestructura con memoria limitada: el ahorro de 16,52 GB respecto al original facilita alojar el checkpoint en nodos con menos VRAM, siempre que se cuantice o se use offloading.
- Evaluacion comparativa de variantes podadas: util para equipos que miden el impacto de reducir expertos y aumentar top-k en latencia y calidad antes de adoptar una version en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de calidad comparativa, precision en contexto largo, precision de vision y throughput estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint pesa 97,13 GB en disco, por lo que la inferencia completa en BF16 requiere del orden de 100 GB o mas de memoria, incluyendo overhead de runtime y cache KV.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; seria necesario generarlas. En 4 bits, el peso del backbone y Engram podria reducirse sustancialmente, pero no hay cifras oficiales.
- GPU recomendadas: para BF16, multiples A100 80GB o H100 80GB con tensor parallelism; una sola GPU de 80 GB no basta para el checkpoint completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriria cuantizacion agresiva y offloading, sin datos de rendimiento disponibles.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversion a GGUF); Ollama solo tras generar un GGUF. No hay confirmacion de compatibilidad especifica en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-A4.20B | 27,43B (checkpoint) | A4.20B (estimado) | 1.048.576 | other | Hugging Face |
| Qwen4-35B-A3B | 35,04B (backbone) | no disponible en la informacion | 1.048.576 | no disponible | Hugging Face (Qwen) |
| Otras variantes podadas de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos en la informacion proporcionada es el modelo upstream Qwen4-35B-A3B, del que esta variante elimina 64 expertos por capa y modifica el top-k. No se dispone de datos de rendimiento para establecer comparaciones de calidad.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: no hay benchmarks de calidad, contexto largo ni vision, lo que impide validar el impacto de la poda y del top-k ampliado.
- La poda y el cambio de enrutamiento pueden alterar el comportamiento de generacion respecto al modelo original; la model card lo advierte explicitamente.
- Solo soporta ingles segun la declaracion de idiomas.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se detallan restricciones en la informacion disponible.
- Riesgo de alucinacion no cuantificado; sin evaluaciones no puede estimarse.
- El limite de contexto de 1.048.576 tokens es teorico; la longitud practica depende del runtime y la memoria.
- El checkpoint BF16 de 97,13 GB exige infraestructura de multiples GPU; no se ofrecen versiones cuantizadas oficiales.
- La estimacion A4.20B describe el enrutamiento y no predice latencia ni tokens por segundo.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nitral-AI/Qwen4-27B-A4.20B
- Model card upstream Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
