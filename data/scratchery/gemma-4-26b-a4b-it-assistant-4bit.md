# scratchery/gemma-4-26B-A4B-it-assistant-4bit

## Resumen

`scratchery/gemma-4-26B-A4B-it-assistant-4bit` es un repositorio derivado (espejo reempaquetado) de un modelo auxiliar de tipo *drafter* para decodificacion especulativa, asociado a la familia Gemma 4 de Google. El modelo base declarado es `mlx-community/gemma-4-26B-A4B-it-assistant-bf16`, y el modelo original al que se remonta la cadena es `google/gemma-4-26B-A4B-it-assistant`. No es un modelo de proposito general: su funcion es proponer tokens candidatos que un modelo Gemma 4 principal verifica, acelerando la generacion sin alterar la distribucion de salida.

El repositorio esta en formato MLX (Apple Silicon), cuantizado a 4 bits, y ocupa 0,3 GB. El autor lo describe como una re-disposicion de los shards safetensors de otro espejo (`guardiangate1775/gemma-4-26B-A4B-it-assistant-4bit`, revision `2ed85dcee83fa798fd62aaafea26366c0938c02e`) para alinear los datos de los tensores a 16 bytes, sin modificar nombres, dtypes, formas ni bytes. Este detalle es relevante para desarrolladores que cargan pesos en hardware con requisitos de alineacion estrictos.

Su interes practico es acotado pero concreto: permite desplegar decodificacion especulativa con Gemma 4 en Macs con Apple Silicon usando `mlx-vlm`, reduciendo la latencia de inferencia con un coste de memoria minimo (0,3 GB en disco en 4 bits). No hay informacion publicada sobre benchmarks, idiomas soportados ni datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), rol de drafter para decodificacion especulativa; detalles internos no disponibles |
| Parametros totales | No disponible (el ID sugiere 26B-A4B, pero el recuento no esta verificado y el repo pesa 0,3 GB, lo que corresponde a un drafter pequeno, no al modelo de 26B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el base esta en bf16 |
| Idiomas soportados | No disponible |
| Licencia | `gemma` (el modelo original se publica bajo Apache 2.0 segun la model card; la etiqueta del repo conserva `license: gemma`) |
| Formato de pesos | safetensors (MLX, shards alineados a 16 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Los tags indican `speculative-decoding`, `mtp` (multi-token prediction) y `drafter`, lo que sitúa al modelo como un componente auxiliar de decodificacion especulativa: genera propuestas de tokens que el modelo Gemma 4 principal valida en paralelo. El sufijo `assistant` en el nombre del modelo base sugiere un modelo asistente/drafter, pero no hay documentacion en la informacion proporcionada que detalle su diseno, numero de capas, dimensiones ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO).

La unica innovacion tecnica documentada es el reempaquetado de los shards safetensors: la cabecera se rellena con espacios finales y los tensores cuyo tamano no es multiplo de 16 bytes se mueven al final de su shard, de modo que todos los datos quedan alineados a 16 bytes. Segun el autor, cualquier lector de safetensors carga el modelo igual que antes. El modelo se convirtio a MLX con `mlx-vlm` version 0.5.0.

## Capacidades

- Generacion de texto como drafter en decodificacion especulativa (proposicion de tokens candidatos).
- Multi-token prediction (tag `mtp`).
- Integracion con `mlx-vlm` para inferencia en Apple Silicon.
- La model card incluye un ejemplo de generacion con imagen (`--image`), lo que sugiere soporte multimodal en el pipeline, aunque no se detalla si el drafter en si procesa imagenes.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Aceleracion de inferencia de Gemma 4 en Mac: usar este drafter junto al modelo Gemma 4 principal en `mlx-vlm` para reducir la latencia por token mediante decodificacion especulativa, aprovechando su tamano reducido (0,3 GB en disco en 4 bits).
- Despliegue local en Apple Silicon con memoria limitada: el drafter ocupa muy poca memoria, por lo que puede convivir con el modelo principal en equipos con 16-32 GB de memoria unificada sin comprometer el presupuesto de VRAM.
- Pipelines de generacion de texto en produccion sobre macOS: integrar el par drafter + modelo principal en servicios locales que requieran baja latencia interactiva.
- Evaluacion de tecnicas de decodificacion especulativa: usar el repositorio como referencia para comparar throughput con y sin drafter en MLX.
- Pruebas de compatibilidad de safetensors alineados a 16 bytes: validar lectores y runtimes propios frente a un repositorio con shards re-disposicionados sin cambios en los tensores.
- Prototipado de asistentes conversacionales locales: combinar el drafter con el modelo principal para reducir el tiempo de respuesta en aplicaciones de chat en escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma oficial. El repo pesa 0,3 GB en 4 bits, por lo que la huella del drafter es del orden de cientos de MB; el modelo principal Gemma 4 26B-A4B necesitara bastante mas.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada, dado que el formato es MLX. No hay datos para GPU NVIDIA/AMD.
- Cabe en consumer GPU: si, en el sentido de que el drafter es pequeno; el modelo principal determina el requisito real.
- Opciones de despliegue: `mlx-vlm` (libreria declarada). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Formato |
|---|---|---|---|---|---|
| `scratchery/gemma-4-26B-A4B-it-assistant-4bit` | No disponible (drafter) | No disponible | Drafter especulativo | `gemma` / Apache 2.0 (segun model card) | MLX safetensors 4-bit |
| `mlx-community/gemma-4-26B-A4B-it-assistant-bf16` | No disponible | No disponible | Drafter especulativo | Gemma | MLX safetensors bf16 |
| `google/gemma-4-26B-A4B-it-assistant` | No disponible | No disponible | Drafter especulativo | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo tiene sentido como drafter junto a un modelo Gemma 4 principal; usarlo de forma aislada para generacion de texto no es su caso de uso previsto.
- El recuento de parametros no esta verificado y el ID puede inducir a confusion: el repo pesa 0,3 GB, muy lejos de un modelo de 26B.
- La licencia presenta ambiguedad: la etiqueta del repo es `gemma`, mientras que la model card afirma que el modelo original se publica bajo Apache 2.0; conviene verificar los terminos de la licencia Gemma 4 antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- El reempaquetado de shards, aunque declarado equivalente, es una modificacion no oficial respecto al modelo original; conviene validar la carga en el runtime objetivo.
- No se indica soporte para ecosistemas distintos de MLX (vLLM, llama.cpp, TGI), lo que limita su uso a Apple Silicon.

## Enlaces

- Repositorio: https://huggingface.co/scratchery/gemma-4-26B-A4B-it-assistant-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-assistant-bf16
- Espejo de origen: https://huggingface.co/guardiangate1775/gemma-4-26B-A4B-it-assistant-4bit
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
