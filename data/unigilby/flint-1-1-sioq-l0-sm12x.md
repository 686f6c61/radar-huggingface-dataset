# unigilby/Flint-1.1-SiOQ-L0-sm12x

## Resumen

Flint-1.1-SiOQ-L0-sm12x es un contenedor de pesos cuantizados y empaquetados en formato SiOQ (Silicon-Optimized Quantization) del modelo RecursiveSI/flint-v1.1, un transformer de tipo mezcla de expertos (MoE) orientado a razonamiento y generacion de texto. Lo publica el usuario unigilby y deriva del checkpoint oficial flint-v1.1-nvfp4, que a su vez se empaqueta de forma sin perdida en este contenedor. No se trata de un modelo nuevo entrenado desde cero, sino de un reempaquetado optimizado para hardware NVIDIA Blackwell.

El objetivo del artefacto es maximizar el rendimiento en memoria y la fidelidad numerica sobre GPUs Blackwell, en concreto la DGX Spark GB10 (sm_121a, 128 GiB de memoria unificada). El contenedor emplea un formato de pesos con mmap de copia cero y precision mixta: 294 tensores en BF16 nativo (16.00 bpw) y 338 tensores en NVFP4 nativo (4.50 bpw), sumando 21.30 GiB en dos shards SIOQ0001. Incluye kernels de atencion especificos, cache KV Q8_g32 y un borrador especulativo emparejado para decodificacion especulativa.

Su relevancia actual radica en que demuestra un flujo completo de cuantizacion optimizada por ISA con paridad numerica verificada frente a una referencia FP32, y con metricas de rendimiento publicadas sobre hardware Blackwell (hasta 140.86 tok/s en decodificacion greedy con especulacion activada). Esta pensado para despliegues de inferencia de alta eficiencia en estaciones Blackwell, no para entornos generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base flint-v1.1); contenedor SiOQ con layout_abi NV_SM12X |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262144 tokens (configuracion de servido verificada); soporte de 250K en pruebas de aguja |
| Tipos de cuantizacion | Precision mixta: 294 tensores BF16 nativo (16.00 bpw) + 338 tensores NVFP4 nativo (4.50 bpw); cache KV Q8_g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SIOQ0001 (2 shards: model-00000.sioq 15.92 GiB, model-00001.sioq 5.37 GiB); 0 archivos .safetensors |

## Arquitectura y entrenamiento

El modelo base es RecursiveSI/flint-v1.1, un transformer de mezcla de expertos (MoE) con modo de razonamiento siempre activo (etiquetas think). El artefacto aqui descrito no reentrena el modelo: reempaqueta el checkpoint oficial flint-v1.1-nvfp4 en un contenedor SiOQ0001 con perfil L0_LOSSLESS, layout_abi NV_SM12X, tiles 16x8x64, 632 tensores y CRC32C de cabecera verificado. La receta de cuantizacion conserva exactamente los bits del upstream (0 bits perdidos), combinando capas en BF16 y capas en NVFP4 segun lo definido por el checkpoint original.

La innovacion tecnica principal esta en el stack de empaquetado y kernels: formato de pesos con mmap de copia cero, desquantizacion NVFP4 por hardware en sm_121a mediante la instruccion cvt.rn.f16x2.e4m3x2, cache KV Q8_g32 con FlashDecode, cache de prefijos .sioq-kv sobre NVMe con io_uring y O_DIRECT, y CUDA graphs. Ademas, se empareja criptograficamente con un borrador especulativo (Flint-DFlash2-SiOQ-5.2bpw-sm12x) mediante drafter_target_sha256, lo que permite decodificacion especulativa con paridad exacta de 0 bytes. El autor advierte de no compilar con --use_fast_math, ya que provoca deriva de logits en el prefill BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo think siempre activo (bloques de razonamiento antes de la respuesta final).
- Razonamiento matematico (suite GSM8K con 73/73 en items completados).
- Conocimiento general y respuesta a preguntas (MMLU con 52/62 en items completados).
- Seguimiento de instrucciones (14/14 en items completados de la suite de instrucciones).
- Contexto largo (8/8 en pruebas de contexto largo; 3/3 needles a 250K).
- Tool calling / function calling estructurado (0/20 errores de sintaxis, 19/20 argumentos exactos en la suite de 20 casos).
- Decodificacion especulativa mediante borrador emparejado (DFlash2), con paridad greedy exacta.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia de razonamiento en estaciones Blackwell: el contenedor esta disenado para DGX Spark GB10 y GPUs sm_12x, con carga en frio de 7.26 s y decodificacion de 110 tok/s a T=1.0; adecuado para asistentes locales con razonamiento always-on.
- Servicio de chat de baja latencia con contexto largo: con 262144 tokens de contexto y cache de prefijos .sioq-kv (recarga en 14.84 ms, 69.5x de mejora en TTFT), resulta util para conversaciones con documentos extensos o historiales largos.
- Automatizacion de tool calling: la suite de 20 casos con 0 errores de sintaxis y 19/20 argumentos exactos lo hace apto para pipelines de agentes que invocan APIs estructuradas.
- Despliegue con decodificacion especulativa: emparejado con el borrador DFlash2-SiOQ, alcanza 140.86 tok/s en greedy con paridad exacta, util para entornos interactivos donde prima el throughput por usuario.
- Procesamiento batch concurrente: 209 tok/s con 4 asientos concurrentes distintos y 306 tok/s compartidos, adecuado para servidores multiusuario en una sola GPU.
- Evaluacion y validacion de cuantizacion: la paridad KL/Top-1 publicada (PP 0.004730, M1 0.014883, 100% de acuerdo Top-1) lo convierte en referencia para comparar stacks de cuantizacion NVFP4 frente a FP32.
- Razonamiento matematico y respuesta a preguntas en produccion interna: con 100% en GSM8K completado y 83.9% en MMLU completado, sirve para tareas de soporte analitico donde se tolera el modo think.

## Benchmarks y rendimiento

Medidos en NVIDIA DGX Spark GB10 (sm_121a, 128 GiB) con --ctx 262144 --seats 4 y borrador emparejado.

| Metrica | Resultado | Notas |
|---|---:|---|
| Decodificacion T=1.0 c=1 (codigo / chat) | 110.40 / 110.87 tok/s | 3 semillas, top_p=0.95, top_k=20 |
| Decodificacion greedy T=0 c=1 (especulacion on) | 140.86 tok/s | Paridad exacta 4/4; hasta 171.0 tok/s con VM=8 |
| Decodificacion greedy T=0 c=1 (especulacion off) | 103.8 tok/s | Media de 6 prompts |
| Decodificacion greedy T=0 c=4 (distintos / compartidos) | 209.0 / 306.0 tok/s | 4 asientos concurrentes |
| Prefill en frio pp2K / pp8K / pp32K | 3.847 / 3.493 / 2.557 tok/s | 250K: 3/3 needles PASS a 36.32 tok/s |
| Carga en frio del modelo | 7.26 s | mmap por chunks de 64 MiB |
| Recarga de prefijo NVMe .sioq-kv (4K) | 14.84 ms | 69.5x de mejora en TTFT |
| Suite de calidad de 228 items | 147/228 (64.5%) | 147/157 (93.6%) en items completados |
| GSM8K / MMLU / instrucciones / contexto largo | 73/100 / 52/100 / 14/20 / 8/8 | Completados: 73/73, 52/62, 14/14, 8/8 |
| Tool calling (20 casos) | 0/20 errores de sintaxis; 19/20 argumentos exactos | Verificacion con gramatica |
| Divergencia KL / acuerdo Top-1 | PP 0.004730 / M1 0.014883 / 100.0% | Frente a referencia FP32 en CPU, 49 capas |

## Requisitos de hardware

- VRAM/memoria: el contenedor ocupa 21.30 GiB en disco; en DGX Spark GB10 (128 GiB de memoria unificada) se sirve con contexto de 262144 tokens y 4 asientos.
- GPU objetivo: NVIDIA DGX Spark GB10 (sm_121a) y GPUs Blackwell sm_12x. No es compatible con arquitecturas anteriores sin recompilar kernels.
- Cabe en GPU de consumo: no disponible para Blackwell de consumo; el artefacto esta orientado a sm_12x y requiere el stack TensorFold/engines/flint_sioq.
- Despliegue: servidor propio gilby/TensorFold (rama sioq), modulo libflint_sioq.so compilado con gcc -O3 -std=c11 -fPIC y sin --use_fast_math; cache KV Q8_g32, CUDA graphs (VM=3..8), io_uring + O_DIRECT para prefijos.
- Latencia y throughput: 7.26 s de carga en frio; 110 tok/s a T=1.0; 140.86 tok/s greedy con especulacion; 36.32 tok/s a 250K de contexto.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el formato SIOQ0001 requiere el runtime TensorFold.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-1.1-SiOQ-L0-sm12x | no disponible (MoE) | 262144 | 110 tok/s T=1.0; 140.86 tok/s greedy con especulacion (GB10) | Apache 2.0 | Hugging Face (unigilby) |
| RecursiveSI/flint-v1.1 (base, BF16) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| RecursiveSI/flint-v1.1-nvfp4 (oficial) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| incoai/Flint-DFlash2 (borrador) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de razonamiento siempre activo: con un limite fijo de 512 tokens de finalizacion, 71 de 228 items de la suite de calidad quedaron truncados dentro de un bloque think sin cerrar y se puntuaron como fallo; en produccion hay que dimensionar el presupuesto de tokens de razonamiento.
- Dependencia de hardware muy especifica: requiere sm_121a / sm_12x y el runtime TensorFold; no es portable a GPUs Ampere, Ada ni a consolas de inferencia estandar.
- Compilar con --use_fast_math provoca deriva de logits en el prefill BF16; el autor lo desaconseja explicitamente.
- La decodificacion especulativa con maxima eficiencia exige el borrador emparejado criptograficamente (drafter_target_sha256); usar otro borrador puede romper la paridad exacta.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; la suite de calidad solo cubre GSM8K, MMLU, instrucciones y contexto largo.
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint nvfp4 de origen deben verificarse por separado.
- El contenedor no incluye archivos .safetensors; las herramientas estandar de Hugging Face (transformers, vLLM, llama.cpp) no podran cargarlo directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Flint-1.1-SiOQ-L0-sm12x
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Checkpoint nvfp4 oficial: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Borrador especulativo emparejado: https://huggingface.co/unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm12x
- Borrador alternativo: https://huggingface.co/incoai/Flint-DFlash2
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Repositorio sioq: https://github.com/gilby/sioq
