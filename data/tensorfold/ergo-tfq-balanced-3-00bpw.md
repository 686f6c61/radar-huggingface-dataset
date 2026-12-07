# TensorFold/Ergo-TFQ-Balanced-3.00bpw

## Resumen

Ergo-TFQ-Balanced-3.00bpw es una cuantización del modelo Amazon Ergo, un transformer disperso (MoE) de gran escala desarrollado por Amazon FMR. El checkpoint original en BF16 ocupa 2,2 TB y contiene 1,1 billones de parametros totales con 55.000 millones activos, 64 capas, 256 expertos enrutados mas un experto compartido y una ventana de contexto de 1 millon de tokens. TensorFold aplica su propio esquema de cuantizacion (TFQ, formato TFP6 v6) para reducir el peso a 426,38 GiB, un 5,15x menos que BF16 y un 26,9% menos que la release oficial MXFP4 de Amazon.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 1,1T de parametros en una unica estacion de trabajo con 512 GB de memoria unificada (Apple Silicon) o en un nodo de 6-8 GPU de 80 GB, dejando espacio para cache KV. Segun el autor, supera a la MXFP4 oficial en divergencia KL en matematicas (-30,3%) y chat (-22,4%), con una concordancia Top-1 del 95,82% global frente al BF16 de referencia.

El modelo esta orientado a generacion de texto, codigo y conversacion, con licencia propietaria de pesos abiertos de Amazon. Solo se declara soporte para ingles. La cuantizacion preserva en BF16/F32 todos los tensores no pertenecientes a los expertos MoE (embeddings, atencion, normas, capa densa 0, routers, expertos compartidos y lm_head).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 64 capas, 256 expertos enrutados + 1 experto compartido |
| Parametros totales | 23.219.175.168 (segun safetensors del repo); 1,1 billones segun la model card del modelo base |
| Parametros activos | 55.000 millones (modelo base) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 nativo con Hadamard, FLAG_A8_HADAMARD), 3,00 bpw promedio en expertos MoE enrutados (2,0-5,0 bpw por tensor); tensores no-MoE en BF16/F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors + shards TFP6 (.tffp6), 63 shards MoE verificados con XXH64 |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer disperso con 64 capas y 256 expertos enrutados mas un experto compartido, con 1,1T de parametros totales y 55B activos por token. La ventana de contexto alcanza 1M de tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta ficha es el proceso de cuantizacion de TensorFold: calibracion secuencial por experto con Hessian-LDLQ-H y asignacion de precision mixta MCKP con ReLU²-Jacobian atemperado, en un rango de 2,0 a 5,0 bpw por tensor. Las capas de borde (L01 y L63) se protegen a 3,50 bpw y las interiores (L02-L62) a 2,984 bpw, dando un promedio de 3,000 bpw. Se aplica propagacion Stage-2 de H_down desde el up_proj cuantizado de Stage-1 y un pulido de coordenadas en dos pasadas ponderado por Hessian. La calibracion usa 393.216 tokens (384 x 1024) de prosa, codigo, matematicas y chat, disjuntos del conjunto de evaluacion. El formato TFP6 v6 elimina las tablas de busqueda (zero-LUT) para acelerar en tensor cores INT8 nativos de CUDA, Metal 4 y Vulkan.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 1M de tokens.
- Razonamiento y matematicas (evaluado sobre GSM8K en la validacion del autor).
- Generacion de codigo (evaluado sobre instrucciones en Python).
- Conversacion multi-turno (evaluado sobre UltraChat-200k).
- Soporte declarado de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede generar y revisar codigo Python con alta fidelidad respecto al BF16 (98,27% de concordancia Top-1 en el dominio Code), integrandose en pipelines de revision o CI/CD.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo gracias a la ventana de 1M tokens del modelo base, manteniendo el historial completo de la sesion.
- Analisis de documentos extensos: permite procesar contratos, informes o bases de codigo de cientos de miles de tokens en una sola pasada, sin truncar el contexto.
- Razonamiento matematico asistido: util para tutoria o resolucion de problemas tipo GSM8K, con una divergencia KL reducida frente a la MXFP4 oficial en el dominio Math.
- Despliegue en estacion de trabajo unica: investigadores con un equipo Apple Silicon de 512 GB pueden ejecutar un modelo de 1,1T de parametros localmente, con unos 85 GiB libres para cache KV.
- Servicio de inferencia en nodo multi-GPU: en un nodo de 8x80 GB (H100/A100) el checkpoint ocupa unos 53,3 GiB por GPU, dejando unos 213 GiB totales para cache KV y lotes grandes.
- Experimentacion con contexto de 1M tokens: en nodos de 3-4 GPU de 192 GB (B200/MI300X) hay margen amplio para lotes grandes y contexto completo.

## Benchmarks y rendimiento

Evaluacion del autor sobre 65.472 tokens estrictamente reservados (64 x 1024, 16.368 por dominio: WikiText-2, codigo Python, GSM8K y UltraChat-200k), con probabilidades FP64 sobre el vocabulario completo de 262.144 tokens frente al BF16 de referencia.

| Modelo | Tamano en disco | Cabe en 512 GB | KL global | Top-1 global | Top-5 global | PPL global | Delta PPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Amazon-FMR/Ergo-bf16 (referencia) | 2.200 GiB | No | 0,000000 | 100,00% | 100,00% | 2,94176 | — |
| Amazon-FMR/Ergo (MXFP4 oficial) | 583,1 GiB | No | 0,027034 | 95,868% | 99,881% | 2,95855 | +0,571% |
| TensorFold/Ergo-TFQ-3.00 | 426,38 GiB | Si | no disponible en el extracto | 95,82% | no disponible | no disponible | no disponible |

Datos adicionales aportados por el autor: KL retenido de 0,0330 (A8), mejora de KL en Math del -30,3% y en Chat del -22,4% frente a la MXFP4 oficial, y concordancia Top-1 por dominio del 98,27% (Code), 96,97% (Math) y 95,23% (Chat). El rango de SNR de las capas enrutadas va de 28,15 dB (L34, relRMSE 0,0391) a 44,18 dB (L01, relRMSE 0,0062).

## Requisitos de hardware

- VRAM estimada: 426,38 GiB en total (378,84 GiB de shards MoE TFP6 + 47,50 GiB de tensores no-MoE en BF16/F32 + 36,5 MiB de tokenizer y config).
- Estacion de trabajo unica: cabe en 512 GB de memoria unificada (Apple Silicon) con unos 85 GiB libres para cache KV.
- Nodo multi-GPU: 6x80 GB u 8x80 GB (H100/A100), con unos 53,3 GiB por GPU en el caso de 8 GPU.
- Nodos de memoria alta: 3x192 GB o 4x192 GB (B200/MI300X), con 107-142 GiB por GPU y margen amplio para lotes y contexto de 1M.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 24 GB) por el tamano del checkpoint.
- Opciones de despliegue: el autor menciona aceleracion nativa en tensor cores INT8 via CUDA, Metal 4 y Vulkan; no se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Cabe en 512 GB |
|---|---|---:|---:|---|---:|
| TensorFold/Ergo-TFQ-3.00 | 1,1T totales / 55B activos | 1M | 426,38 GiB | amazon-ergo-open-weight-license | Si |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T totales / 55B activos | 1M | 583,1 GiB | amazon-ergo-open-weight-license | No |
| Amazon-FMR/Ergo-bf16 | 1,1T totales / 55B activos | 1M | 2.200 GiB | amazon-ergo-open-weight-license | No |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion introduce una divergencia adicional respecto al BF16 (KL global no publicado en el extracto, KL retenido de 0,0330).
- Licencia propietaria de pesos abiertos de Amazon (amazon-ergo-open-weight-license); es necesario revisar LICENSE.md antes de cualquier uso comercial.
- El checkpoint requiere hardware de gama muy alta (512 GB de memoria unificada o 6-8 GPU de 80 GB); no es desplegable en GPU de consumo.
- El dato de parametros totales del repo safetensors (23,2 mil millones) no coincide con el del modelo base declarado (1,1 billones); conviene verificar la integridad del checkpoint antes de usarlo en produccion.
- La compatibilidad con frameworks de inferencia habituales (vLLM, llama.cpp, TGI) no esta documentada en la informacion disponible.
- El formato TFP6 v6 requiere soporte de tensor cores INT8 nativos; el rendimiento puede degradarse en hardware sin esa aceleracion.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Ergo-TFQ-Balanced-3.00bpw
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Release oficial MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento de Amazon Ergo: https://www.aboutamazon.com/amazon-ergo
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
