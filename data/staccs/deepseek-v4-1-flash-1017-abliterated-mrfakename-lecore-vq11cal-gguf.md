# staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF

## Resumen

Esta ficha describe una cuantización GGUF del modelo `mrfakename/DeepSeek-V4.1-Flash-1017-abliterated`, publicada por el usuario staccs bajo la etiqueta "open bake". Se trata de una versión "abliterated" (con los mecanismos de rechazo atenuados quirúrgicamente) del modelo DeepSeek-V4.1-Flash, un transformer de tipo mezcla de expertos (MoE) con 106.804.403.562 parámetros totales según los safetensors del modelo base. La cuantización emplea un esquema propio denominado "lecore-vq11cal" (vector quantization calibrada), que comprime los pesos a 96,32 GiB en un único fichero GGUF de 103,43 GB.

El interés de esta publicación es doble. Por un lado, ofrece una ruta de despliegue para un modelo de más de 100.000 millones de parámetros en hardware de consumo de gama alta con memoria unificada (el autor cita una Radeon 8060S con 128 GB). Por otro, documenta métricas de fidelidad frente al modelo fuente sin cuantizar (perplejidad, divergencia KL, acuerdo top-1), lo que permite evaluar la pérdida introducida por la cuantización con datos concretos en lugar de estimaciones.

Conviene subrayar que el repositorio no funciona con llama.cpp estándar: requiere el servidor propietario `ds4-server` del proyecto ds4-winhip y unos shards Engram adicionales de aproximadamente 203 GB. El estado declarado es "open bake", es decir, el autor no garantiza que el circuito de inferencia esté validado en los pesos de este commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según tags del modelo base |
| Parametros totales | 106.804.403.562 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado a 2k y 16k en la model card) |
| Tipos de cuantizacion | lecore-vq11cal (vector quantization calibrada); única variante publicada |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero único de 103,43 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek, según los tags del repositorio (`moe`, `deepseek`). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La variante "abliterated" fue producida por mrfakename aplicando técnicas de ablación de direcciones de rechazo sobre el modelo original; el proceso concreto de ablación no se documenta en esta ficha.

La innovación técnica destacable de esta publicación es el esquema de cuantización lecore-vq11cal, una vector quantization calibrada que el autor compara con una versión anterior no calibrada (lecore-vq10sh12). Según las métricas publicadas, la calibración reduce la perplejidad de 3,615 a 2,799 a contexto de 2k, mejora la KL media frente al profesor de 0,797 a 0,600 y eleva el acuerdo top-1 del 74,5 % al 80,3 %. El repositorio incluye además un fichero `model-qwencoin-circuits.safetensors` que, según el autor, ningún manifiesto cubre, y el estado "pending bake" indica que el circuito no está validado en los pesos de este commit.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (thinking) activable o desactivable; el autor recomienda desactivarlo para uso con agentes.
- Razonamiento multi-paso y uso en bucles de herramientas, con muestreo recomendado de temperatura 0,6, top_p 0,95 y min_p 0,05.
- Compatibilidad con API OpenAI (`endpoints_compatible`), lo que permite integrarlo en frameworks de agentes que hablen ese protocolo (el autor documenta configuración para Hermes Agent).
- Soporte de tool calling y function calling a través de la API compatible, con parsing de tokens especiales `<｜...｜>` configurable mediante la variable `DS4_PARSE_ALL_SPECIALS`.
- Capacidades multilingües limitadas: el repositorio declara únicamente inglés.
- Sin soporte declarado de visión ni audio en la información disponible.
- Modo "uncensored" derivado de la ablación, que reduce los rechazos del modelo original.

## Casos de uso

- Agentes autónomos locales: el modelo puede ejecutar bucles de razonamiento y llamadas a herramientas contra una API OpenAI local en `http://127.0.0.1:8008/v1`, adecuado para entornos sin conectividad o con requisitos de privacidad, siempre que se desactive el modo thinking y se fije un límite de tokens de salida (el autor advierte de bucles de repetición sin él).
- Investigación sobre alineación y ablación: al ser una variante abliterated con métricas de fidelidad publicadas, sirve para estudiar el efecto de la eliminación de direcciones de rechazo sobre el comportamiento generativo y compararlo con el modelo fuente.
- Evaluación de esquemas de cuantización: las tablas de perplejidad, KL y acuerdo top-1 a 2k y 16k permiten usar este checkpoint como referencia para comparar técnicas de compresión (vector quantization frente a fp8 o esquemas no calibrados).
- Procesamiento por lotes de texto en inglés en una estación de trabajo con 128 GB de memoria unificada: el modelo cabe en una Radeon 8060S según el autor, lo que habilita tareas de generación y resumen sin GPU de datacenter.
- Reproducción de experimentos de inferencia en Windows con HIP nativo: el script `run_ds41.ps1` y las variables de entorno documentadas permiten replicar la pila de servicio en hardware Radeon.
- Desarrollo y depuración de servidores de inferencia: la variable `DS4_DUMP_REQUESTS` escribe cada cuerpo de petición a disco para su reproducción, útil para construir suites de pruebas de agentes.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente al modelo fuente sin cuantizar (WikiText-2, conjunto de test), según la model card:

| Métrica | Contexto 2k | Contexto 16k |
|---|---:|---:|
| Perplejidad | 2,799 | 2,917 |
| KL media vs fuente | 0,600 | 0,597 |
| KL mediana vs fuente | 0,044 | 0,091 |
| Acuerdo top-1 con la fuente | 80,3 % | 78,5 % |
| Masa basura en ids reservados (media) | 1,77e-07 | 2,51e-07 |
| Masa basura en ids reservados (máx.) | 7,12e-05 | 9,56e-05 |
| Masa de escape fuera del top-50 de la fuente | 0,0345 | 0,0323 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,682 | 0,622 |

Comparación con la cuantización anterior no calibrada (lecore-vq10sh12, a 2k): perplejidad 3,615, KL media 0,797, KL mediana 0,195, acuerdo top-1 74,5 %.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 96,95 GiB en total para la cuantización lecore-vq11cal; los pesos ocupan 96,32 GiB.
- No cabe en GPU de 24 GB ni de 36 GB según la tabla del autor; sí en 128 GB de memoria unificada (citado: Radeon 8060S, gfx1151).
- GPU recomendadas: el autor solo documenta la Radeon 8060S con HIP SDK 7.2; no hay datos para A100, H100 o RTX 4090 en la información disponible.
- Despliegue: exclusivamente mediante `ds4-server` del proyecto staccs/ds4-winhip; explícitamente no funciona con llama.cpp estándar. Los loaders para ROCm, MLX y MPS (TensorFold) están en pull requests abiertos y, según el autor, ningún token se ha generado todavía desde esos checkpoints.
- Requiere además unos 203 GB de shards Engram adicionales en disco.
- Tiempo de carga: aproximadamente 6 minutos hasta la primera respuesta, incluidos unos 110 segundos de warm-up de kernels y grafos en la primera petición.
- Velocidad medida en el build vq10sh12 sobre Radeon 8060S: prefill de 135-190 tok/s y decodificación de 14-17 tok/s.
- Servicio de una petición a la vez; las siguientes se encolan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (lecore-vq11cal) | 106.804 M | no disponible | lecore-vq11cal, 96,95 GiB | MIT | GGUF, solo ds4-server |
| mrfakename/DeepSeek-V4.1-Flash-1017-abliterated (fuente) | 106.804 M | no disponible | sin cuantizar (fp8 en la evaluación) | no disponible | safetensors |
| staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF | 106.804 M | no disponible | lecore-vq10sh12, no calibrada | MIT | GGUF, solo ds4-server |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado "open bake": el autor declara que el circuito no está probado en los pesos de este commit y que el repositorio no lleva el nombre del circuito validado; no debe tratarse como un artefacto de producción estable.
- Dependencia de software propietario: solo funciona con `ds4-server`; no es compatible con llama.cpp estándar ni con los runtimes convencionales, lo que limita la portabilidad y el soporte.
- Requiere aproximadamente 203 GB adicionales de shards Engram, lo que eleva mucho el espacio en disco más allá del fichero GGUF.
- Riesgo de repetición y "word salad": el autor documenta que sin límite de tokens de salida un bucle de repetición puede consumir todo el contexto (observado: 19.500 tokens en 22 minutos) y que temperatura 1,0 sin truncado produce texto incoherente en prompts de 14k o más.
- Masa de escape fuera del top-50 de la fuente del 3,45 % (2k) y 3,23 % (16k), y Jaccard del conjunto top-p 0,95 de 0,682 y 0,622: la distribución del estudiante diverge de la del profesor en la cola, lo que puede afectar a tareas sensibles al muestreo.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado.
- La ablación reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido dañino o inapropiado; requiere filtros externos si se despliega de cara al público.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia MIT, que permite uso comercial, pero la licencia del modelo base no se detalla en la información proporcionada.
- El fichero `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto, según el autor, lo que añade incertidumbre sobre qué parte de los pesos está realmente validada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- Cuantización anterior no calibrada: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Servidor de inferencia: https://huggingface.co/staccs/ds4-winhip
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
