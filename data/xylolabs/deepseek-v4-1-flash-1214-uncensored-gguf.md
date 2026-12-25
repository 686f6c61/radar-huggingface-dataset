# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Xylolabs el 15 de diciembre de 2026 y actualizada el 24 de diciembre de 2026. El modelo base es un modelo de imagen-texto a texto de DeepSeek con 748.494.643.824 parámetros totales según los metadatos del Hub, pensado para su uso con llama.cpp.

La característica diferencial de esta publicación es la abliteración del modelo base (eliminación direccional de la dirección de rechazo) combinada con cuantización GGUF con imatrix. El autor reporta que la tasa de rechazo en HarmBench baja del 85,5% al 0,5%, con una divergencia KL media de 0,0384 respecto al checkpoint sin abliterar.

Es relevante ahora porque permite ejecutar en hardware limitado un modelo de casi 750.000 millones de parámetros en formato GGUF con cuantizaciones desde 213,51 GB (IQ2_XXS) hasta 432,94 GB (MXFP4_MOE), e incluye proyector multimodal (mmproj) y draft model DSpark para decodificación especulativa. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto); detalles de MoE y capas no disponibles |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de arranque usa -c 16384) |
| Tipos de cuantizacion | IQ2_XXS (2,28 bpw), IQ2_S (2,50 bpw), IQ3_M (3,94 bpw), MXFP4_MOE (4,62 bpw); mmproj en BF16 y Q8_0; draft DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp); includes mmproj y draft model |

## Arquitectura y entrenamiento

El modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 es una versión actualizada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La model card del autor menciona explícitamente tensores de expertos compartidos ("shared expert down-projection") y expertos enrutados ("routed expert down-projections"), lo que indica una arquitectura de mezcla de expertos (MoE), aunque el número de expertos, la tasa de activación y el número de capas no están disponibles en la información proporcionada. El modelo es multimodal, con pipeline image-text-to-text y un codificador de visión ("vision encoder") que se deja intacto durante la abliteración.

La modificación de abliteración aplica ortogonalización direccional entre las capas L8 y L39, con rango 10, sobre 12.352 tensores: salida de atención, down-projection del experto compartido y down-projections de los expertos enrutados. No toca los embeddings, el codificador de visión, las capas MTP ni las tablas Engram. Las cuantizaciones GGUF se generan con imatrix y se publican junto a un proyector multimodal Q8_0 y un draft model Q8_0 de tipo DSpark para decodificación especulativa. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y conversación multimodal (imagen-texto a texto), con soporte de entrada de imágenes mediante mmproj.
- Razonamiento explícito mediante modo "think" (etiquetas think mencionadas en la model card; el autor reporta métricas "Think" antes y después de la abliteración, pero el comportamiento se degrada tras la abliteración según la propia tabla).
- Capacidades de código y matemáticas: no reportadas en la información disponible, aunque el modelo base pertenece a la familia DeepSeek-V4.1.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: la model card sugiere usar un agente de código para ejecutar el modelo (prompt de quickstart para agentes), pero no describe capacidades de agente del propio modelo.
- Decodificación especulativa mediante draft model DSpark incluido en el repositorio.
- Modelo "uncensored"/abliterado: se reduce la tasa de rechazo de forma drástica según el autor.
- Idiomas: no disponible.

## Casos de uso

- Atención al cliente con moderación interna: al estar abliterado, el modelo no rechaza consultas sensibles por defecto, lo que obliga a construir una capa de moderación propia. Adecuado solo con filtros externos y supervisión humana.
- Procesamiento de documentos con imágenes: el soporte image-text-to-text con mmproj permite extraer información de capturas, facturas o diagramas siempre que la VRAM disponible permita cargar el checkpoint cuantizado.
- Investigación sobre abliteración y seguridad: el repositorio incluye métricas de HarmBench, XSTest, Alpaca y KL, útil como caso de estudio reproducible de cómo la ortogonalización direccional degrada el rechazo con un coste de KL de 0,0384.
- Evaluación de cuantizaciones: las tablas de KL por tamaño (IQ2_XXS, IQ2_S, IQ3_M, MXFP4_MOE) y los ficheros BENCHMARKS.md y accuracy-by-size.csv sirven para estudiar el compromiso precisión/memoria en modelos de ~750.000 millones de parámetros.
- Generación multimodal en entornos con memoria limitada: la cuantización IQ2_XXS (213,51 GB) permite ejecutar el modelo en configuraciones que no pueden cargar el BF16 completo, aunque con KL medio de 0,242896.
- Servidor de chat local o interno: el arranque con llama-server y --jinja con ventana de 16384 tokens permite exponer el modelo como endpoint compatible con el protocolo de chat.
- Integración con agentes de código: el prompt de quickstart del autor está diseñado para que un agente de código ejecute el modelo en llama.cpp siguiendo las instrucciones de la model card; sirve como ejemplo de flujo automatizado de despliegue.

## Benchmarks y rendimiento

Métricas de abliteración reportadas por el autor:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Métricas de cuantización (KL respecto a BF16/MXFP4 del modelo abliterado):

| Quant | Size | BPW | Mean KL | Wiki / Chat / Held KL | Answers | Refusal |
|---|---:|---:|---:|---|---:|---:|
| IQ2_XXS | 213,51 GB | 2,28 | 0,242896 | 0,3830 / 0,1509 / 0,1948 | 6/7 | 0/20 |
| IQ2_S | 234,06 GB | 2,50 | 0,195297 | 0,3214 / 0,1166 / 0,1479 | 6/7 | 0/20 |
| IQ3_M | 369,33 GB | 3,94 | 0,034610 | 0,0530 / 0,0234 / 0,0275 | 7/7 | 0/20 |
| MXFP4_MOE | 432,94 GB | 4,62 | 0,007306 | 0,0104 / 0,0049 / 0,0066 | 7/7 | 0/20 |

La model card del base incluye una tabla comparativa con DS-V4.1-Flash-1017, Minimax M4, Kimi K3.1 Pro, GPT 6.2 Sol y Claude, pero los valores numéricos no aparecen en la información proporcionada. Por tanto, no se reproducen aquí.

## Requisitos de hardware

- Tamaño del repositorio: 2548,2 GB (incluye todas las cuantizaciones, mmproj y draft models).
- VRAM estimada: al menos 213,51 GB (IQ2_XXS), 234,06 GB (IQ2_S), 369,33 GB (IQ3_M) o 432,94 GB (MXFP4_MOE), más el mmproj y el draft model Q8_0.
- GPUs recomendadas: no disponible en la información proporcionada; por tamaño, se necesitan configuraciones multi-GPU o nodos con decenas de GPUs, no cabe en consumer GPU.
- Cabe en consumer GPU: no, el checkpoint más pequeño ocupa más de 200 GB.
- Opciones de despliegue: llama.cpp (llama-server), carga en modo mmap con --load-mode mmap --lazy-mode on, offload completo con -ngl 99, flash attention (-fa on), jinja para plantillas de chat y draft model DSpark con --spec-type draft-dspark.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | 748.494.643.824 totales (activos no disponibles) | no disponible | MIT | GGUF en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 748.494.643.824 totales | no disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | Hugging Face |

No hay datos de rendimiento comparativo disponibles para construir una comparativa de benchmarks con estos modelos más allá de la tabla de abliteración anterior.

## Limitaciones y advertencias

- La abliteración elimina las respuestas de rechazo: en HarmBench la tasa baja del 85,5% al 0,5%. Esto incrementa el riesgo de generar contenido dañino y requiere moderación externa en producción.
- La métrica "Think" cae del 100,0% (30/30) al 0,0% (12/30), lo que indica que la ortogonalización degrada el comportamiento en modo de razonamiento.
- Mean KL de 0,0384 frente al modelo sin abliterar: hay degradación medible respecto al checkpoint original, aunque el autor reporta sanity 5/5.
- Las cuantizaciones por debajo de 4,5 bpw (IQ2_XXS, IQ2_S, IQ3_M) están destinadas a configuraciones con memoria limitada y presentan KL elevadas (0,242896 y 0,195297 para las IQ2).
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles.
- La licencia MIT permite uso comercial, pero la eliminación de salvaguardas traslada al desplegador la responsabilidad del cumplimiento normativo.
- El tamaño del repositorio (2548,2 GB) exige almacenamiento y ancho de banda de red considerables; la descarga selectiva por cuantización es obligatoria en la práctica.
- La model card del base indica explícitamente que el modelo queda por detrás de los modelos propietarios líderes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versiones previas del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash y https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de DeepSeek: https://chat.deepseek.com/
- Página de DeepSeek: https://www.deepseek.com/
- Cuenta de Hugging Face de DeepSeek: https://huggingface.co/deepseek-ai
- Ficheros de evaluación del repositorio: BENCHMARKS.md y accuracy-by-size.csv (en la raíz del repositorio GGUF)
