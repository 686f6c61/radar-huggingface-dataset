# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 es una cuantizacion mixta NVFP4/FP8 del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. El modelo original es un transformer hibrido de tipo MoE (arquitectura `nemotron_h`, con capas Mamba-2 y atencion) con 30.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura A3B. La cuantizacion reduce el peso del repositorio de 65,827 GB en BF16 a 21,546 GB repartidos en 5 shards, manteniendo en BF16/FP32 las proyecciones de atencion, routers, embeddings, normas y `lm_head`.

El modelo resuelve el problema de desplegar un MoE de 30B en GPUs Hopper y Blackwell con requisitos de memoria mucho menores, sin perder apenas calidad: segun la model card, el modelo cuantizado obtiene una divergencia KL media de 0,027956 en WikiText-2, chat y texto retenido, con un 93,03 % de acuerdo top-1 frente a la referencia BF16. Es relevante ahora porque el formato NVFP4 de NVIDIA y ModelOpt se ha convertido en el estandar de facto para inferencia de baja precision en hardware Blackwell, y este repositorio ofrece una alternativa lista para vLLM con `--quantization modelopt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`nemotron_h`, con Mamba-2 y atencion) |
| Parametros totales | 30B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) y FP8 (W8A8/W8A16) mixtos; grupo-16 en expertos MoE y proyecciones Mamba-2 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (ModelOpt), 5 shards, 21,546 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h`, un diseno hibrido que combina capas de atencion con capas Mamba-2 (state space model) y una estructura MoE con expertos enrutados y compartidos. La cuantizacion de Xylolabs aplica FP4 de grupo 16 a los expertos MoE enrutados y compartidos y a la mayoria de proyecciones Mamba-2, mientras que las proyecciones de atencion, los routers, los embeddings, las normas y la cabeza `lm_head` permanecen en BF16 o FP32. Se ofrecen dos variantes de activacion: W4A16+W8A8 y W4A16+W8A16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card solo documenta el proceso de cuantizacion y las mediciones de fidelidad frente a la referencia BF16 en H200.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, sin datos especificos en la model card).
- Arquitectura MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un denso de 30B.
- Capas Mamba-2 para procesamiento eficiente de secuencias largas (longitud de contexto no disponible).
- Compatibilidad con `transformers` y con vLLM mediante `--quantization modelopt`.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat conversacional en produccion: con 21,546 GB de pesos y 3B parametros activos, el modelo cabe en una unica GPU H100 o B200 y puede servir peticiones concurrentes con vLLM usando `--quantization modelopt`, reduciendo coste por token frente a la version BF16 de 65,827 GB.
- Inferencia de bajo coste en hardware Blackwell: el formato NVFP4 aprovecha los tensor cores FP4 de las GPU B100/B200, multiplicando el throughput respecto a BF16 en la misma memoria.
- Despliegue en nodos con VRAM limitada: la reduccion de 65,827 GB a 21,546 GB permite ejecutar el modelo en GPUs de 24-48 GB en configuraciones de un solo nodo, algo inviable con el BF16 original.
- Generacion de codigo asistida en pipelines de desarrollo: el modelo puede integrarse en herramientas de autocompletado o revision de codigo con endpoints compatibles con la API de OpenAI.
- Procesamiento de documentos largos: las capas Mamba-2 del modelo base estan disenadas para secuencias extensas, lo que lo hace adecuado para resumen y extraccion sobre documentos largos (sujeto a la longitud de contexto real, no disponible).
- Experimentacion en investigacion: como variante cuantizada de referencia para estudiar el impacto de NVFP4/FP8 en modelos MoE hibridos, con metricas de divergencia KL publicadas frente a BF16.
- Evaluacion comparativa de cuantizaciones: el repositorio publica `accuracy-by-size.csv` y `BENCHMARKS.md`, utiles para comparar NVFP4 frente a GGUF Q4_K_M en el mismo modelo base.

## Benchmarks y rendimiento

Datos de fidelidad frente a la referencia BF16 medidos en NVIDIA H200 (PyTorch BF16):

| Quant | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16+W8A8 | 21,546 | 0,031067 | 0,023407 | 0,029395 | 0,027956 | 93,03 % | 30/33 + 7/7 |
| Xylolabs NVFP4 | W4A16+W8A16 | 21,546 | 0,027920 | 0,020941 | 0,025566 | 0,024809 | 93,39 % | no disponible |
| Stock llama.cpp Q4_K_M | GGUF | 25,431 | 0,026610 | 0,026080 | 0,029790 | 0,027493 | 93,31 % | 31/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad de la cuantizacion, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 21,546 GB en NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 24 GB para contextos cortos y 32-48 GB para contextos largos.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones), H100 y GPUs Blackwell (B100/B200), que son el objetivo del formato NVFP4. La model card indica servir con vLLM en Blackwell o Hopper.
- Cabe en consumer GPU: si, en GPUs de 24 GB o mas (RTX 4090, RTX 5090) siempre que el backend soporte NVFP4/ModelOpt; en GPUs sin soporte FP4 habria que recurrir a la variante GGUF Q4_K_M (25,431 GB).
- Opciones de despliegue: vLLM con `--quantization modelopt`; llama.cpp con la variante GGUF Q4_K_M; el repositorio incluye una guia en modelzoo.xylolabs.com.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Tamano | Licencia |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B-NVFP4 | 30B totales / 3B activos | no disponible | NVFP4 + FP8 | 21,546 GB | OpenMDW-1.1 |
| nvidia Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | BF16 | 65,827 GB | OpenMDW-1.1 |
| Nemotron-3.5-Lightning-30B-A3B GGUF Q4_K_M | 30B totales / 3B activos | no disponible | Q4_K_M | 25,431 GB | OpenMDW-1.1 |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia KL media de 0,027956 frente a BF16 y un 7 % de desacuerdo top-1; en tareas sensibles a la precision puede ser necesario validar con la variante W8A16 o con BF16.
- Requiere hardware con soporte NVFP4 (Hopper/Blackwell) y un backend compatible con ModelOpt; en GPUs mas antiguas o en CPUs no es directamente desplegable.
- La longitud de contexto, los idiomas soportados y las capacidades de tool calling o agentes no estan documentados en la model card; deben verificarse contra la model card del modelo base antes de usarlo en produccion.
- Licencia OpenMDW-1.1: es una licencia abierta con condiciones especificas; revisar LICENSE, NOTICE y MANIFEST antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; aplican los del modelo base.
- El repositorio tiene 303 descargas y 0 likes en el momento de la consulta, lo que indica un uso limitado y poca validacion comunitaria.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
