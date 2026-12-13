# patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-U312-GGUF es una cuantización GGUF del modelo DeepSeek-V4.1-Flash-1017, publicada por el desarrollador independiente patrickbdevaney. No se trata de una conversión estándar: el autor ha aplicado una poda selectiva de expertos (expert pruning, técnica REAP) que conserva 312 de los 384 expertos enrutados por capa del modelo base, reduciendo el peso a aproximadamente 1,77 bits por peso mediante una mezcla de cuantizaciones IQ1_M, MXFP4, IQ2_XXS, IQ2_XS y Q3_K. El resultado ocupa unos 105 GB en seis shards.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño (el checkpoint base tiene del orden de 450.000 millones de parámetros) en hardware con memoria unificada limitada, en concreto una NVIDIA Jetson AGX Thor de 128 GB. Para ello el autor mantiene un fork propio de llama.cpp que añade soporte para tensores de expertos por pool, NVFP4 con escala por tensor y un almacén de filas Engram, características que el llama.cpp upstream no puede cargar.

Es relevante ahora porque demuestra una ruta viable para desplegar modelos MoE de escala frontier en dispositivos de borde con memoria unificada, incluyendo entrada de imagen mediante un proyector de visión separado. La licencia es MIT, lo que facilita su uso comercial, aunque las dependencias técnicas (fork específico de llama.cpp, ficheros Engram construidos localmente) condicionan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con enrutado por capa, componentes Engram y torre de visión separada |
| Parametros totales | 449.944.496.952 (checkpoint base, safetensors) |
| Parametros activos | no disponible (el modelo base declara 384 expertos enrutados por capa; esta build conserva 312) |
| Longitud de contexto | 16.384 tokens (configuración de referencia en `thor/start.sh`) |
| Tipos de cuantizacion | IQ1_M (mayoría de expertos), MXFP4 (bit-exact), IQ2_XXS, IQ2_XS, Q3_K; NVFP4 con escala F32 por tensor en atención, indexer y experto compartido; BF16 en router, embeddings, salida, normas, compresor y Engram `wkv`; F32 en hyper-connections y sinks; media de 1,767 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards de máximo 20 GB, 104.842.865.344 bytes en total); proyector de visión `mmproj-...-bf16.gguf` separado (972.208.160 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 384 expertos enrutados por capa. Esta build aplica poda de expertos (REAP) conservando 312 de 384 por capa, y mantiene el camino denso a partir de un overlay GPTQ NVFP4. Los tensores se escribieron directamente desde el layout `thor-v1`, sin recuantizar desde otro GGUF. La cuantización combina slots IQ1_M para la mayoría de expertos enrutados, MXFP4 bit-exacto procedente de la fuente, IQ2_XXS, IQ2_XS y Q3_K, con un promedio de 1,767 bits por peso.

La arquitectura incluye componentes Engram: una matriz `wkv` en BF16 (decodificación exacta de la fuente FP8) y tablas Engram que no están incluidas en el GGUF y deben construirse localmente a partir de los shards 47 y 48 del checkpoint base sin podar (dos ficheros de unos 101 GB en NVMe). También incorpora hyper-connections y sinks en F32. La torre de visión va en un fichero `mmproj` separado (ViT y aligner del modelo base en BF16), y las capas DSpark/MTP (drafter de decodificación especulativa) se distribuyen como fichero opcional aparte. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen: el proyector de visión `mmproj-DeepSeek-V4.1-Flash-1017-bf16.gguf` superó una comprobación registrada de 12 de 12 preguntas de imagen respondidas exactamente sobre este GGUF.
- Razonamiento y respuesta a preguntas (capacidad heredada del modelo base, sin benchmarks publicados en esta ficha).
- Decodificación especulativa opcional mediante el drafter DSpark (`dspark-DeepSeek-V4.1-Flash-1017-Q8_0.gguf`, 7,98 GB), que ofrece una mejora de velocidad de 1,32× (mediana sobre 12 prompts).
- Soporte de plantillas de chat vía `--jinja` en llama-server.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en dispositivo de borde con memoria unificada: el modelo está dimensionado para ejecutarse en una Jetson AGX Thor de 128 GB con contexto de 16K, lo que permite llevar un MoE de gran escala a entornos sin GPU de centro de datos.
- Asistente multimodal local con entrada de imagen: cargando el `mmproj` junto al GGUF se pueden resolver consultas sobre imágenes en local, útil en escenarios de privacidad donde no se quiere enviar datos a la nube.
- Prototipado e investigación sobre poda de expertos: la build sirve como referencia reproducible de la técnica REAP aplicada a un MoE de ~450.000 millones de parámetros, con metodología y puertas de validación documentadas.
- Evaluación de cuantizaciones extremas (≈1,77 bpw): útil para estudiar el impacto de IQ1_M y NVFP4 en la calidad de salida frente al modelo sin podar.
- Servicio de chat local vía API compatible con endpoints: `llama-server` expone HTTP en `127.0.0.1:8080`, lo que permite integrarlo en aplicaciones internas con una interfaz compatible con OpenAI.
- Experimentación con decodificación especulativa: el drafter DSpark opcional permite medir el equilibrio entre velocidad y consumo de memoria (con visión y 16K de contexto deja solo 2,82 GiB libres, por debajo del límite de 3 GiB fijado por el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye únicamente métricas de validación internas: 12 de 12 preguntas de imagen respondidas exactamente con el proyector de visión, y una mejora de 1,32× en velocidad (mediana sobre 12 prompts) al usar el drafter DSpark. Cuatro mejoras candidatas (recuantización GPTQ de expertos IQ1_M, entrenamiento de ganancias de norma, detector de bucles con redibujo y un intercambio de 3 expertos) no superaron sus puertas pre-registradas.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF ocupa 104,8 GB; con el proyector de visión y 16K de contexto el sistema deja 2,82 GiB libres en una Jetson AGX Thor de 128 GB. El drafter DSpark añade 7,98 GB adicionales.
- GPU recomendadas: NVIDIA Jetson AGX Thor (128 GB), plataforma en la que se midieron todas las cifras de la model card.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) por el tamaño del checkpoint; requiere memoria unificada o agregada de al menos ~110 GB.
- Almacenamiento adicional: los ficheros de filas Engram requieren 2 × ~101 GB en NVMe, construidos a partir de los shards 47 y 48 del checkpoint base sin podar.
- Opciones de despliegue: exclusivamente el fork `patrickbdevaney/llama.cpp`, rama `deepseek-v4.1-reap-thor`, commit `9d19db67f` o posterior (compilación CUDA sm_110). El llama.cpp upstream no puede cargar el modelo. Script de arranque: `thor/start.sh`, que ejecuta `llama-server -m <primer shard> -ngl 999 -c 16384 -np 1 --jinja --mmproj <mmproj>` con `LLAMA_ENGRAM_ROWFILE_DIR` configurado.
- Latencia y throughput: no disponibles más allá de la mejora relativa de 1,32× con el drafter DSpark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-U312 (esta ficha) | ~450.000 M en base; 312/384 expertos por capa | 16.384 tokens (config. de referencia) | GGUF mixta ≈1,77 bpw | MIT | Hugging Face, fork propio de llama.cpp |
| DeepSeek-V4.1-Flash-1017-REAP192-GGUF | mismo base, 192 expertos por capa (según nombre del repo) | no disponible | GGUF | MIT | Hugging Face (mismo autor) |
| DeepSeek-V4.1-Flash-1017-U312-Thor | mismo base, 312 expertos por capa | no disponible | formato Thor (no GGUF) | MIT | Hugging Face (mismo autor) |

Otras alternativas de la misma categoría (MoE de gran escala en formato GGUF) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp; versiones anteriores del commit `9d19db67f` en esa rama tienen un bug CUDA en el MoE enrutado que produce salidas incorrectas.
- Los ficheros de filas Engram no están incluidos en el GGUF y deben construirse manualmente (2 × ~101 GB en NVMe), lo que añade complejidad y espacio de almacenamiento considerable.
- La cuantización a ≈1,77 bpw (IQ1_M mayoritario) implica una pérdida de calidad no cuantificada con benchmarks públicos; el autor documenta que la recuantización GPTQ de expertos IQ1_M redujo la concordancia top-1 en 0,025, por encima del umbral permitido de 0,005.
- El detector de bucles probado solo redujo los bucles de 136 a 118, sin alcanzar la mejora de la mitad exigida, lo que sugiere que el modelo puede entrar en bucles de generación en algunos casos.
- Con visión y contexto de 16K, el uso de memoria deja solo 2,82 GiB libres, por debajo del límite de 3 GiB fijado por el autor; el drafter DSpark no se recomienda por defecto en esa configuración.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- No hay información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad en la información proporcionada.
- Aunque la licencia es MIT, el uso comercial está condicionado por la dependencia del fork de llama.cpp y de los ficheros Engram construidos localmente.
- El modelo base tiene del orden de 450.000 millones de parámetros; el despliegue en producción requiere hardware con memoria unificada de al menos ~110 GB y almacenamiento NVMe adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build Thor (mismos pesos): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Repositorio REAP192-GGUF (drafter DSpark): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Documentación del fork (thor/README.md): https://github.com/patrickbdevaney/llama.cpp/blob/deepseek-v4.1-reap-thor/thor/README.md
- Metodología: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/METHODOLOGY.md
