# superbolt-labs/Qwen4-35B-A3B-NVFP4

## Resumen

SuperBolt Qwen4-35B-A3B-NVFP4 es una cuantizacion en NVFP4 (FP4 con escalado de bloque, formato de NVIDIA ModelOpt) del modelo Qwen/Qwen4-35B-A3B, realizada por SuperBolt Labs y publicada el 16 de diciembre de 2026. El modelo base es un MoE hibrido (GDN, gated delta networks, mas atencion dispersa) de 35B parametros totales y 3B activos, con 40 capas y 1M de contexto nativo, orientado a tareas de imagen-texto a texto y conversacion.

La relevancia de esta ficha reside en que proporciona una version cuantizada a 4 bits (NVFP4) calibrada con Hessiano local, destinada a hardware Blackwell (SM120, SM121 y SM100) y ejecutable con Hyperflare, TensorRT-LLM o vLLM. La familia incluye cuatro perfiles de precision ajustados a tareas (`quality_w4a16`, `balanced_w4a8`, `speed_w4a4`, `autoquant_mixed`) con ocupacion en GPU de 22,67 a 28,0 GiB y una verificacion end-to-end frente a BF16 nativo mediante divergencia de Kullback-Leibler (KLD) en cinco dominios disjuntos: codigo, chat, contexto largo, matematicas y uso de herramientas.

El repo ocupa 109,3 GB (incluye todos los perfiles y artefactos), aunque cada perfil individual se distribuye en torno a 25 GB en disco. La licencia es Apache 2.0 y los pesos se publican en safetensors con la libreria transformers. No se publican datos de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible; la metrica de calidad reportada es la matriz KLD frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: GDN (gated delta networks) + atencion dispersa, 40 capas, 10 capas de atencion completa GQA |
| Parametros totales | 35B (indicado en el nombre y la model card) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M nativo (tope por peticion); desglose de KV a 256K–1M documentado en graficas |
| Tipos de cuantizacion | NVFP4 / FP4 con calibracion Hessiana local; perfiles `quality_w4a16`, `balanced_w4a8`, `speed_w4a4`, `autoquant_mixed` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; etiqueta `8-bit`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con capas GDN (gated delta networks, de tipo SSM/lineal) combinadas con atencion dispersa. Segun la model card, consta de 40 capas, de las cuales 10 son de atencion completa GQA y 30 son capas lineales/SSM con estado recurrente fijo. Esta distribucion reduce el coste del KV cache: las 10 capas de atencion completa consumen 10,00 KiB/token en FP8, 20,00 KiB/token en BF16 y 5,62 KiB/token en Q4_0, mientras que las 30 capas restantes no generan KV cache clasico.

La cuantizacion NHFP4 de SuperBolt Labs se realiza con NVIDIA ModelOpt y se refina mediante una tecnica propia de calibracion con Hessiano local y perfiles por tarea. El autor publica verificacion mediante KLD frente a BF16 nativo sobre 13.479 tokens de evaluacion disjuntos en cinco dominios (`coding`, `chat`, `long_context`, `math`, `tool_use`), con una matriz de resultados por rama. No se detalla el proceso de entrenamiento del modelo base (datos, tokens, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento de entradas imagen-texto (pipeline declarado, aunque no se detallan tareas de vision mas alla del tag).
- Uso de herramientas y function calling (etiqueta `tool_use`, verificacion KLD en dominio Tool).
- Razonamiento de varios pasos y contexto largo: admite hasta 1M de tokens nativos, con desglose de KV cache documentado para 256K–1M.
- Capacidad de codigo (dominio Coding verificado en KLD).
- Matematicas (dominio Math verificado en KLD).
- Contexto largo (dominio Long-Ctx verificado en KLD), con KV cache acotado por el diseno hibrido GDN.
- Compatible con endpoints (`endpoints_compatible` en tags).
- Perfiles de precision ajustados por carga de trabajo para equilibrar calidad y velocidad.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M de tokens de contexto y 10 capas de atencion completa, lo que permite retener historial extenso y documentacion de referencia por sesion con un KV cache contenido (10 KiB/token en FP8).
- Generacion de codigo en produccion: el perfil `quality_w4a16` mantiene una KLD de 0,0228 en el dominio de codigo frente a BF16, apto para pipelines CI/CD con asistencia de codigo y revisión automatica.
- Razonamiento con uso de herramientas (agentes): la verificacion en `tool_use` (KLD 0,0226 en el perfil de maxima calidad) y el soporte de function calling permiten integrar el modelo como planificador en flujos multi-paso.
- Procesamiento de documentos largos y contexto masivo: con 1M de contexto nativo y perfiles de KV FP8/FP4, es adecuado para resumen y busqueda sobre corpus extensos en una sola peticion.
- Asistentes expertos de matematicas: dominio Math verificado (KLD 0,0421 en `quality_w4a16`), util para tutoria o resolucion de ejercicios.
- Despliegue en servidores Blackwell de una sola GPU: con 22,67 GiB de VRAM ocupada en los perfiles de 25 GB y 1,51M tokens de KV disponibles en FP4 sobre 32 GB, permite alto batch y concurrencia en tarjetas de 32–48 GB.
- Evaluacion e investigacion de cuantizacion: la matriz KLD de cinco dominios y los perfiles `speed_w4a4`/`autoquant_mixed` sirven como referencia para estudiar el impacto de la cuantizacion FP4 en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La metrica reportada es la divergencia KLD frente a BF16 nativo (referencia PPL 3.827) sobre 13.479 tokens de evaluacion:

| Rama (perfil) | VRAM en GPU | Coding KLD | Tool KLD | Chat KLD | Math KLD | Long-Ctx KLD | KLD media | Top-1 | PPL | KV disponible (32G, FP8/FP4) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `main` (`quality_w4a16`) | 22,67 GiB | 0,0228 | 0,0226 | 0,0402 | 0,0421 | 0,0759 | 0,0427 | 92,91% | 3,829 | 8,1G (827K FP8 / 1,51M FP4) |
| `balanced_w4a8` | 22,67 GiB | 0,0217 | 0,0246 | 0,0446 | 0,0428 | 0,0814 | 0,0454 | 92,40% | 3,828 | 8,1G (827K FP8 / 1,51M FP4) |
| `speed_w4a4` | 22,67 GiB | 0,0333 | 0,0332 | 0,0634 | 0,0590 | 0,1220 | 0,0656 | 91,23% | 3,860 | 8,1G (827K FP8 / 1,51M FP4) |
| `autoquant_mixed` | 28,0 GiB | 0,0486 | 0,0476 | 0,0874 | 0,0720 | 0,1642 | 0,0883 | 89,23% | 3,813 | 2,8G (281K FP8 / 500K FP4) |

Notas de rendimiento publicadas por el autor: existen graficas de decodificacion y prefill single-stream en RTX 5090 con Flare v0.7.5, y de escalado de concurrencia de C=1 a C=16 en RTX 5090, aunque los valores numericos no se detallan en el texto de la ficha.

## Requisitos de hardware

- VRAM estimada en GPU: 22,67 GiB para los perfiles `quality_w4a16`, `balanced_w4a8` y `speed_w4a4`; 28,0 GiB para `autoquant_mixed` (sobre 32 GB quedan 8,1G y 2,8G de KV respectivamente).
- GPU objetivo: Blackwell SM120 / SM121 / SM100; las pruebas de rendimiento publicadas se realizaron en una RTX 5090.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y en tarjetas con 24 GB no cabe (los perfiles requieren mas de 22,67 GiB solo para pesos mas KV; no se garantiza en 24 GB).
- Opciones de despliegue: Hyperflare, TensorRT-LLM, vLLM (objetivo de esta coleccion), con recetas de despliegue en GitHub (`flare-nvfp4-5090.sh`). Existen otras colecciones del mismo autor para otros motores: GGUF (llama.cpp/Ollama/LM Studio), MXFP8 y EXL3 (ExLlamaV3/TabbyAPI).
- Latencia y throughput: graficas publicadas para RTX 5090 single-stream y concurrencia C=1–16; no se enumeran cifras concretas en el texto disponible.
- Contexto largo: el KV cache consume 10 KiB/token en FP8, 20 KiB/token en BF16 y 5,62 KiB/token en Q4_0 para las 10 capas de atencion completa; el tope nativo por peticion es de 1M tokens.

## Comparativa con modelos similares

No disponible para modelos comparables de la misma categoria. Se incluye como referencia la familia propia del autor para Qwen4-35B-A3B:

| Modelo | Motor objetivo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `superbolt-labs/Qwen4-35B-A3B-NVFP4` (este repo) | Hyperflare / TensorRT-LLM / vLLM | 25–28 GiB por perfil (4 perfiles) | Apache 2.0 | Hugging Face |
| `superbolt-labs/Qwen4-35B-A3B-GGUF` | llama.cpp / Ollama / LM Studio | 24,0–55,9 GiB segun cuantizacion | Apache 2.0 | Hugging Face |
| `superbolt-labs/Qwen4-35B-A3B-MXFP8` | Hyperflare / vLLM / SGLang | 76 GiB (W8A16) | Apache 2.0 | Hugging Face |
| `superbolt-labs/Qwen4-35B-A3B-EXL3` | ExLlamaV3 / TabbyAPI | 8,6–24,4 GiB segun bpw (2,00–6,00) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No se detallan sesgos conocidos del modelo base ni de la cuantizacion en la informacion disponible.
- Riesgo de alucinacion no evaluado en la model card; la verificacion se limita a KLD frente a BF16 y no a evaluacion de verdad factual.
- La cuantizacion introduce perdida de calidad: los perfiles `speed_w4a4` y `autoquant_mixed` muestran KLD media de 0,0656 y 0,0883 respectivamente frente a 0,0427 del perfil de calidad, lo que puede afectar a tareas sensibles.
- Restriccion de hardware: los perfiles NVFP4 estan pensados para Blackwell (SM120/SM121/SM100); el rendimiento y la correccion no estan garantizados en GPUs anteriores.
- La model card indica que el tope de contexto nativo por peticion es 1M, pero el texto se corta en la ficha original ("large"); el comportamiento en contextos muy largos con KLD mas alta (Long-Ctx KLD 0,0759) advertencia de degradacion creciente.
- La licencia Apache 2.0 del repo cubre la cuantizacion; el modelo base Qwen/Qwen4-35B-A3B debe verificarse por su cuenta, aunque se declara apache-2.0 en los tags.
- El recuento de parametros no esta verificado por la plataforma (aviso explicito de Hugging Face), por lo que el dato de 35B/3B debe tomarse como declarado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de la familia: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Recetas de despliegue en GitHub: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script de lanzamiento RTX 5090: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/flare-nvfp4-5090.sh
- Coleccion GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Coleccion MXFP8: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Coleccion EXL3: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
