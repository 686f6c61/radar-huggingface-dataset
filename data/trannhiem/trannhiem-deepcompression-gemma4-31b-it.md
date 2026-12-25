# trannhiem/TranNhiem-DeepCompression-Gemma4-31B-it

## Resumen

TranNhiem-DeepCompression-Gemma4-31B-it es una version cuantizada en precision mixta del modelo multimodal Gemma-4-31B-it de Google, publicada por el usuario trannhiem dentro de la linea Collaborative Deep Compression (CDC). El modelo parte de un transformer denso de 60 capas con atencion hibrida (ventana deslizante y global) y capacidad para procesar texto, imagenes y video, y lo comprime aplicando una asignacion de precision por matriz basada en sensibilidad ΔKL: las proyecciones mas sensibles se mantienen en FP8 W8A8 y el resto pasa a NVFP4 W4A4 con GPTQ v2.

El resultado es una reduccion del peso en disco de 59,0 GiB a 22,48 GiB (un 61,9% menos, 2,62 veces mas pequeno) manteniendo, segun la model card, un 99,7% de rendimiento medio en ocho benchmarks de texto, imagen y video, con una mejora de 2,04 veces en eficiencia energetica (tokens por julio) y de hasta un 70% en throughput con batch 64. Es relevante ahora porque permite servir un VLM de 31 mil millones de parametros en GPUs Blackwell de NVIDIA con memorias moderadas, aunque exige hardware con soporte nativo de FP4 (y, por tanto, no es directamente utilizable en Hopper, Ada o Ampere sin degradacion o conversion previa).

La ficha describe el modelo tal como aparece en su model card; el repositorio tiene un tamano de 0,0 GB y 0 descargas en el momento de consulta, lo que sugiere una publicacion reciente o un estado de subida incompleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje), 60 capas descodificadoras, atencion hibrida de ventana deslizante y global; hidden size 5.376; MLP intermedio 21.504 |
| Parametros totales | 31B (heredados del modelo base Gemma-4-31B-it) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta por matriz: 86 particiones fusionadas de vLLM / 152 capas Linear en FP8 W8A8 asignadas por ΔKL y el resto de proyecciones Linear del decodificador en NVFP4 W4A4 (GPTQ v2); vision tower, embeddings y `lm_head` en bf16; formato `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (enlazada a la licencia del modelo base google/gemma-4-31B-it) |
| Formato de pesos | safetensors con `compressed-tensors` (mixed-precision NVFP4 + FP8 + bf16); libreria transformers, servicio nativo en vLLM ≥ 0.30.1 |

## Arquitectura y entrenamiento

El modelo base, Gemma-4-31B-it, es un transformer denso de 60 capas con atencion hibrida que combina ventana deslizante con atencion global, un hidden size de 5.376 y una dimension intermedia de MLP de 21.504. Acepta texto, imagen y video y expone la clase `Gemma4ForConditionalGeneration`. No es una arquitectura MoE, de modo que todas las capas participan en cada token generado y cada reduccion de precision afecta a la latencia y al consumo energetico.

La compresion aplicada corresponde a la rama C (quantization-aware compression) y D (serving) del pipeline CDC. Primero se puntua cada proyeccion Linear de las 60 capas mediante su reduccion de KL multimodal por byte (ΔKL = KL_NVFP4 − KL_FP8) y se conservan en FP8 W8A8 las 86 particiones fusionadas de vLLM (152 capas Linear entre `qkv`, `o_proj`, `down_proj` y `gate_up`), que concentran el 69% del KL total de cuantizacion NVFP4 frente a un 55% que se obtendria con el enfoque ingenuo de dejar toda la atencion en FP8. El resto de proyecciones se cuantiza a NVFP4 W4A4 con GPTQ v2, usando `actorder` de grupo hardware, propagacion secuencial de errores y busqueda de escalas de bloque fieles al almacenamiento, calibradas con filas mixtas de texto y multimodal.

Segun la model card, el modelo se evaluo con 3 semillas de calibracion distintas (s0, s1, s2) y se subio la semilla 0; no se describe aqui si el entrenamiento original de Gemma-4-31B-it incluyo RLHF o DPO, ya que esa informacion pertenece al modelo base y no aparece en la model card proporcionada. Tampoco se documenta el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal: entrada conjunta de texto e imagen (pipeline `image-text-to-text`), con soporte adicional de video segun los benchmarks MVBench.
- Comprension visual y OCR: evaluado en AI2D, ChartQA, MMBench, MMMU, MMStar y OCRBench, con resultados cercanos al modelo bf16 original.
- Razonamiento en video: rendimiento en MVBench (video) del 63,79% frente al 64,28% del original.
- Capacidades de codigo, matematicas, tool calling y function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas del modelo no se listan en la model card).
- Capacidades especiales: precision mixta optimizada para servir en vLLM ≥ 0.30.1 sobre GPUs Blackwell con Tensor Cores NVFP4 y ruta CUTLASS FP8 (con la variable de entorno `VLLM_DISABLED_KERNELS=FlashInferFP8ScaledMMLinearKernel` para paridad de batch en FP8).

## Casos de uso

- Inferencia de vision-lenguaje en produccion sobre GPUs Blackwell: un VLM de 31B ocupa 22,48 GiB en disco frente a 59,0 GiB del base, lo que permite servirlo en placas como GB200, B200, RTX PRO 6000 Blackwell o DGX Spark GB10 con un uso de memoria considerablemente menor mediante vLLM ≥ 0.30.1.
- Analisis automatizado de documentos con OCR: el modelo mantiene el 100,1% de OCRBench (85,80 frente a 85,70) con un peso 2,62 veces menor, idoneo para pipelines de extraccion de texto de facturas, formularios y capturas.
- Comprension de graficos y tablas: ChartQA pasa de 75,48 a 76,20 (+0,72 puntos, un 101,0% de retencion), lo que hace util el modelo para resumir informes financieros o dashboards a partir de imagenes.
- Procesado de video con restricciones de memoria: la retencion del 99,2% en MVBench (63,79 frente a 64,28) permite integrar el modelo en sistemas de analisis de clips con menor huella de VRAM que la version bf16.
- Servicio conversacional multimodal de bajo coste energetico: la mejora documentada de 2,04 veces en tokens por julio y de un 70% en throughput con batch 64 lo hace adecuado para atencion al cliente o asistentes que atiendan tanto texto como imagenes.
- Despliegue en estaciones de trabajo con una sola GPU Blackwell: un checkpoint de 22,48 GiB puede cargarse en tarjetas de gama profesional con 32-48 GB (por ejemplo, RTX PRO 6000 Blackwell o DGX Spark GB10), permitiendo experimentacion local sin servidores dedicados.
- Validacion academica de tecnicas de compresion: el release sirve como punto de partida para reproducir el metodo de asignacion ΔKL por matriz y comparar frente a FP8 uniforme o cuantizacion por capa.

## Benchmarks y rendimiento

Resultados de la model card (precision en %, mismo stack vLLM 0.30.1rc1; la fila "This model" es la media de 3 semillas de calibracion):

| Benchmark | Gemma-4-31B-it bf16 | Este modelo (media 3 semillas) | Retencion |
|---|---|---|---|
| MMLU | 85,74 | 85,53 | 99,8% |
| AI2D | 86,76 | 86,43 | 99,6% |
| ChartQA | 75,48 | 76,20 | 101,0% |
| MMBench | 91,27 | 91,08 | 99,8% |
| MMMU | 73,33 | 72,00 | 98,2% |
| MMStar | 71,07 | 70,87 | 99,7% |
| OCRBench | 85,70 | 85,80 | 100,1% |
| MVBench (video) | 64,28 | 63,79 | 99,2% |

Datos adicionales reportados en la model card: la asignacion per-matrix ΔKL frente a FP8 solo en atencion supone una diferencia de −0,34 ± 0,02 puntos en MMLU y −0,24 ± 0,01 puntos en Vision-7, con un modelo 36,5 GiB mas pequeno y el doble de eficiencia energetica (2,04x tok/J). No se han publicado resultados de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,48 GiB de pesos en disco; a esa cifra hay que anadir KV cache, activaciones y overhead de vLLM. No se han publicado mediciones de VRAM de servicio.
- GPUs recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 nativos (GB200, B200, GB200 NVL, B300, RTX PRO 6000 Blackwell, DGX Spark GB10 y GeForce RTX 50-series). Todas las cifras de rendimiento se midieron en GB200.
- Compatibilidad con GPUs consumer: si en GPUs RTX 50-series (Blackwell), con 32 GB o mas de VRAM segun el overhead del servidor. En Hopper, Ada o Ampere no hay FP4 tensor cores nativos y el formato NVFP4 no se ejecutara a rendimiento nativo.
- Opciones de despliegue: vLLM ≥ 0.30.1 (`vllm-2026-Oct-02-nightly` o posterior) con la configuracion `VLLM_DISABLED_KERNELS=FlashInferFP8ScaledMMLinearKernel` para paridad de batch en FP8 CUTLASS. Libreria transformers para carga estandar. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica +65% en decodificacion de flujo simple, +70% en throughput con batch 64 y 2,04 veces tokens por julio respecto al modelo base, medidos en GB200. No se publican latencias absolutas en milisegundos ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| TranNhiem-DeepCompression-Gemma4-31B-it | 31B denso | No disponible | NVFP4 W4A4 + FP8 W8A8, 22,48 GiB | apache-2.0 | Requiere Blackwell y vLLM ≥ 0.30.1 |
| google/gemma-4-31B-it (base) | 31B denso | No disponible | bf16, 59,0 GiB | apache-2.0 (enlazada) | Modelo de referencia; mayor huella y menor eficiencia energetica |
| Otros cuantizados de Gemma-4-31B | 31B denso | No disponible | No disponible | No disponible | No se han encontrado en la informacion proporcionada |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- Dependencia de hardware Blackwell: el formato NVFP4 W4A4 solo se ejecuta de forma nativa en GPUs Blackwell; en Hopper, Ada o Ampere no hay Tensor Cores FP4 y el modelo no podra servirse con su configuracion prevista.
- Requisito estricto de version de vLLM: la model card exige vLLM ≥ 0.30.1 y la variable de entorno `VLLM_DISABLED_KERNELS=FlashInferFP8ScaledMMLinearKernel` para paridad de batch FP8; fuera de ese stack el rendimiento o la correccion pueden variar.
- Tolerancias de precision: la cuantizacion reduce MMMU un 1,8% (73,33 a 72,00) y MMLU un 0,2%; en tareas muy sensibles a precision numerica conviene validar la calidad frente al modelo bf16.
- Sesgos: heredados del modelo base Gemma-4-31B-it; la model card no documenta evaluaciones especificas de sesgo.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el modelo es una version cuantizada, por lo que la model card no aporta controles adicionales.
- Idiomas: los idiomas soportados no estan disponibles en la informacion proporcionada; la cobertura multilingue debe verificarse con el modelo base.
- Licencia: declarada apache-2.0 pero enlazada a la licencia del modelo base google/gemma-4-31B-it, que puede imponer condiciones adicionales que conviene revisar antes de un uso comercial.
- Estado del repositorio: 0,0 GB de tamano y 0 descargas en el momento de consulta; verificar que los shards estan completos antes de descargar en produccion.
- Longitud de contexto no disponible: no se puede confirmar si la cuantizacion afecta a la ventana de contexto maxima del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Gemma4-31B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia enlazada por el autor: https://huggingface.co/google/gemma-4-31B-it/blob/main/LICENSE
- Coleccion Collaborative Deep Compression Models: https://huggingface.co/collections/trannhiem/collaborative-deep-compression-models
- Paper: *Collaborative Deep Compression for Foundation Models* (enlace no disponible; la model card indica que estara disponible proximamente)
