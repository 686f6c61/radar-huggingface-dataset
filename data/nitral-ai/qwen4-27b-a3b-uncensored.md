# Nitral-AI/Qwen4-27B-A3B-Uncensored

## Resumen

Qwen4-27B-A3B-Uncensored es una variante podada del modelo multimodal Qwen4-35B-A3B-Uncensored, publicada por Nitral-AI. Se trata de un transformer de mezcla de expertos (MoE) con capacidad de vision, derivado del linaje Qwen4 de Alibaba, sobre el que se ha aplicado una reduccion calibrada de expertos enrutados mediante la tecnica REAP. El resultado conserva 192 de los 256 expertos enrutados por capa en las 40 capas del backbone linguistico, manteniendo una seleccion top-8 mas un experto compartido por token.

El modelo resuelve el problema del coste de almacenamiento y despliegue de un MoE grande: el checkpoint BF16 pasa de 113,65 GB a 97,13 GB, un ahorro de 16,52 GB (aproximadamente el 14,5 %), eliminando 8,05B de parametros de expertos enrutados del backbone linguistico. La denominacion A3B indica que se activan unos 3,32B de parametros del backbone por token de texto generado, lo que lo situa en una franja de computo por token propia de un modelo mucho mas pequeno pese a su tamano total.

Es relevante ahora porque combina tres tendencias recientes: arquitecturas MoE con poda de expertos para reducir huella, modelos multimodales image-text-to-text y variantes sin censura orientadas a investigacion. Incluye ademas pesos de vision, la tabla de embeddings n-gram Engram completa y una cabeza de prediccion multi-token (MTP) podada, lo que lo hace interesante para estudiar el efecto de la poda sobre el comportamiento generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP y embeddings Engram |
| Parametros totales | 27.425.871.728 (backbone linguistico: 26,98B; total con Engram, vision y MTP: 48,56B) |
| Parametros activos | ~3,32B por token de texto generado (estimacion basada en tensores) |
| Longitud de contexto | 1.048.576 tokens segun configuracion (limite heredado del modelo upstream); contexto practico dependiente del runtime y la memoria |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), 33 shards indexados, 97,13 GB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas en el backbone linguistico. Cada capa contiene 256 expertos enrutados en el modelo original, de los que este checkpoint conserva 192 tras la poda, mas un experto compartido por capa. El enrutamiento se mantiene en top-8: cada token activa ocho expertos enrutados y el experto compartido. La cabeza MTP tambien fue podada a 192 expertos enrutados y actualizada con los pesos revisados de Qwen. El checkpoint incorpora los pesos de vision y la tabla Engram completa, que contiene 20,48B de pesos escalares y ocupa 40,96 GB del checkpoint BF16.

El entrenamiento se hereda del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, del que no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica de esta ficha es la poda de expertos: se aplico la implementacion REAP de Unsloth con soporte local para Qwen4, con calibracion por capas para puntuar los expertos enrutados y exportar la eliminacion de 64 expertos por capa, sumando 8,05B de parametros de expertos retirados. La model card advierte que la poda puede alterar el comportamiento generativo aunque se conserve el top-k original de enrutamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con pesos de vision incluidos.
- Razonamiento multi-paso y conversacion multi-turno, apoyado en una ventana de contexto configurada de hasta 1.048.576 tokens.
- Prediccion multi-token (MTP) mediante cabeza dedicada, util para decodificacion especulativa o generacion acelerada.
- Embeddings n-gram Engram completos, orientados a mejorar la representacion de secuencias.
- Generacion sin censura (variante uncensored), orientada a investigacion sobre alineamiento y filtrado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion sobre poda de expertos en MoE: comparar el comportamiento de este checkpoint podado frente al modelo base de 35B para medir el impacto de eliminar 64 expertos por capa en calidad y diversidad de generacion.
- Despliegue de un MoE multimodal con menor huella de almacenamiento: el ahorro de 16,52 GB en disco frente al modelo base facilita el alojamiento en infraestructuras con cuotas de almacenamiento ajustadas, manteniendo vision y contexto largo.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, puede emplearse para generar descripciones, responder preguntas sobre imagenes o extraer informacion de documentos escaneados en ingles.
- Experimentacion en decodificacion especulativa: la cabeza MTP podada permite probar tecnicas de prediccion multi-token para acelerar la generacion en pipelines de investigacion.
- Estudio de alineamiento y censura: al ser una variante uncensored, sirve como material de analisis sobre como cambia el comportamiento del modelo al retirar capas de filtrado, util en entornos de investigacion controlados.
- Procesamiento de documentos largos en ingles: la ventana configurada de 1.048.576 tokens permite experimentar con resumen o extraccion sobre corpus extensos, siempre que el runtime y la memoria lo permitan.
- Evaluacion comparativa de arquitecturas MoE con Engram: la tabla de embeddings n-gram completa permite investigar el efecto de estos embeddings en tareas de recuperacion o modelado de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados comparativos de calidad, precision en contexto largo, precision de vision y throughput de esta release estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma oficial; el checkpoint completo en disco ocupa 97,13 GB, por lo que la inferencia en BF16 requiere agregar memoria para el estado de ejecucion y el KV cache, lo que en la practica exige multiples GPU.
- Con cuantizacion: no se documentan cuantizaciones publicadas (GGUF, AWQ, GPTQ); al ser un MoE de ~27,4B parametros totales, una cuantizacion de 4 bits rondaria los 14-16 GB de pesos, pero este dato es una estimacion y no esta confirmado por el autor.
- GPU recomendadas: no especificadas. Para BF16 con contexto largo se necesitarian configuraciones multi-GPU de clase A100/H100; para cuantizaciones de 4 bits podria caber en una RTX 4090 de 24 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: la libreria indicada es transformers; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card senala que el rendimiento real depende del runtime y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Uncensored (este) | 27,43B (48,56B con Engram, vision y MTP) | ~3,32B | 1.048.576 | Apache 2.0 | 192 expertos enrutados por capa, poda REAP |
| Qwen4-35B-A3B-Uncensored (base) | 35,04B backbone (56,82B total) | ~3,32B (top-8) | 1.048.576 | no disponible en la informacion | 256 expertos enrutados por capa, sin poda |
| Qwen4-35B-A3B (upstream) | 35,04B backbone | ~3,32B (top-8) | 1.048.576 | no disponible en la informacion | Modelo original de Qwen, con MTP revisado |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos puede cambiar el comportamiento generativo aunque se conserve el top-8 de enrutamiento; no hay evaluacion publicada que cuantifique la perdida de calidad frente al modelo base.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La ventana de contexto de 1.048.576 tokens es un limite de configuracion heredado; el contexto practico depende de la memoria disponible y del runtime, y no hay pruebas publicadas de precision en contexto largo.
- La variante es uncensored: puede generar contenido sin los filtros habituales, lo que exige controles adicionales en cualquier despliegue orientado al publico.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo podado y sin benchmarks publicados, conviene validar sus salidas en tareas criticas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento heredados pueden imponer condiciones adicionales no detalladas en la informacion disponible.
- El checkpoint en BF16 ocupa 97,13 GB, lo que limita su despliegue a infraestructuras con almacenamiento y memoria abundantes.
- No se documentan cuantizaciones oficiales ni integracion con frameworks de inferencia de alto rendimiento, lo que puede complicar el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nitral-AI/Qwen4-27B-A3B-Uncensored
- Checkpoint fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Model card upstream de Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision de los pesos MTP de Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Especificacion de contexto upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B#model-overview
