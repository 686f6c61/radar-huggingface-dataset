# oxalis-ink/gemma-4-e2b-qat-mobile-mlx

## Resumen

gemma-4-e2b-qat-mobile-mlx es una conversión del modelo Gemma 4 E2B en su variante instruction-tuned con cuantización consciente del entrenamiento (QAT) y orientación móvil, publicada por el usuario oxalis-ink. El modelo original lo desarrolla Google y esta conversión lo adapta al formato affine de MLX para su carga en dispositivos Apple mediante mlx-swift. El repositorio contiene 4.797.113.635 parámetros en safetensors con un tamano total de 2,3 GB, lo que refleja la cuantización a 4 bits.

La aportación concreta de esta ficha es el reempaquetado de los pesos cuantizados simétricos con signo de Google (con `quant_method: "gemma"`) al formato affine estándar de MLX con `uint32` para `weight`, `scales` y `biases`, usando `group_size=128`, preservando las escalas de activación por tensor (`input_activation_scale` y `output_activation_scale`). Además se ata `lm_head` a `embed_tokens`, se eliminan las torres de audio no usadas y las proyecciones KV compartidas, y se consolida todo en un único `model.safetensors`.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal image-text-to-text de Google en hardware Apple con MLX, manteniendo la fidelidad bit-exacta respecto a la conversión de referencia de mlx-community. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E2B; pesos reempaquetados a MLX affine |
| Parametros totales | 4.797.113.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (QAT), affine `group_size=128`, con escalas de activacion SRQ por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine, `uint32` weight/scales/biases), un unico `model.safetensors` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it-qat-mobile-transformers`, una variante de Gemma 4 E2B instruction-tuned con cuantizacion consciente del entrenamiento (QAT) y optimizada para movil. La conversion de oxalis-ink parte de la version MLX de mlx-community (`mlx-community/gemma-4-E2B-it-qat-mobile`, commit `0548ff6ddfb8`) y reempaqueta los pesos cuantizados simetricos con signo de Google al formato affine de MLX.

Los cambios tecnicos documentados incluyen: repack de pesos cuantizados (`quant_method: "gemma"`) a `uint32` con `group_size=128`; preservacion de las escalas de activacion SRQ (`input_activation_scale`/`output_activation_scale`); atado de `lm_head` a `embed_tokens`; eliminacion de `audio_tower`/`embed_audio` y de proyecciones KV compartidas; y consolidacion en un unico `model.safetensors` para carga on-device en `mlx-swift`. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento de imagen y texto de entrada (multimodal image-text-to-text).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (audio): la torre de audio fue eliminada en esta conversion, por lo que no soporta audio.

## Casos de uso

- Inferencia on-device en macOS/iOS con MLX: cargar el unico `model.safetensors` con `mlx-swift` para ejecutar el modelo en Apple Silicon sin dependencias de servidor, aprovechando el formato affine nativo de MLX.
- Aplicaciones moviles de descripcion de imagenes: al ser un modelo image-text-to-text de 4,8 mil millones de parametros cuantizado a 4 bits y 2,3 GB, cabe en dispositivos Apple modernos para tareas de captioning y VQA ligera.
- Asistentes conversacionales embebidos: el pipeline `conversational` y el atado de `lm_head` a `embed_tokens` reducen el peso en disco, adecuado para chatbots locales en apps de escritorio.
- Prototipado rapido en entornos Apple: usar MLX para validar flujos multimodales antes de desplegar en servidor con otras herramientas.
- Reproducibilidad bit-exacta: al ser un repack bit-exacto de la version de mlx-community, sirve para comparar resultados frente a la conversion de referencia en pipelines de evaluacion.
- Distribucion de modelos ligeros: el unico safetensors de 2,3 GB simplifica el empaquetado en aplicaciones que requieren descarga de un solo archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repo pesa 2,3 GB en safetensors a 4 bits; se requiere al menos esa cantidad de memoria mas overhead de activaciones y KV cache.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) por el uso de MLX; no se documenta soporte para CUDA en esta conversion.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente (orientado a movil por el sufijo `mobile` del modelo base).
- Opciones de despliegue: `mlx-swift` (objetivo declarado), MLX en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| oxalis-ink/gemma-4-e2b-qat-mobile-mlx | 4.797.113.635 | no disponible | Apache 2.0 | safetensors MLX affine | Repack bit-exacto para mlx-swift |
| mlx-community/gemma-4-E2B-it-qat-mobile | no disponible | no disponible | Apache 2.0 (heredada) | MLX | Conversion de referencia de la que deriva |
| google/gemma-4-E2B-it-qat-mobile-transformers | no disponible | no disponible | Apache 2.0 | transformers | Modelo base original de Google |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar de Gemma 4, pueden persistir sesgos del modelo base.
- Riesgo de alucinacion: inherente a modelos generativos; no se cuantifica en la model card.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia de Gemma 4 enlazada por el autor.
- Caveat de produccion: la conversion elimina la torre de audio y las proyecciones KV compartidas, por lo que no reproduce todas las capacidades del modelo base; esta orientada a carga on-device con mlx-swift, no a servidores CUDA.
- Popularidad muy baja (13 descargas, 0 likes) y creado en 2026-12-11: poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/oxalis-ink/gemma-4-e2b-qat-mobile-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Conversion de referencia MLX: https://huggingface.co/mlx-community/gemma-4-E2B-it-qat-mobile
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
