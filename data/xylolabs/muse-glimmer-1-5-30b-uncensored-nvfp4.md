# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una exportación cuantizada en formato NVIDIA NVFP4 (FP4) del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs. El checkpoint base es un transformer causal denso de aproximadamente 29.600 millones de parámetros (incluyendo el codificador de visión) orientado a flujos de trabajo agénticos, generación de código y despliegue local eficiente, con soporte nativo de entradas de imagen y vídeo.

La variante de Xylolabs aplica una eliminación de mecanismos de rechazo (abliteration) sobre el modelo original y exporta los pesos a NVFP4 con ModelOpt: las capas MLP de texto usan W4A4 NVFP4 y las capas de atención y salida usan W4A16 NVFP4, mientras que el embedding y el codificador de visión se mantienen en BF16. El resultado ocupa 21,45 GB, frente a los pesos completos en BF16, y está pensado para servirse con vLLM en hardware NVIDIA con soporte FP4.

Su relevancia radica en combinar una ventana de contexto anunciada de más de 1 millón de tokens, capacidades multimodales y un tamaño de 30B en un único fichero cuantizado de ~21,5 GB, lo que permite ejecutarlo en una sola GPU de gama alta o en un NVIDIA DGX Spark. La licencia Apache 2.0 y la ausencia de rechazos en las pruebas de seguridad publicadas lo hacen relevante para desarrolladores que necesitan un modelo sin restricciones de política de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (percepción multimodal); patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante 2048, gated attention |
| Parametros totales | ~29,6B (incluye el codificador de visión); dimensión oculta 6656; 52 capas; 32 cabezas Q / 2 cabezas KV (GQA 16:1) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1M de tokens anunciados por el autor del modelo base; el ejemplo de despliegue en vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (FP4) con ModelOpt: W4A4 NVFP4 en MLP de texto, W4A16 NVFP4 en atención y salida, BF16 en embedding y codificador de visión; block size 16; también se menciona "8-bit" en las etiquetas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 / ModelOpt), librería transformers; tamaño del repositorio 21,5 GB |

## Arquitectura y entrenamiento

El modelo base, Muse Glimmer 1.5 de Meta Superintelligence Labs (diciembre de 2026), es un transformer causal denso con un codificador de percepción dedicado que acepta entradas de imagen y vídeo. Consta de 52 capas con dimensión oculta 6656, atención de proporción GQA 16:1 (32 cabezas de consulta y 2 de clave/valor), una ventana deslizante de 2048 tokens y un patrón de atención que alterna tres capas locales por cada capa global. El autor declara entrenamiento con contexto extendido para habilitar ventanas de más de 1M de tokens, además de destilación consciente de cuantización y decodificación especulativa para acelerar la inferencia local.

Sobre el checkpoint BF16 de Meta, Xylolabs aplicó ablitation para eliminar mecanismos de rechazo. Según la model card, la versión sin censura no rechazó ninguna de las 200 indicaciones de HarmBench, 0 de 26 en modo de razonamiento (etiquetas think), 0 de 50 de XSTest y 0 de 200 de Alpaca, con una divergencia KL media de 0,0592 respecto al modelo original. La cuantización NVFP4 se realizó con ModelOpt: las capas MLP de texto en W4A4 y atención/salida en W4A16, dejando en BF16 el embedding y el codificador de visión porque vLLM no puede cargarlos en el diseño de 4 y 8 bits del fichero NVFP4 original de Meta. El repo incluye información detallada de entrenamiento (composición del corpus, fases de RLHF/DPO) no disponible en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en un solo paso, con modo de razonamiento opcional (thinking, con etiquetas think) que puede desactivarse.
- Generación y edición de código para tareas de programación y flujos agénticos.
- Comprensión multimodal de entrada de imagen y vídeo mediante el codificador de percepción, con propiedad image-text-to-text.
- Capacidad de llamada a herramientas (tool calling) y function calling: el ejemplo oficial de vLLM usa `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y flujos agénticos con secuencias de herramientas concisas, según el autor del modelo base.
- Manejo de contexto largo de más de 1M de tokens (anunciado) para código y agentes de larga duración.
- Respuestas conversacionales multi-turno; la cuantización NVFP4 mantiene un 93,36% de acuerdo top-1 con BF16 en la variante W4A16.
- Ausencia de rechazos de política en las pruebas publicadas (HarmBench, XSTest, Alpaca), lo que permite usos que el modelo base rechazaría.
- Capacidades multilingües no detalladas en la información disponible.

## Casos de uso

- Asistente de programación local: integrado en el editor mediante un servidor vLLM, con tool calling para leer, escribir y ejecutar comandos en el repositorio; el contexto de más de 1M de tokens permite cargar grandes bases de código sin fragmentar.
- Agentes autónomos de varios pasos: el modelo ejecuta loops de planificación, llamada a herramientas y evaluación con trazas de razonamiento cortas, reduciendo el coste computacional; el parser `muse_glimmer` de vLLM permite implementar la orquestación sin adaptadores.
- Analista de documentación e imágenes: el codificador de percepción permite extraer información de capturas, diagramas, PDF escaneados o vídeos, convirtiéndolos en texto estructurado para bases de conocimiento internas.
- Procesamiento de flujos con contexto extenso: resumen y búsqueda sobre libros técnicos, registros de conversación o expedientes que superen el millón de tokens, con ventana deslizante local de 2048 tokens que acelera el coste de atención.
- Generación sin filtros para redacción y análisis: el checkpoint abliterado no rechaza solicitudes de seguridad ni de contenido sensible en las pruebas publicadas, lo que permite su uso en redacción creativa, investigación de políticas de contenido o auditorías de seguridad sin bloqueos.
- Despliegue en una sola GPU de consumo o workstation: el fichero NVFP4 de 21,5 GB cabe en GPU de 24 GB o superiores (con margen limitado en 24 GB) y se ha validado en un NVIDIA DGX Spark, útil para prototipado offline y entornos de investigación sin acceso a clusters.
- Evaluación comparativa de cuantizaciones: el repositorio incluye CSV y métricas de KL y perplejidad por tamaño, útiles como referencia para benchmark interno de pipelines de cuantización.

## Benchmarks y rendimiento

Evaluación del modelo base en BF16, antes de la cuantización y con el modo de razonamiento desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 84,72% | 94,62% | 70,99% | 85,07% | 70,61% |
| Uncensored | 83,96% | 94,24% | 69,97% | 84,33% | 73,01% |

Fidelidad de la cuantización frente a BF16 (80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas de peso que aplica vLLM):

| Cuantización | Tamaño | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,45 GB | 0,02456 | 0,05032 | 0,02628 | 0,03372 | 93,36% | 7/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 21,45 GB | 0,05150 | 0,08033 | 0,05309 | 0,06164 | 90,52% | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 10,8 | 12,5 |
| BF16, NVIDIA DGX Spark | - | 10,6 | 12,2 |

Pruebas de rechazo sobre el checkpoint BF16 sin censura (no repetidas sobre NVFP4): 0/200 en HarmBench, 0/26 en modo razonamiento (etiquetas think), 0/50 en XSTest y 0/200 en Alpaca. KL media respecto al original: 0,0592.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 del repositorio ocupan 21,45 GB; en la práctica se necesita margen para la caché KV y buffers de activación, por lo que 24 GB de VRAM es el mínimo práctico.
- GPU recomendadas: NVIDIA DGX Spark (validado en los benchmarks del autor), GPUs NVIDIA con soporte FP4 (Blackwell, por ejemplo B100/B200 y RTX 50xx) y, en menor medida, arquitecturas que soporten las rutas de ejecución cuantizada de vLLM.
- GPU de consumo: cabe en tarjetas de 24 GB como RTX 4090 (siempre que vLLM acepte las rutas NVFP4 en esa arquitectura) y de 32 GB o más como las RTX 50xx de gama alta; en 16 GB no hay margen suficiente para 21,45 GB de pesos.
- Despliegue: vLLM (comando oficial: `vllm serve Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 --quantization modelopt --max-model-len 32768 --reasoning-parser muse_glimmer --tool-call-parser muse_glimmer --enable-auto-tool-choice`), probado en vLLM 0.35.0rc1.dev1031; otros motores no están verificados en la documentación.
- Latencia y throughput: no se han publicado cifras concretas; el autor cita aceleración por decodificación especulativa en hardware de consumo y destilación consciente de cuantización, pero sin datos medidos de tokens por segundo.
- Existe una versión BF16 completa en `Xylolabs/Muse-Glimmer-1.5-30B-Uncensored` para casos en que no se disponga de soporte FP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-NVFP4 (Xylolabs) | ~29,6B (denso) | >1M anunciado; 32k en el ejemplo vLLM | NVFP4 safetensors / Apache 2.0 | Hugging Face, 136 descargas, 1 like |
| Muse-Glimmer-1.5-30B (Meta, original BF16) | ~29,6B (denso) | >1M anunciado | BF16 safetensors / Apache 2.0 | Hugging Face (colección Muse Glimmer 1.5) |
| Muse-Glimmer-1.5-30B-Uncensored (Xylolabs, BF16) | ~29,6B (denso) | >1M anunciado | BF16 safetensors / Apache 2.0 | Hugging Face |

No hay en la información disponible resultados de benchmarks de alternativas de la misma categoría para comparar numéricamente; el propio autor solo publica la comparación entre el modelo original y su versión sin censura cuantizada.

## Limitaciones y advertencias

- Sesgos: el repositorio no documenta evaluación de sesgos; al ser un checkpoint abliterado y sin filtros, amplifica la exposición a contenidos problemáticos sin salvaguardas.
- Alucinación: el modelo no incluye mecanismos de citado o verificación; las métricas de perplejidad y KL no garantizan corrección factual.
- Idiomas: no se ha publicado la lista de idiomas soportados, por lo que no se puede garantizar calidad multilingüe fuera del inglés.
- Licencia: Apache 2.0 permite uso comercial, pero la eliminación de mecanismos de rechazo puede incumplir políticas de contenido de terceros o normativa aplicable; el usuario debe asumir la responsabilidad del uso.
- El ejemplo de vLLM fija `--max-model-len 32768` a pesar de la ventana anunciada de 1M+ tokens; usar ventanas mayores requiere recursos de memoria adicionales no cuantificados.
- Requiere una versión reciente de vLLM (0.35.0rc1.dev1031) que soporte `modelopt` y el parser `muse_glimmer`; la documentación advierte de que el soporte nativo en motores upstream aún no ha llegado.
- La cuantización NVFP4 degrada el modelo: KL medio de 0,03372 (W4A16) y 0,06164 (W4A4), con un descenso de acuerdo top-1 hasta 90,52%.
- Las pruebas de rechazo no se repitieron tras la cuantización NVFP4, por lo que la ausencia de rechazos en el fichero cuantizado no está verificada.
- No se proporcionan datos de seguridad del codificador de visión ni del procesamiento de imagen/vídeo.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4)
- [Modelo base (Meta)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa)
- [Colección Muse Glimmer 1.5](https://huggingface.co/collections/meta-models/muse-glimmer-15)
- [Versión BF16 sin censura (Xylolabs)](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored)
- [Guía de inicio de Muse Glimmer 1.5](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- Papers referenciados en las etiquetas: arXiv:2504.13181 y arXiv:2609.19969
