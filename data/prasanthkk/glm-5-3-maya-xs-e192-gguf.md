# PrasanthKK/GLM-5.3-Maya-XS-E192-GGUF

## Resumen

GLM-5.3 Maya-XS E192 es una release experimental de compresión de modelos publicada por el usuario PrasanthKK en Hugging Face. Se trata de dos derivados GGUF del modelo Maya-XS, una cuantización de precisión mixta del GLM-5.3 de Z.AI, en los que se ha reducido el número de expertos enrutados por bloque de 256 a 192 mediante la recuperación exacta de la máscara de selección de expertos publicada por Scantist. El resultado son ficheros de aproximadamente 130-132 GB que conservan la mayor parte de la capacidad del modelo original con un ahorro de en torno al 22-24 % en bytes.

La relevancia de esta release es metodológica: documenta de forma detallada cómo se recuperó una selección de expertos derivada de NAS (neural architecture search) a partir de los routers y sesgos de corrección de otro GGUF, cómo se verificó de forma independiente contra una segunda release (AutoTrust) y cómo se copiaron los bytes codificados de cada experto sin reentrenamiento ni refusión. Incluye una variante que conserva el bloque de predicción multi-token (MTP) para decodificación especulativa y otra que lo elimina.

El modelo subyacente es un transformer con mezcla de expertos de 562.687.789.632 parámetros totales, con tres bloques densos seguidos de 75 bloques MoE y un bloque draft. La licencia es la glm-5.3-license del modelo original. La release es explícitamente educativa y experimental, y sus propias comprobaciones se limitan a integridad de ficheros y arranque básico en llama.cpp, sin evaluación comparativa de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 3 bloques densos + 75 bloques MoE + bloque draft MTP |
| Parametros totales | 562.687.789.632 |
| Parametros activos | 8 expertos enrutados activos por token sobre 192 retenidos (original: 8 sobre 256) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta heredada de Maya-XS: IQ1_S en la mayoría de matrices enrutadas, IQ1_M e IQ2_XXS en algunas, mayor precisión en atención y componentes sensibles, routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3-license (license: other) |
| Formato de pesos | GGUF, layout `glm-dsa`, fichero único |

Variantes publicadas:

| Fichero | Expertos enrutados / activos | Bloques | Bytes | Tamano | Ahorro vs Maya-XS |
|---|---:|---:|---:|---:|---:|
| Maya-XS original (4 shards) | 256 / 8 | 79 (incl. MTP) | 169.990.267.456 | 169,990 GB | — |
| Maya-XS Scantist E192 noMTP | 192 / 8 | 78 | 129.822.039.712 | 129,822 GB | 23,63 % |
| Maya-XS Scantist E192 MTP | 192 / 8 | 79 (incl. MTP) | 131.977.270.368 | 131,977 GB | 22,36 % |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con tres bloques densos iniciales, 75 bloques con mezcla de expertos y un bloque 78 de predicción multi-token (MTP) empleado para decodificación especulativa. Cada bloque MoE retiene 192 expertos enrutados de los 256 originales, con 8 activos por token. Los componentes no enrutados (embeddings, cabeza de salida, capas densas, atención, indexer y expertos compartidos) se copian íntegros desde Maya-XS.

No hay entrenamiento ni ajuste fino en esta release. El proceso consiste en recuperar la máscara de selección de expertos de Scantist leyendo las filas F32 de los routers y los sesgos de corrección F32 de sus seis shards en la revisión `be75018`, construir una huella que combina los bytes de cada fila de router con el sesgo correspondiente y exigir que cada una de las 192 filas coincida con un experto único de Maya en su propia capa, respetando el orden original. Los 64 expertos eliminados por capa son el complemento dentro de los IDs 0-255. La comprobación cruzada contra AutoTrust (GGUF para DGX Spark) recuperó exactamente la misma selección en los 75 bloques MoE principales: 14.400 pares capa-experto retenidos y 4.800 eliminados en la intersección, sin retenidos exclusivos de ninguna de las dos releases.

Para el bloque MTP, que no tiene selección en Scantist, se aplicó una heurística basada en pesos: ordenar las filas originales del router por norma L2 y los sesgos de corrección en orden descendente, sumar ambos rangos con igual peso, desempatar por ID original y copiar los 192 expertos seleccionados en orden original. El writer verifica metadatos, tipos de cuantización y dimensiones, y compara bytes muestreados entre origen y destino para todos los tensores retenidos. Los tiempos de construcción registrados son 92,7 s para noMTP y 53,6 s para MTP en la máquina de pruebas.

## Capacidades

- Generación de texto conversacional: los dos ficheros superan una prueba de saludo directo devolviendo "Hi there! How can I help you today?" y la secuencia de fin.
- Razonamiento y generación de código: heredados del GLM-5.3 subyacente, aunque no se han medido en esta release.
- Decodificación especulativa: la variante MTP conserva el bloque draft y produjo logits finitos en un forward MTP de un token en CPU con estado oculto sintético.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no documentado en esta release.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta release.
- Capacidades especiales (visión, audio, modo thinking): no documentadas en esta release.

## Casos de uso

- Investigación en compresión de modelos: la release sirve como referencia reproducible de cómo recuperar una máscara de expertos derivada de NAS a partir de routers y sesgos F32, y de cómo verificar la selección contra una segunda implementación independiente.
- Estudio de pruning de expertos en MoE: permite comparar el comportamiento de un modelo con 192 expertos por bloque frente al original de 256 sin reentrenar, aislando el efecto de la selección de expertos.
- Evaluación de decodificación especulativa con MTP: la variante MTP permite medir la tasa de aceptación del draft y el speedup en entornos con suficiente memoria, algo que la model card deja explícitamente sin medir.
- Despliegue en estaciones de trabajo con memoria unificada grande: los ficheros de ~130 GB caben en máquinas como la Mac Studio M3 Ultra de 256 GB usada en las pruebas, con llama.cpp como runtime.
- Reproducción de pipelines de construcción de GGUF: el proyecto documenta tooling de lectura de shards, slicing de bytes por experto, reescritura de metadatos y verificación por checksums, reutilizable para otras releases.
- Auditoría de linaje de modelos: la comparación Scantist frente a AutoTrust con intersección exacta de 14.400 pares retenidos permite auditar la consistencia de selecciones SLIM-E192 publicadas por terceros.
- Pruebas de integridad y arranque en CI: los smoke tests documentados (carga, greeting, token de fin, forward MTP) sirven como base para validaciones automatizadas de releases GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las comprobaciones locales cubren integridad de ficheros y comportamiento básico en runtime, y que no miden calidad comparativa, tasa de aceptación del draft MTP, throughput sostenido, compatibilidad con Metal, comportamiento en contexto largo ni seguridad. Las puntuaciones publicadas por Scantist pertenecen a su propio GGUF y no se trasladan a esta release.

## Requisitos de hardware

- VRAM o memoria unificada estimada: en torno a 130 GB para los pesos en el caso de noMTP y en torno a 132 GB para MTP, más overhead de contexto y caché KV.
- Memoria del sistema: la máquina de pruebas fue una Mac Studio M3 Ultra con 256 GB de memoria unificada, suficiente para cargar ambos ficheros en CPU.
- GPU recomendadas: no documentadas en la información proporcionada. Por tamaño, un solo acelerador de 80 GB no basta para los pesos completos; se requeriría offload a memoria del sistema o configuraciones multi-GPU de gran capacidad.
- Cabe en GPU de consumo: no, el tamaño de los ficheros (~130 GB) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: llama.cpp (versión 0.7.0, build 11669, commit `620d2225c`) es el runtime verificado en las pruebas. Otros runtimes compatibles con GGUF no se han validado en esta release.
- Latencia y throughput: no disponibles. No se han medido tiempos de generación ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Expertos enrutados | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| GLM-5.3 Maya-XS E192 (esta release) | 562.687.789.632 | 192 / 8 activos | no disponible | glm-5.3-license | GGUF | Release experimental, sin benchmarks propios |
| Maya-XS original | no disponible | 256 / 8 activos | no disponible | glm-5.3-license | GGUF, 4 shards | 169,99 GB, referencia de comparación |
| Scantist GLM-5.3-SLIM-GGUF | no disponible | 192 / 8 activos (SLIM-E192) | no disponible | no disponible | GGUF | Origen de la máscara de selección; benchmarks publicados por su autor |
| AutoTrust GLM-5.3-GGUF-DGX-Spark | no disponible | 192 / 8 activos (SLIM-E192) | no disponible | no disponible | GGUF | Misma selección verificada; orientado a DGX Spark |

## Limitaciones y advertencias

- Release explícitamente educativa y experimental: no está pensada para producción sin una evaluación de calidad previa.
- No se han medido calidad comparativa, tasa de aceptación del draft MTP, throughput sostenido, compatibilidad con Metal, comportamiento en contexto largo ni seguridad.
- La selección de expertos del bloque MTP es una heurística basada en pesos (norma L2 del router y rango del sesgo de corrección), no una selección derivada de NAS como la de los bloques principales.
- El modelo hereda los sesgos y el riesgo de alucinación del GLM-5.3 subyacente, no evaluados en esta release.
- La cuantización de precisión mixta (IQ1_S, IQ1_M, IQ2_XXS en matrices enrutadas) implica pérdida de precisión respecto al modelo original; no se ha cuantificado su impacto.
- Idiomas soportados no documentados.
- Licencia glm-5.3-license: es necesario revisar los términos del fichero LICENSE del modelo original antes de cualquier uso comercial.
- El tamaño de los ficheros (~130 GB) limita el despliegue a entornos con memoria unificada o del sistema muy grande; no cabe en GPU de consumo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrasanthKK/GLM-5.3-Maya-XS-E192-GGUF
- Modelo base (Maya-XS GGUF): https://huggingface.co/peasantsmith/GLM-5.3-Maya-GGUF
- Modelo original (Z.AI GLM-5.3): https://huggingface.co/zai-org/GLM-5.3
- Origen de la selección de expertos (Scantist GLM-5.3-SLIM-GGUF): https://huggingface.co/Scantist/GLM-5.3-SLIM-GGUF#how-it-was-made
- Comparación independiente (AutoTrust GLM-5.3-GGUF-DGX-Spark): https://huggingface.co/autotrust/GLM-5.3-GGUF-DGX-Spark
- Inventario de tensores: evidence/inventory.json (en el repositorio del modelo)
- Checksums de ficheros: SHA256SUMS (en el repositorio del modelo)
- Mapa de IDs de expertos Scantist: evidence/scantist-maya-ids.json
- Mapa de IDs de expertos AutoTrust: evidence/autotrust-maya-ids.json
- Solapamiento por capa Scantist-AutoTrust: evidence/scantist-autotrust-overlap.json
- Selección MTP del bloque 78: evidence/maya-mtp-layer-78.json
- Registro de smoke tests: evidence/smoke-tests.md
- Papers referenciados en los tags: arXiv:2510.13999, arXiv:2609.30465, arXiv:2609.18916, arXiv:2603.18492, arXiv:2406.11235
