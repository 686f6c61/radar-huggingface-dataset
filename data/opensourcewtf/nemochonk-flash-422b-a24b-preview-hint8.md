# OpensourceWTF/NemoChonk-Flash-422B-A24B-Preview-HINT8

## Resumen

NemoChonk-Flash-422B-A24B-Preview-HINT8 es un pack cuantizado del modelo mixto de expertos Mistral 5 Flash Preview (repositorio `mistralai/NemoChonk-Flash-422B-A24B-Preview`), publicado por el usuario OpensourceWTF el 21 de diciembre de 2026. Se trata de una compilación experimental, en estado de vista previa, que convierte 413 tensores de peso de las capas lineales del tronco de texto al formato propietario HINT8 (int8 con rotación de Hadamard), cuantización cuyos códigos de 8 bits se han elegido mediante GPTQ. El modelo base es un MoE de 422,1B parámetros totales y 24,1B activos.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantización agresiva de un modelo frontier open-weight; por otro, sirve como advertencia de uso, ya que ningún runtime publicado puede ejecutar todavía el pack. El plugin `nemochonk` para CommunityServe (mlx-serve en Apple silicon) existe en desarrollo y solo alcanza a calcular la divergencia KL, sin generar texto ni servir peticiones. Los pesos del pack ocupan 243,8 GB en la rama `hint8-gptq`, frente a los 258,3 GB del modelo original, y se distribuyen bajo la licencia Mistral 5 Ecosystem Open-Weight License.

Además, el pack está orientado únicamente a texto: el codificador de visión y la capa de predicción multi-token (MTP) del modelo base se conservan sin cambios en el repositorio, pero ni el plugin los usa ni la evaluación de KLD los prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en transformer; tronco de texto mecanicamente cuantizado a HINT8, expertos enrutados en MXFP4 |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | no disponible en la informacion proporcionada (las ventanas de evaluacion alcanzan 8.192 tokens) |
| Tipos de cuantizacion | HINT8 (Hadamard int8, pesos y activaciones int8) con redondeo GPTQ en el tronco de texto; MXFP4 (4 bits) en los expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | HINT8 propio empaquetado en la rama `hint8-gptq`; no compatible con el formato de checkpoint de AutoGPTQ ni de transformers |
| Modelo base | `mistralai/NemoChonk-Flash-422B-A24B-Preview` |
| Tamano del repositorio | 243,8 GB (10^9 bytes) en la rama `hint8-gptq`; la rama `main` solo contiene la model card y la licencia |
| Tokens MTP / vision | Codificador de vision y capa MTP conservados sin cambios, pero no usados por el plugin ni evaluados |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 422,1B parámetros totales de los que 24,1B se activan por token, con una proporción de activación de aproximadamente el 5,7 %. El pack cuantizado no reentrena ni ajusta el modelo: sustituye los pesos de 413 tensores de capas lineales del tronco de texto (todo el modelo de lenguaje salvo los expertos enrutados) por representaciones HINT8 generadas con GPTQ, mientras que los expertos enrutados se copian byte a byte en su formato MXFP4 original. La decisión técnica es coherente con el presupuesto de tamaño: los expertos dominan el peso del modelo y cuantizarlos a 8 bits inflaría el repositorio por encima de los 258,3 GB del original.

La innovación principal es el formato HINT8 (Hadamard int8), con una rotación Hadamard seguida de cuantización entera de 8 bits, especificado en el repositorio GitHub TurboNAX del mismo autor junto con los kernels int8 para GPUs de la familia Apple M5 y la función `round_tensor` que produjo el redondeo GPTQ. Según la model card, frente a un pack de control con redondeo al más cercano en el mismo formato, GPTQ reduce la KLD entre un 11,1 % y un 11,4 % en cada texto de prueba. No se documentan datos de entrenamiento, número de tokens vistos ni proceso de RLHF o DPO para el modelo base en la información disponible.

## Capacidades

- **Generación de texto**: el pack está concebido exclusivamente para texto. El codificador de visión y la capa MTP permanecen en el repositorio sin modificar pero no se ejercitan en la evaluación.
- **Razonamiento y matemáticas**: el modelo base es un MoE de 24,1B parámetros activos de escala frontier; no obstante, en la presente información no se publican resultados que lo avalen para el pack cuantizado.
- **Generación de código**: la metodología de evaluación de KLD emplea CPython como texto de prueba, lo que indica que el autor considera relevante medir la degradación en código, pero no equivale a una evaluación funcional de generación de código.
- **Tool calling / function calling**: no disponible en la información proporcionada.
- **Agentes y razonamiento multi-paso**: no disponible en la información proporcionada.
- **Capacidades multilingües**: no disponible; no se documenta la lista de idiomas.
- **Vision / audio**: el modelo base incorpora codificador de visión, pero el pack se anuncia como solo texto y el plugin no lo usa.
- **Inferencia real**: ninguna. El runtime no ha sido publicado, por lo que las capacidades no son ejercitables actualmente.

## Casos de uso

- **Evaluación de técnicas de cuantización**: el pack sirve como referencia reproducible para investigadores que quieran medir el impacto de HINT8 más GPTQ frente a MXFP4 sobre un MoE de 422B. Los textos de prueba (Wikitext-2 y CPython) y la metodología KLD están documentados en la rama `hint8-gptq`.
- **Desarrollo de runtimes para formatos int8 no estándar**: el repositorio está explícitamente orientado a que terceros implementen el formato HINT8 y su layout de tensores en servidores de inferencia (vLLM, llama.cpp, mlx-serve o implementaciones propias). La especificación reside en turboNAX.
- **Análisis de ahorro de VRAM en MoE cuantizados**: estudiar la relación entre tamaño, calidad y formato de cuantización en un escenario real (243,8 GB frente a 258,3 GB, con KLD de 0,001596 sobre Wikitext-2 y CPython).
- **Investigación sobre kernels int8 para Apple silicon**: los kernels de TurboNAX y el plugin `nemochonk` para CommunityServe en mlx-serve están diseñados sobre GPU de la familia Apple M5, por lo que son un caso de estudio aplicado a ese hardware.
- **Auditoría de licencias open-weight**: el pack conserva literalmente la licencia del modelo base y permite analizar la aplicación de la cláusula de revenue de mil millones de USD en modelos derivados.
- **Advertencia: no es apto para producción**. Los casos anteriores son de investigación y evaluación; el propio autor declara que no existe runtime que lo ejecute y que no hay cifras de velocidad.

## Benchmarks y rendimiento

No hay benchmarks externos (MMLU, HumanEval, GSM8K) publicados para el pack. Los únicos datos son de calidad por divergencia KL, en nats, sobre el vocabulario completo, con P_ref = distribución del modelo original en f32 con expertos MXFP4:

| Rama o control | Tamano | KLD medio (test) | KLD medio (selección) | Estado |
|---|---:|---:|---:|---|
| `hint8-gptq` (HINT8 + GPTQ, 413 tensores del tronco) | 243,8 GB | 0,001596 | 0,001450 | Vista previa |
| Release BF16 (solo error de aritmética BF16) | 258,3 GB | 0,001173 | 0,001128 | Referencia de control |

Detalles metodológicos: los textos de test son Wikitext-2 (35 ventanas de 8.192 tokens) y CPython (34 ventanas); los textos de selección son RedPajama (36 ventanas) y CPython (34 ventanas); ninguna ventana contiene secuencias de calibración. El KLD del pack incluye tanto el error del formato HINT8 como el error de la aritmética BF16 del plugin. Frente a un pack de control con redondeo al más cercano, GPTQ reduce la KLD entre un 11,1 % y un 11,4 % por texto de prueba. No se publican cifras de velocidad, throughput ni latencia.

## Requisitos de hardware

- **Almacenamiento**: 243,8 GB de disco para la rama `hint8-gptq`; descargando con `hf download OpensourceWTF/NemoChonk-Flash-422B-A24B-Preview-HINT8 --revision hint8-gptq --local-dir <dir>` (sin `--revision` se obtiene `main`, que no contiene pesos).
- **VRAM estimada**: no disponible; el modelo original ocupa 258,3 GB en pesos. Con pesos int8/mxfp4 el requisito base de memoria es de aproximadamente su tamaño en disco más la memoria activa de 24,1B parámetros en caché KV y buffers; no se ofrecen medidas tasadas por el autor.
- **GPU recomendadas**: no disponible para este pack. El autor solo indica que el plugin y los kernels TurboNAX apuntan a GPU de la familia Apple M5. El hardware de referencia para ejecutar el modelo original no se detalla en la información proporcionada.
- **Consumer GPU**: el pack no cabe en GPU de consumo individuales. Sólo sería viable con agregaciones de memoria de gran capacidad o mediante las implementaciones que aún están por construir.
- **Opciones de despliegue**: transformers, vLLM y llama.cpp no implementan HINT8 y por tanto no pueden ejecutar el pack. La única vía documentada es el plugin `nemochonk` para CommunityServe/mlx-serve en Apple silicon, en desarrollo y no publicado, que solo calcula KLD y no sirve peticiones.
- **Latencia y throughput**: no disponibles. El autor afirma explícitamente que no tiene cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecutable hoy |
|---|---|---|---|---|---|
| Este pack (`HINT8`) | 422,1B (24,1B activos) | no disponible | HINT8 + MXFP4 | Mistral 5 Ecosystem Open-Weight | No: sin runtime publicado |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | 422,1B (24,1B activos) | no disponible | BF16 nativo | Mistral 5 Ecosystem Open-Weight | Sí, con runtime estándar |
| `Qwen3-235B-A22B` | 235B (22B activos) | 128K tokens | BF16, GGUF, FP8 | Apache 2.0 | Sí |
| `DeepSeek-V3` | 671B (37B activos) | 128K tokens | BF16, FP8 | MIT | Sí |

Los datos de contexto, formato y licencia de los dos modelos de comparación son de dominio público y aquí solo sirven de referencia de categoria, no de un cotejo directo de rendimiento: el repositorio no publica MMLU, HumanEval ni GSM8K, luego no es posible equiparar métricas de calidad. La diferencia clave de este pack frente a cualquier alternativa es que no existe runtime maduro que lo soporte, mientras los tres modelos con los que se compara se despliegan con transformers, vLLM o llama.cpp estándar.

## Limitaciones y advertencias

- **No es ejecutable actualmente**: no hay runtime publicado que genere texto ni sirva peticiones; el plugin `nemochonk` solo calcula KLD. No es apto para producción en ningún escenario.
- **Compatible solo con un plugin propietario**: transformers, vLLM y llama.cpp no implementan HINT8; el formato no es el de AutoGPTQ ni transformers, a pesar de usar GPTQ para elegir los códigos.
- **Pérdida de calidad medible**: el pack tiene una KLD de 0,001596 frente a 0,001173 del control BF16, lo que representa un incremento del orden del 36 % del error respecto a una aritmética BF16, y ello solo en texto de prueba de dominio limitado (Wikitext-2 y CPython).
- **Solo texto**: el codificador de visión y la capa MTP no se usan ni se evaluaron; el uso multimodal no está soportado.
- **Idiomas no documentados**: no se especifica el conjunto de idiomas, por lo que el comportamiento multilingüe no se puede verificar.
- **Sin evaluación funcional**: no hay benchmarks de razonamiento, matemáticas, código ni tool calling para el pack, ni para el modelo base en esta ficha.
- **Sesgos y alucinación**: no hay documentación de sesgos ni de las tasas de alucinación del modelo base ni del pack.
- **Licencia restrictiva**: la Mistral 5 Ecosystem Open-Weight License exige una licencia comercial separada con Mistral si el licenciatario o sus afiliados operan un negocio de Model as a Service, o si su facturación agregada supera 1.000 millones de USD en 12 meses consecutivos. La notificación de atribución obligatoria es "2026 - Mistral" y el archivo `LICENSE` debe acompañar a cualquier copia.
- **Repositorio sin tracción**: 8 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin usuarios que lo validen en uso real.
- **Descarga errónea posible**: sin `--revision hint8-gptq` el CLI descarga `main`, que no contiene el pack.

## Enlaces

- Repositorio del pack: https://huggingface.co/OpensourceWTF/NemoChonk-Flash-422B-A24B-Preview-HINT8
- Rama con la model card detallada y la tabla completa de KLD: https://huggingface.co/OpensourceWTF/NemoChonk-Flash-422B-A24B-Preview-HINT8/tree/hint8-gptq
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- TurboNAX (kernels int8 para Apple M5 y especificación HINT8): https://github.com/davidtai/turbonax
