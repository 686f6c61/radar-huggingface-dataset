# tanman24/Qwen3.8-27B-W3P2-GGUF

## Resumen

Qwen3.8-27B-W3P2-GGUF es una cuantizacion no lineal de 3 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario tanman24. Se ha disenado especificamente para GPUs AMD Radeon Instinct MI50 y MI60 (arquitectura gfx906) y para ejecutarse en llama.cpp, pero mantiene plena compatibilidad con llama.cpp estandar en CUDA, ROCm, Vulkan, Metal y CPU. El archivo ocupa 16,06 GB y emplea un esquema propietario denominado W3P2-g64 que almacena los pesos dentro de bloques GGML_TYPE_IQ4_NL con 8 niveles gaussianos y escalas compartidas por grupos de 64 en fp16, lo que da 3,25 bits por peso.

El modelo conserva la capa de prediccion multi-token (MTP) en blk.64, lo que permite decodificacion especulativa con llama-server y mejora el rendimiento en generacion autoregresiva. El autor reporta 41,24 tokens por segundo en un solo MI50 de 32 GB (tg128 @ d0) frente a 27,3 t/s con llama.cpp estandar en Q4_0, un incremento del 51,1 %.

Es relevante ahora porque propone una via de despliegue de un modelo de 27.320.697.856 parametros en hardware AMD economico de segunda mano (MI50 32 GB) con un presupuesto de memoria de 16,06 GB y margen de ~15 GB para contexto largo (32k-64k+). No se han publicado datos sobre idiomas soportados ni sobre la arquitectura interna del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; las etiquetas mencionan MTP (multi-token prediction) en blk.64 |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada por el autor; los benchmarks muestran ejecucion con -c 16384 y pruebas a d32768 |
| Tipos de cuantizacion | W3P2-g64 (3,25 bpw, subconjunto gaussiano de 8 niveles de IQ4_NL con escalas fp16 por grupo de 64); Q5_K en ssm_out; Q4_1 en 8 tensores ffn_down tempranos; Q6_K en output.weight; Q4_0 y Q8_0 (eh_proj) en la capa MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | GGUF (archivo Qwen3.8-27B-w3p2-g64.gguf, 16,06 GB) |

## Arquitectura y entrenamiento

La model card describe un proceso de cuantizacion GPTQ por capas con factorizacion de Cholesky en FP32, con 128 x 2048 ventanas de calibracion mixtas de Wiki/C4/codigo, act-order, 1 % de damping y busqueda de recorte de escalas por error cuadratico medio. Los 344 tensores de atencion, entrada de Gated DeltaNet y FFN se convierten a bloques GGML_TYPE_IQ4_NL que usan el subconjunto optimo de 8 niveles de la tabla de busqueda (indices [1,3,5,7,9,11,13,15], valores [-104,-65,-35,-10,+13,+38,+69,+113], SQNR de 14,58 dB) con escalas fp16 compartidas por cada 64 pesos. La capa MTP blk.64 se conserva en Q4_0 y Q8_0 para eh_proj.

Al no emplear enums personalizados de GGUF, el archivo se carga y ejecuta en llama.cpp estandar (CUDA, ROCm, Vulkan, Metal y CPU). En el motor especifico t24-llama (fork de llama.cpp), que detecta este subconjunto de 8 niveles al cargar, los tensores se reempaquetan en bloques planares de 3 bits (48 B / 128w) que Vega 20 decodifica en una instruccion mediante v_perm_b32, reduciendo el trafico de pesos desde HBM2 en un 28 % respecto a Q4_0 con salida greedy identica bit a bit. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base Qwen/Qwen3.8-27B (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en la model card).
- Desarrollo con llamada a herramientas y decodificacion multi-token mediante la capa MTP conservada en blk.64.
- Servicio compatible con OpenAI a traves de llama-server (-c 16384, --spec-type draft-mtp --draft-max 3).
- Ejecucion en llama.cpp estandar sin cambios en CUDA, ROCm, Vulkan, Metal y CPU.
- Aceleracion en gfx906 (AMD MI50/MI60) con t24-llama mediante el camino rapido planar v_perm_b32.
- Capacidades de vision, audio, razonamiento explicito o multilinguismo: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en servidores con AMD MI50 o MI60: el GGUF ocupa 16,06 GB y deja ~15 GB libres en un MI50 de 32 GB para cache KV y contexto largo; la model card documenta recetas de instalacion de TheRock ROCm 10.3 y ajuste de 200 W / -50 mV.
- Servicio de chat con contexto largo: llama-server con -c 16384 y --spec-type draft-mtp --draft-max 3 alcanza 56,8 t/s en codigo segun el autor, adecuado para asistentes tecnicos con historial extenso.
- Inferencia de bajo presupuesto de memoria: el formato W3P2-g64 permite cargar un modelo de 27.320.697.856 parametros en una sola GPU de gama profesional de segunda mano sin perder el camino de ejecucion estandar.
- Reproduccion de cargas en entornos heterogeneos: al ser GGUF valido en IQ4_NL, el mismo archivo puede ejecutarse en un portatil con Apple Metal, en un servidor CUDA o en un nodo ROCm sin reconversion.
- Generacion con decodificacion especulativa nativa: la capa MTP blk.64 permite usar borradores de 3 tokens en llama-server para ampliar el rendimiento de salida frente a la decodificacion clasica.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de perplejidad (WikiText-2 7,056 frente a 6,551 de referencia) y KLD (0,0749) que permiten medir la perdida de calidad frente a FP16 en un modelo de referencia.

## Benchmarks y rendimiento

| Dataset | PPL de referencia (FP16) | PPL con W3P2-g64 | KLD medio | Coincidencia Top-1 |
|---|---:|---:|---:|---:|
| WikiText-2 | 6,551 | 7,056 | 0,0749 | 88,78 % |
| Non-Wiki | 3,398 | 3,639 | 0,1655 | 86,02 % |

Velocidad medida en un unico AMD MI50 de 32 GB (200 W / -50 mV, TheRock ROCm 10.3, -fa on -ctk q4_0 -ctv q4_0):

| Benchmark | llama.cpp estandar (Q4_0) | sixvolts/furnace (Q4_0) | t24-llama (Q4_0) | t24-llama (W3P2-g64) | Mejora |
|---|---:|---:|---:|---:|---:|
| tg128 @ d0 | 27,3 t/s | 35,1 t/s | 37,6 t/s | 41,24 +/- 0,10 t/s | +51,1 % vs estandar / +17,5 % vs furnace |
| tg128 @ d8192 | — | — | 37,0 t/s | 40,15 t/s | — |
| tg128 @ d32768 | — | — | 35,4 t/s | 38,22 t/s | — |
| pp512 @ d0 | — | — | 330 t/s | 260 t/s | — |
| llama-server -c 16384, codigo (MTP d3) | — | — | — | 56,8 t/s | — |

No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: 16,06 GB (14,95 GiB) para los pesos; la model card calcula ~15 GB de HBM2 libre en un MI50 de 32 GB para cache KV y contexto de 32k-64k+.
- GPUs recomendadas: AMD Radeon Instinct MI50 32 GB y MI60 (gfx906) son el objetivo declarado; al ser GGUF compatible con llama.cpp estandar, funciona tambien en GPUs CUDA, Vulkan y Metal sin cambios.
- GPU de consumo: no se confirma compatibilidad con tarjetas de consumo en la informacion proporcionada; la cuantizacion de 3,25 bpw reduce fragmentacion de memoria y deberia caber en tarjetas con 24 GB o mas, pero no hay mediciones publicadas para esas tarjetas.
- Opciones de despliegue: llama.cpp (estandar, cualquier backend), t24-llama (fork optimizado para gfx906, MIT) y llama-server con MTP; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 41,24 t/s en tg128 @ d0, 40,15 t/s en d8192 y 38,22 t/s en d32768; 260 t/s en pp512; 56,8 t/s con llama-server y borrador MTP de 3 tokens en un MI50 monogpu.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3.8-27B (FP16/BF16) | 27.320.697.856 | No disponible | Apache 2.0 | Modelo base, referencia |
| Qwen3.8-27B-GGUF Q4_0 (llama.cpp estandar) | 27.320.697.856 | No disponible | Apache 2.0 | 27,3 t/s en MI50 (menor rendimiento) |
| Qwen3.8-27B W3P2-g64 (este modelo) | 27.320.697.856 | No disponible | Apache 2.0 | 41,24 t/s en MI50, PPL 7,056 en WikiText-2 |

No se dispone de datos de otros modelos de 27B o de otras cuantizaciones W3P2 comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos del modelo base: no hay informacion disponible en la model card sobre sesgos conocidos.
- Alucinacion: no se han publicado evaluaciones especificas; la cuantizacion a 3,25 bpw introduce una perdida medible (KLD 0,0749 en WikiText-2, coincidencia Top-1 88,78 %).
- Idiomas: la model card no declara el conjunto de idiomas soportados, por lo que no se puede garantizar rendimiento fuera del ingles.
- Licencia: Apache 2.0 heredada del modelo base; permite uso comercial siempre que se cumplan los terminos de la licencia y se mantenga la atribucion.
- Dependencias: las mejoras de velocidad de 51 % frente a llama.cpp estandar solo se alcanzan con el fork t24-llama y con la ruta de repack en gfx906; en resto de backends se ejecuta el camino IQ4_NL estandar.
- La calibracion GPTQ usa solo 128 x 2048 ventanas mixtas, por lo que el comportamiento en dominios muy alejados (matematicas, codigo especializado, lenguas minoritarias) puede degradarse mas que la media.
- El modelo base Qwen/Qwen3.8-27B no aporta datos publicos de contexto maximo ni de idiomas en la informacion disponible; conviene validar el contexto maximo real con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/tanman24/Qwen3.8-27B-W3P2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Recetas MI50: https://github.com/tannerbruhn/mi50-llm-recipes
- Especificacion del formato: https://github.com/tannerbruhn/mi50-llm-recipes/blob/main/docs/FORMAT.md
- Motor de inferencia t24-llama: https://github.com/tannerbruhn/t24-llama
- Plantilla GGUF de Unsloth: https://huggingface.co/unsloth
- Actualizaciones del autor: https://x.com/t24_lab
