# trannhiem/TranNhiem-DeepCompression-Gemma4-12B-it

## Resumen

TranNhiem-DeepCompression-Gemma4-12B-it es una version cuantizada en precision mixta del modelo multimodal denso Gemma-4-12B-it de Google, publicada por el usuario trannhiem dentro de su pipeline Collaborative Deep Compression. El objetivo es reducir el peso en disco de 23,00 GiB a 12,67 GiB (un 44,9 % menos) manteniendo el 99,4 % del rendimiento medio del modelo original en ocho benchmarks de texto, imagen y video.

La compresion no es una cuantizacion uniforme: los 24 bloques MLP mas sensibles (capas 0-22 y 47) se conservan en FP8 W8A8, mientras que los otros 24 MLP se cuantizan a NVFP4 W4A4 con GPTQ v2 y recorte de activaciones p99.9. Las proyecciones de atencion, los codificadores de vision y audio, los embeddings y el `lm_head` permanecen en bf16.

Es relevante porque demuestra que una cuantizacion a 4 bits guiada por sensibilidad multimodal evita el colapso de las tareas de vision que sufre una PTQ NVFP4 completa (hasta -7,1 pp en MMMU) y, ademas, acelera la decodificacion en un 31 % y el throughput en contexto largo de 8K hasta un 44 % con KV cache en FP8. El despliegue nativo exige GPU Blackwell y vLLM ≥ 0.30.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`Gemma4UnifiedForConditionalGeneration`), 48 capas decodificadoras, hidden size 3.840, MLP intermedio 15.360 |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el nombre indica 12B en el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se evalua con contexto de 8K con KV cache en FP8) |
| Tipos de cuantizacion | Precision mixta `compressed-tensors`: NVFP4 W4A4 (GPTQ v2, recorte p99.9) en 24 capas MLP; FP8 W8A8 en 24 capas MLP sensibles (0-22 y 47); bf16 en atencion, torres de vision y audio, embeddings y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`), 13,6 GB de tamano de repo; 12,67 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es Gemma-4-12B-it, una arquitectura densa de 48 capas con hidden size de 3.840 y MLP intermedio de 15.360 que acepta texto, imagen, video y audio como entrada. No hay indicacion en la informacion disponible de datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO.

La innovacion tecnica de esta version es el proceso de compresion. El autor descarta las etapas de poda y clustering (pilares A y B) porque, segun la model card, en un VLM denso de 12B la poda se acumula con la cuantizacion a 4 bits y los kernels LUT no uniformes son mas lentos que los Tensor Cores FP4 de Blackwell. Se aplica solo el pilar C (cuantizacion consciente de sensibilidad) y el pilar D (servicio). La asignacion de sensibilidad se calibra con datos mixtos de texto y multimodal: los 24 MLP mas sensibles se quedan en FP8 y el resto pasa a NVFP4 con ordenacion de activaciones por hardware (`actorder`), propagacion secuencial del error, busqueda de escalas por bloque fiel al almacenamiento y escalas estaticas de entrada con recorte de valores atipicos en p99.9. Segun el autor, esto reduce la varianza entre semillas de calibracion 8 veces en vision y elimina el 80 % del colapso de dependencia visual en una suite Tier-2 de 28 benchmarks (-1,75 pp frente a -0,36 pp).

## Capacidades

- Generacion de texto, razonamiento y conversacion multiturno en modalidad instruct.
- Comprension imagen-texto: tablas, graficos, diagramas y documentos con OCR.
- Comprension de video y de audio como entrada (heredadas del modelo base multimodal).
- Razonamiento visual y multimodal (MMMU, MMStar, MMBench).
- Resolucion de problemas de matematicas y conocimiento general (MMLU).
- No se documenta de forma explicita soporte de tool calling ni de agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de documentos escaneados: OCR de facturas, formularios y recibos con contexto visual de alta resolucion; orientado a un modelo que conserva el 98,8 % del rendimiento del bf16 en OCRBench y el 98,4 % en MMMU.
- Analisis de graficos y tablas en informes: lectura de series, ejes y leyendas para generar resumenes cuantitativos, con una retencion del 99,4 % en ChartQA.
- Inspeccion visual de calidad en linea de produccion: clasificacion y descripcion de imagenes o fotogramas de video; la retencion del 100 % en MMBench y del 101,7 % en MVBench sugiere que el modelo no pierde capacidad visual.
- Resumen y recuperacion sobre documentos largos de hasta 8K tokens: el autor reporta un 44 % mas de throughput en contexto largo con KV cache en FP8, lo que lo hace adecuado para pipelines de lectura de informes extensos.
- Asistente multimodal de atencion al cliente: respuestas sobre imagenes enviadas por el usuario (capturas, fotos de productos) con una huella de memoria casi mitad que la del bf16.
- Despliegue en infraestructura Blackwell con presupuesto energetico ajustado: el modelo reporta 1,40-1,58 tokens por julio, relevante para servir cargas de trabajo multimodales en DGX Spark GB10 o RTX PRO 6000 Blackwell.
- Generacion de descripciones de video y audio para catalogacion de archivos, aprovechando que los codificadores de audio y vision no se cuantizan.

## Benchmarks y rendimiento

Resultados en vLLM 0.30.1rc1, GPU GB200. La fila "este modelo" es la media pareada de 3 semillas de calibracion; esta publicacion sube la semilla 0.

| Modelo | MMLU | AI2D | ChartQA | MMBench | MMMU | MMStar | OCRBench | MVBench (video) |
|---|---|---|---|---|---|---|---|---|
| Gemma-4-12B-it bf16 original | 78,38 | 78,50 | 78,56 | 88,45 | 66,67 | 62,27 | 78,30 | 52,12 |
| TranNhiem-DeepCompression-Gemma4-12B-it (media 3 semillas) | 78,03 | 77,31 | 78,05 | 88,56 | 65,59 | 61,71 | 77,33 | 53,02 |
| Rendimiento retenido | 99,6 % | 98,5 % | 99,4 % | 100,1 % | 98,4 % | 99,1 % | 98,8 % | 101,7 % |

Retencion media: 99,4 %. El autor indica que los valores por encima del 100 % estan dentro del ruido de evaluacion. No se proporcionan resultados numericos de la PTQ NVFP4 completa, solo las perdidas citadas en texto (AI2D -6,7 pp, MMMU -7,1 pp, OCRBench -6,0 pp).

## Requisitos de hardware

- Peso en disco: 12,67 GiB en los shards safetensors (base bf16: 23,00 GiB). La VRAM real depende de la cache KV y del estado de activacion; no se documenta un dato de VRAM especifico para inferencia.
- GPU con soporte nativo de FP4: NVIDIA Blackwell (B200, GB200, B300, RTX PRO 6000 Blackwell, DGX Spark GB10 y GeForce RTX 50-series). El autor advierte de que las GPU previas a Blackwell (Hopper, Ada, Ampere) no tienen Tensor Cores FP4 nativos y no deben usarse para este formato.
- Las mediciones del autor se hicieron en GB200.
- Motor de servicio: vLLM ≥ 0.30.1 con soporte de `gemma4_unified` (nightly de 2026-10-02 o posterior) y la variable `VLLM_DISABLED_KERNELS=FlashInferFP8ScaledMMLinearKernel` para un throughput optimo del batch FP8 con CUTLASS.
- No se documenta compatibilidad con llama.cpp, Ollama o TGI; el formato `compressed-tensors` NVFP4 apunta a un entorno vLLM + Blackwell.
- Rendimiento: +31 % de decodificacion de un solo flujo, +44 % de throughput en contexto largo de 8K con KV cache en FP8 y 1,40-1,58 tokens por julio frente al bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto | Retencion media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TranNhiem-DeepCompression-Gemma4-12B-it | 12B (base) | Mixta NVFP4 + FP8 + bf16 (12,67 GiB) | No disponible (evaluado a 8K) | 99,4 % sobre bf16 | Apache 2.0 | Hugging Face, vLLM + Blackwell |
| google/gemma-4-12B-it (bf16) | 12B | bf16 (23,00 GiB) | No disponible | 100 % (referencia) | Apache 2.0 | Hugging Face, amplio soporte |
| PTQ NVFP4 completa de Gemma-4-12B (mencionada en la model card) | 12B (base) | NVFP4 W4A4 uniforme | No disponible | No disponible (MMMU -7,1 pp) | Apache 2.0 | No se indica repositorio concreto |

La comparativa se limita al propio modelo base y la linea de compresion descrita en la model card; no hay datos de benchamarks de otros modelos de 12B en la informacion disponible.

## Limitaciones y advertencias

- Dependencia de hardware: el formato NVFP4 W4A4 solo funciona de forma nativa en GPU Blackwell; no es utilizable de forma directa en Hopper, Ada o Ampere.
- Dependencia de software: requiere vLLM ≥ 0.30.1 con soporte `gemma4_unified`, en version nightly; no hay integracion documentada con llama.cpp, Ollama o TGI.
- Perdida de precision real en vision: la retencion es del 98,4 % en MMMU y del 98,5 % en AI2D, es decir, entre 0,5 y 1,1 puntos porcentuales por debajo del bf16.
- Riesgo de alucinacion: no se documenta ningun estudio especifico de alucinacion en la informacion disponible; debe asumirse el comportamiento del modelo base, que no se detalla.
- Idiomas: no se proporciona lista de idiomas soportados, por lo que no se puede garantizar el rendimiento multilingual.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre el efecto de la cuantizacion en ellos.
- Solo se sube la semilla de calibracion 0; las cifras publicadas corresponden a la media de 3 semillas, y el autor reconoce variacion por semilla (distribucion de 8x la varianza en vision respecto a la PTQ completa).
- La card menciona un articulo "Collaborative Deep Compression for Foundation Models" aun sin enlace; el metodo no es reproducible con documentacion independiente por ahora.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Gemma4-12B-it
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia: https://huggingface.co/google/gemma-4-12B-it/blob/main/LICENSE
- Coleccion Collaborative Deep Compression Models: https://huggingface.co/collections/trannhiem/collaborative-deep-compression-models
- Paper "Collaborative Deep Compression for Foundation Models": enlace no disponible (anunciado como proximamente)
