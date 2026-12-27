# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una exportación cuantizada en NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs. Se trata de un transformer causal denso de unos 29,6 B de parámetros con un codificador de percepción dedicado (visión) y soporte nativo de imagen y vídeo, orientado a flujos agénticos, código y despliegue local.

El checkpoint subyacente está "abliterado" (sin rechazos): la model card informa de 0 rechazos en 200 prompts de HarmBench, 0 de 26 en modo pensamiento, 0 de 50 de XSTest y 0 de 200 de Alpaca, con una KL media de 0,0592 frente al original. Esta variante NVFP4 reduce el tamaño del repositorio a 21,5 GB, con capas MLP de texto en W4A4 y capas de atención y salida en W4A16 NVFP4 (tamaño de bloque 16), manteniendo el encoder de visión y los embeddings en BF16 para compatibilidad con vLLM.

Su relevancia radica en que combina una ventana de contexto declarada de más de 1 M de tokens, inferencia local acelerada mediante destilación con conciencia de cuantización y decodificación especulativa, y una licencia Apache 2.0 sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (multimodal) |
| Parametros totales | Aproximadamente 29,6 B (incluyendo el encoder de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Mas de 1 M de tokens segun el modelo base; la guia de vLLM usa max-model-len 32768 |
| Tipos de cuantizacion | NVFP4 (W4A4 en capas MLP de texto; W4A16 en atencion y salida; bloque de 16); embeddings y encoder de vision en BF16; checkpoint BF16 completo disponible en otro repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt, libreria transformers) |

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso de aproximadamente 29,6 B de parámetros construido sobre la arquitectura Muse Glimmer 1.0, al que se añade un codificador de percepción que permite entrada de imagen y vídeo. El modelo 1.5 mejoró las capacidades agénticas y de código sin aumentar el tamaño, introdujo entrenamiento con contexto extendido (más de 1 M de tokens), destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia local.

Sobre el checkpoint original, Xylolabs aplicó una modificación de tipo "abliteration" para eliminar los mecanismos de rechazo, con una divergencia KL media de 0,0592 respecto al modelo original. Después generó la exportación cuantizada con ModelOpt NVFP4: W4A4 para las capas MLP de texto, W4A16 para atención y salida, bloque de 16, y embeddings y encoder de visión en BF16 porque vLLM no puede cargarlos en el diseño de 4 y 8 bits del archivo NVFP4 original de Meta. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento con modo pensamiento (etiquetas think), según la referencia al modo thinking de la model card.
- Capacidades de programación y tareas agénticas de varios pasos, con trazas de razonamiento y secuencias de llamadas a herramientas más concisas.
- Soporte de tool calling y function calling, con parser dedicado `muse_glimmer` y opción `--enable-auto-tool-choice` en vLLM.
- Entrada multimodal nativa de imagen y vídeo mediante codificador de percepción.
- Manejo de contexto largo (más de 1 M de tokens declarados en el modelo base) para flujos de trabajo largos de código y agentes.
- Multilingüismo: no disponible (los idiomas no se especifican).
- Sin rechazos en las pruebas de refusal citadas por el autor (HarmBench, XSTest, Alpaca), lo que incluye connotaciones de contenido sin filtro.

## Casos de uso
- Asistente de programación en local: el modelo admite tool calling y contexto largo, por lo que puede navegar repositorios, ejecutar herramientas y mantener sesiones de refactorización prolongadas en entornos con GPU de consumo cuantizadas.
- Pipelines de CI/CD con generación de parches: su soporte de function calling y parser dedicado en vLLM permite integrarlo como agente que consulta el estado de la build y propone cambios de código.
- Atención al cliente o asistencia en documentación técnica: la ventana de contexto extendida permite mantener conversaciones multi-turno con documentación extensa cargada como contexto.
- Análisis de capturas y vídeo en flujos de automatización: el encoder de percepción permite procesar imágenes y vídeos junto con texto para clasificación, resumen o extracción de información.
- Investigación sobre seguridad y alineación: al ser una variante "abliterada", permite estudiar el comportamiento sin rechazos y comparar divergencias frente al modelo original (KL medida de 0,0592).
- Exploración de contenido sin restricciones editoriales: casos donde el filtrado de seguridad del modelo base resulta limitante, siempre bajo responsabilidad del operador.
- Despliegue en una NVIDIA DGX Spark: la receta oficial de vLLM arranca el modelo cuantizado con `--gpu-memory-utilization 0.8` y `--max-model-len 32768` en un único nodo.

## Benchmarks y rendimiento
Los benchmarks indicados en la model card corresponden al checkpoint BF16 sin cuantizar, antes de la cuantización y con el modo pensamiento desactivado. Los datos de precisión referidos al archivo NVFP4 son:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 84,72 % | 94,62 % | 70,99 % | 85,07 % | 70,61 % |
| Uncensored | 83,96 % | 94,24 % | 69,97 % | 84,33 % | 73,01 % |

Alineación de la cuantización NVFP4 frente a BF16 (ventanas de 512 tokens; 80 de WikiText-2, 39 de chat y 40 held-out):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,45 GB | 0,02456 | 0,05032 | 0,02628 | 0,03372 | 93,36 % | 7/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 21,45 GB | 0,05150 | 0,08033 | 0,05309 | 0,06164 | 90,52 % | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Cantidades redondeadas | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, DGX Spark | pesos y activaciones | 10,8 | 12,5 |
| BF16, DGX Spark | - | 10,6 | 12,2 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 21,5 GB, lo que refleja el peso de los archivos NVFP4 con embeddings y encoder de visión en BF16.
- El autor verificó el arranque en vLLM 0.35.0rc1.dev1031 sobre una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8` y `--max-model-len 32768`.
- Inferencia NVFP4 (FP4) requiere GPUs con soporte de FP4, como la arquitectura Blackwell; no se confirma compatibilidad con GPUs de consumo anteriores en la información disponible.
- Opciones de despliegue: vLLM con `--quantization modelopt` y parsers `--reasoning-parser muse_glimmer` y `--tool-call-parser muse_glimmer`. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la model card afirma aceleración mediante destilación con conciencia de cuantización y decodificación especulativa.
- Para GPUs sin FP4 está disponible el checkpoint BF16 completo en Xylolabs/Muse-Glimmer-1.5-30B-Uncensored, aunque su tamaño y requisitos de VRAM no se detallan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (Meta) | ~29,6 B | Mas de 1 M | BF16 | Apache 2.0 | Original con filtros de rechazo; MMLU 84,72 % |
| Muse-Glimmer-1.5-30B-Uncensored-NVFP4 (Xylolabs) | ~29,6 B | Mas de 1 M (base) | NVFP4 W4A4/W4A16, 21,45 GB | Apache 2.0 | Variante sin rechazos y cuantizada |
| Muse-Glimmer-1.5-30B-Uncensored (Xylolabs) | ~29,6 B | Mas de 1 M (base) | BF16 | Apache 2.0 | Checkpoint BF16 sin rechazos, previo al NVFP4 |
| Otros modelos equivalentes de la misma categoria | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias
- Al ser una variante "abliterada", no aplica filtros de rechazo: puede generar contenido dañino o inapropiado y no está recomendado para exponer directamente al público sin moderación externa.
- Necesita hardware con FP4 (arquitectura Blackwell) para funcionar con la cuantización NVFP4; el autor solo verificó DGX Spark.
- Las pruebas de refusal se realizaron sobre el checkpoint BF16 y no se repitieron sobre la versión NVFP4.
- Las capas de atención y salida usan W4A16 mientras el checkpoint original de Meta usaba otro diseño, lo que puede implicar diferencias de precisión respecto a otras exportaciones (KL media frente a BF16 de 0,03372 y 0,06164 según la variante).
- La ventana de contexto de más de 1 M de tokens está declarada en el modelo base; la configuración de ejemplo en vLLM limita a 32 768 tokens.
- Los idiomas soportados no están documentados, por lo que el rendimiento multilingüe es desconocido.
- Riesgo de alucinación inherente a un modelo de lenguaje; no se proporcionan mediciones específicas.
- La licencia Apache 2.0 permite uso comercial, pero los riesgos derivados de los filtros desactivados recaen sobre el operador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Repositorio BF16 sin cuantizar: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio de Muse Glimmer 1.5: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia arXiv: https://arxiv.org/abs/2504.13181
- Referencia arXiv: https://arxiv.org/abs/2609.19969
- Repositorio de utilidades Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
