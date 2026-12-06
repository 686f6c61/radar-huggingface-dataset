# TensorFold/Ergo-TFQ-3.00

## Resumen

Ergo-TFQ-3.00 es una cuantizacion del modelo Amazon Ergo, un transformer MoE de gran escala desarrollado por Amazon FMR. El checkpoint original en BF16 ocupa 2,2 TB y contiene 1,1 billones de parametros totales con 55.000 millones activos, 64 capas, 256 expertos enrutados mas un experto compartido y una ventana de contexto de 1M tokens. TensorFold aplica su tecnica propietaria TFQ (TensorFold Quantization) en formato TFP6 v6 para reducir el modelo a 426,38 GiB, un 5,15x mas pequeno que BF16 y un 26,9% mas compacto que la release oficial MXFP4 de Amazon (583,1 GiB).

La innovacion principal es el uso de cuantizacion a 3,00 bits por peso de media exclusivamente en los expertos MoE enrutados, manteniendo el resto de tensores (embeddings, atencion, normas, capa densa 0, routers, expertos compartidos y lm_head) en BF16/F32 nativo. El formato TFP6 v6 es un esquema trellis signed-int8 de ALU pura sin tablas de busqueda (zero-LUT) con flag A8 y Hadamard, lo que permite aceleracion nativa en tensor cores INT8, Metal 4, CUDA y Vulkan.

El resultado es relevante porque permite ejecutar un modelo de 1,1T parametros en una unica estacion de trabajo con 512 GB de memoria unificada (Apple Silicon) o en un nodo de 8x80 GB (H100/A100), con margen para cache KV de contexto largo. Segun la model card, supera a la MXFP4 oficial de Amazon en divergencia KL para matematicas (-30,3%) y chat (-22,4%), con acuerdos Top-1 del 98,27% en codigo, 96,97% en matematicas y 95,23% en chat respecto al BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados + 1 compartido, 64 capas) |
| Parametros totales | 23.219.175.168 (segun safetensors del repo); la model card declara 1,1T totales en el modelo base |
| Parametros activos | 55B (segun model card del modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | TFP6 v6 (trellis signed-int8 zero-LUT, A8 + Hadamard) a 3,00 bpw medio en expertos MoE enrutados; resto en BF16/F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors con shards .tffp6 (63 shards MoE) + tensores BF16/F32 nativos |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer con arquitectura Mixture-of-Experts de 64 capas, 256 expertos enrutados mas un experto compartido, y 1,1 billones de parametros totales con 55.000 millones activos por token. La ventana de contexto alcanza 1M tokens. La model card no detalla la composicion exacta del dataset de preentrenamiento ni si se aplicaron fases de RLHF o DPO sobre el modelo base.

La cuantizacion de TensorFold emplea una calibracion secuencial por experto con Hessian-LDLQ-H y asignacion de precision mixta MCKP basada en ReLU²-Jacobian temperado. La tasa de bits por tensor varia entre 2,0 y 5,0 bpw: las capas de borde L01 y L63 se protegen a 3,50 bpw, mientras que las capas interiores L02..L62 usan 2,984 bpw, resultando en una media de 3,000 bpw. Se aplica propagacion Stage-2 de H_down desde el up_proj cuantizado de Stage-1 y un pulido de coordenadas en dos pasadas ponderado por Hessian (flags --polish, --polish-su, --polish-sv, --share-su-groups, --a8). La calibracion usa 393.216 tokens (384 x 1024) de prosa, codigo, matematicas y chat, disjuntos del conjunto de evaluacion. Los 63 shards MoE fueron verificados con XXH64 (63/63 OK).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens en el modelo base.
- Razonamiento y matematicas: la evaluacion incluye GSM8K y muestra Top-1 del 96,97% frente al BF16 de referencia.
- Generacion de codigo: Top-1 del 98,27% frente al BF16, con tag "coding" en el repo.
- Capacidades multilingues limitadas al ingles segun el campo language del repo.
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la informacion disponible.
- No se documenta soporte de vision, audio ni modo thinking en la informacion disponible.
- Compatibilidad de despliegue en Apple Silicon, CUDA y Vulkan gracias al formato INT8 nativo.

## Casos de uso

- Inferencia de gran escala en estacion de trabajo unica: con 426,38 GiB, el modelo cabe en una maquina Apple Silicon de 512 GB de memoria unificada dejando ~85 GiB para cache KV, lo que permite servir un modelo de 1,1T parametros sin cluster.
- Despliegue en nodo de 8x80 GB: en H100 o A100 con ~53,3 GiB por GPU, quedan ~213 GiB libres para cache KV de contexto largo y batching amplio, adecuado para servir APIs internas de chat y codigo.
- Asistencia de codigo en produccion: el alto acuerdo Top-1 en codigo (98,27%) y el tag "coding" lo hacen apto para autocompletado y generacion en IDE o pipelines de CI/CD, aunque requiere infraestructura de gran memoria.
- Razonamiento matematico asistido: el rendimiento en GSM8K y la mejora en KL de matematicas frente a MXFP4 lo posicionan para tutoria o resolucion de problemas paso a paso en ingles.
- Chat conversacional de contexto largo: la ventana de 1M tokens del modelo base permite procesar documentos extensos o historiales largos en una sola pasada.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de TFP6 v6 frente a MXFP4 en terminos de KL, Top-1 y perplejidad sobre un MoE de 1,1T.
- Evaluacion comparativa de hardware: util para medir throughput y latencia de un modelo masivo en Metal, CUDA y Vulkan con el mismo checkpoint.

## Benchmarks y rendimiento

Evaluacion sobre 65.472 tokens retenidos (64 x 1024, 16.368 por dominio) con log-probabilidades FP64 sobre vocabulario completo de 262.144:

| Modelo | Tamano disco | Cabe en 512 GB | KL global | Rev-KL | Top-1 global | Top-5 global | PPL global | Delta PPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Amazon-FMR/Ergo-bf16 (Gold) | 2.200 GiB | No | 0,000000 | 0,000000 | 100,00% | 100,00% | 2,94176 | - |
| Amazon-FMR/Ergo (MXFP4 oficial) | 583,1 GiB | No | 0,027034 | 0,028429 | 95,868% | 99,881% | 2,95855 | +0,571% |
| TensorFold/Ergo-TFQ-3.00 (TFP6 A8) | 426,38 GiB | Si | 0,0330 (A8) | no disponible | no disponible (global) | no disponible | no disponible | no disponible |

Acuerdos Top-1 por dominio del checkpoint TFQ frente a BF16: codigo 98,27%, matematicas 96,97%, chat 95,23%. Mejoras de KL frente a MXFP4 oficial: matematicas -30,3%, chat -22,4%. SNR de las capas enrutadas en calibracion: de 28,15 dB (L34, relRMSE 0,0391) a 44,18 dB (L01, relRMSE 0,0062). Los datos de KL global, Top-1 y PPL del checkpoint TFQ no aparecen completos en la informacion disponible.

## Requisitos de hardware

- VRAM/disco total requerido: 426,38 GiB (457,82 GB), compuesto por 378,84 GiB de shards MoE en TFP6 v6, 47,50 GiB de tensores BF16/F32 sin tocar y 36,5 MiB de tokenizer/config.
- Apple Silicon: cabe en una estacion con 512 GB de memoria unificada, con ~85 GiB libres para cache KV.
- GPUs de 80 GB: nodo de 6x80 GB u 8x80 GB (H100/A100), con ~53,3 GiB por GPU en el caso de 8 GPUs y ~213 GiB totales libres para KV.
- GPUs de 192 GB: nodo de 3x192 GB o 4x192 GB (MI300X/B200), con ~107-142 GiB por GPU y margen amplio para batch y contexto de 1M.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de 2-4 GPUs de 24-48 GB.
- Opciones de despliegue: el formato TFP6 v6 esta disenado para aceleracion nativa en tensor cores INT8, Metal 4, CUDA y Vulkan; el repo marca inference: false, por lo que se requiere el runtime de TensorFold (TFQ) para cargar los shards .tffp6. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Cabe en 512 GB | KL vs BF16 |
|---|---|---|---|---|---|---|
| Amazon-FMR/Ergo-bf16 | 1,1T totales / 55B activos | 1M | 2.200 GiB | amazon-ergo-open-weight-license | No | 0 (referencia) |
| Amazon-FMR/Ergo (MXFP4) | 1,1T totales / 55B activos | 1M | 583,1 GiB | amazon-ergo-open-weight-license | No | 0,027034 |
| TensorFold/Ergo-TFQ-3.00 | 1,1T totales / 55B activos | 1M | 426,38 GiB | amazon-ergo-open-weight-license | Si | 0,0330 (A8) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo language del repo; no se documentan capacidades multilingues.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion introduce divergencia adicional (KL global 0,0330 A8 frente a 0 del BF16).
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es necesario revisar LICENSE.md para confirmar condiciones de uso comercial, redistribucion y restricciones de despliegue.
- El repo marca inference: false; cargar los shards .tffp6 requiere el runtime de TensorFold, no compatible directamente con vLLM, llama.cpp, Ollama o TGI.
- El tag safetensors convive con shards .tffp6, pero no todos los tensores estan en safetensors estandar; los expertos MoE estan en formato propietario.
- El numero de parametros en safetensors (23.219.175.168) no coincide con los 1,1T declarados en la model card del base; probablemente refleja solo un subconjunto de tensores o un conteo parcial, lo que debe verificarse antes de planificar el despliegue.
- Requiere hardware de gama muy alta (512 GB unificados o 6-8 GPUs de 80 GB); no es viable en GPUs de consumo.
- No se documentan resultados completos de benchmarks estandar (MMLU, HumanEval, GSM8K en formato clasico) para el checkpoint cuantizado; los datos disponibles son de KL, Top-1 y PPL sobre tokens retenidos.
- El checkpoint fue creado en diciembre de 2026 y tiene pocas descargas (202) y likes (3); la validacion comunitaria es limitada.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Ergo-TFQ-3.00
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Release oficial MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento de Amazon Ergo: https://www.aboutamazon.com/amazon-ergo
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/Ergo-TFQ-3.00/blob/main/LICENSE.md
