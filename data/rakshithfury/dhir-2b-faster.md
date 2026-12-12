# RakshithFury/dhir-2b-faster

## Resumen

Dhir-2B Faster es una variante optimizada del modelo zenteiq-ai/Dhir-2B, un modelo de generacion de texto de 2.030 millones de parametros orientado a idiomas indicos y al ingles. Lo desarrolla RakshithFury como un ejercicio de optimizacion de inferencia sobre GPU Blackwell (arquitectura sm_120), concretamente sobre una NVIDIA GeForce RTX 5070 Ti. El modelo mantiene los pesos originales sin modificar en bfloat16 y anade kernels personalizados en CUDA C++ y Triton, junto con un motor de inferencia propio.

El problema que aborda es el cuello de botella de rendimiento del checkpoint oficial en GPUs Blackwell: la implementacion estandar de Hugging Face lanza mas de 1.700 operaciones pequenas por token, lo que deja la GPU infrautilizada entre lanzamientos. La propuesta fusiona operaciones (RMSNorm con residual, QK-RMSNorm con RoPE y escritura de cache KV, atencion con Split-KV Flash-Decoding) y reduce el numero de lanzamientos a unas 250 por token, con una mejora de hasta 4x en decodificacion y 6,10x a 16K de contexto.

Es relevante ahora porque demuestra como escribir kernels especificos para una arquitectura de GPU nueva puede multiplicar el rendimiento de un modelo pequeno sin recurrir a cuantizacion, manteniendo la precision nativa BF16. El modelo base cubre once idiomas (ingles e idiomas indicos) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en zenteiq-ai/Dhir-2B), con kernels personalizados CUDA sm_120 y Triton |
| Parametros totales | 2.030.167.040 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens en las pruebas de rendimiento (16K) |
| Tipos de cuantizacion | No disponible; el repositorio se distribuye en bfloat16 de precision completa |
| Idiomas soportados | Ingles, hindi, guyaratí, bengali, kannada, malayalam, marati, oriya, punyabi, tamil, telugu |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), con codigo personalizado (custom_code) para transformers |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 2.030 millones de parametros heredado de zenteiq-ai/Dhir-2B. La model card del repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. Lo que si se describe con precision es la capa de optimizacion anadida: kernels CUDA C++ para sm_120 que cubren RMSNorm fusionada con suma residual, QK-RMSNorm por cabeza fusionada con RoPE, transposicion y escritura en cache KV, y atencion de decodificacion con Split-KV Flash-Decoding de 128 bits y medio warp.

En prefill se usa un kernel Triton con tiling autotuneado para Blackwell, softmax en linea e indexacion GQA nativa 2:1 sin repeat_kv. El motor mantiene una cache KV preasignada que elimina las copias de torch.cat, y se combinan kernels fusionados de normalizacion, RoPE y SwiGLU. El resultado medido: reduccion de lanzamientos de kernel de mas de 1.700 a unas 250 por token, utilizacion de GPU por encima del 95 % y un aumento del 40 % en potencia consumida como indicador de mayor uso de nucleos de computo. Todo se compara estrictamente en modo Eager contra Eager y sin cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y diez idiomas indicos.
- Razonamiento y respuesta multi-turno en el marco de un modelo de 2B parametros.
- Procesamiento de contexto largo: las pruebas cubren secuencias de hasta 16.384 tokens.
- Inferencia a precision completa BF16 sin degradacion por cuantizacion.
- Aceleracion especifica en GPU Blackwell mediante kernels CUDA y Triton personalizados.
- Compatibilidad con la libreria transformers mediante codigo personalizado (custom_code).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia conversacional multilingue en indico: el modelo puede mantener dialogos multi-turno en hindi, tamil, telugu, bengali y otros idiomas indicos, lo que lo hace adecuado para chatbots de atencion al usuario en esos mercados.
- Generacion de texto a gran volumen en servidores con GPU Blackwell: con 169,7 tokens/s en decodificacion a contexto corto y 119,5 tokens/s a 16K, es viable para pipelines de generacion masiva por lotes.
- Procesamiento de documentos largos en indico: la ventana de 16K tokens permite resumir o extraer informacion de articulos, contratos o informes extensos en varios idiomas indicos.
- Traduccion y localizacion entre ingles e idiomas indicos: el soporte nativo de once idiomas lo hace util para adaptar contenido sin modelos auxiliares.
- Investigacion en optimizacion de kernels: el repositorio incluye las trazas del PyTorch Profiler y los kernels, por lo que sirve como referencia para estudiar fusion de operaciones y atencion Split-KV en sm_120.
- Despliegue en estaciones de trabajo con RTX 5070 Ti: el modelo cabe en una GPU de consumo de gama alta y el motor propio reduce la latencia de primera respuesta (TTFT de 23,92 ms para 512 tokens de prompt).
- Prototipado de aplicaciones de bajo coste: al ser un modelo de 2B en BF16 (unos 4,1 GB de pesos), permite iterar rapidamente en una sola GPU sin infraestructura de servidor.

## Benchmarks y rendimiento

Decodificacion (B=1, Eager frente a Eager, medido en RTX 5070 Ti):

| Longitud de secuencia | HF Eager base | Dhir-2B Faster | Mejora | Utilizacion GPU |
|---|---:|---:|---:|---:|
| 128 | 23,57 ms (42,4 t/s) | 5,89 ms (169,7 t/s) | 4,00x | 57,1 % a 95,6 % |
| 512 | 23,44 ms (42,7 t/s) | 5,92 ms (168,9 t/s) | 3,96x | 57,8 % a 96,1 % |
| 2.048 | 23,27 ms (43,0 t/s) | 6,29 ms (159,0 t/s) | 3,70x | 73,7 % a 96,4 % |
| 8.192 | 32,32 ms (30,9 t/s) | 7,28 ms (137,4 t/s) | 4,44x | 87,9 % a 96,6 % |
| 16.300 | 51,02 ms (19,6 t/s) | 8,37 ms (119,5 t/s) | 6,10x | 89,6 % a 97,3 % |

Prefill (TTFT, B=1):

| Longitud de prompt | Base (SDPA) | Dhir-2B Faster | Mejora | Throughput |
|---|---:|---:|---:|---:|
| 512 | 34,12 ms | 23,92 ms | 1,43x | 21.408 tok/s |
| 2.048 | 127,99 ms | 95,56 ms | 1,34x | 21.431 tok/s |
| 8.192 | 699,95 ms | 441,52 ms | 1,59x | 18.554 tok/s |
| 16.384 | 1.832,07 ms | 1.051,96 ms | 1,74x | 15.575 tok/s |

Generacion completa de 128 tokens: 3,00 s a 0,76 s (3,97x). Decodificacion de un token: 1,58x mas rapida que torch.compile. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 suman unos 4,1 GB; con cache KV para 16K tokens y overhead del runtime, se recomienda al menos 8 GB de VRAM.
- GPU objetivo principal: NVIDIA RTX 5070 Ti (Blackwell, sm_120), donde se midieron todos los benchmarks.
- Los kernels CUDA estan compilados para sm_120; en GPUs anteriores (Ampere, Ada) o en H100/A100 no se garantiza la aceleracion y habria que recompilar.
- Cabe en GPU de consumo: si, en la RTX 5070 Ti y presumiblemente en otras Blackwell de gama alta con suficiente VRAM.
- Opciones de despliegue: transformers con custom_code y el motor de inferencia incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 5,89 ms por token a contexto 128 y 8,37 ms a 16K; TTFT de 23,92 ms con prompt de 512 tokens.
- Throughput medido: hasta 169,7 tokens/s en decodificacion y 21.431 tokens/s en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| RakshithFury/dhir-2b-faster | 2,03B | 16K probado | Apache 2.0 | Optimizacion de kernels en Blackwell |
| zenteiq-ai/Dhir-2B | 2,03B | No disponible | Apache 2.0 | Modelo base multilingue indico |
| Gemma 2 2B | 2,6B | 8K | Gemma | Modelo generalista de Google |
| Qwen2.5 1.5B | 1,5B | 32K | Apache 2.0 | Modelo generalista multilingue |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo con estas alternativas; la comparacion disponible se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion para este modelo en la informacion disponible.
- Al ser un modelo de 2B parametros, su capacidad de razonamiento complejo y de codigo es limitada frente a modelos mayores.
- La aceleracion esta ligada a la arquitectura Blackwell (sm_120); en otras GPUs el rendimiento puede no mejorar o requerir recompilacion de los kernels.
- El repositorio incluye codigo personalizado (custom_code) que debe revisarse antes de ejecutarlo en produccion.
- No se documenta soporte para tool calling, agentes ni modalidades distintas del texto.
- El modelo base esta orientado a idiomas indicos e ingles; el rendimiento en castellano no esta evaluado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base zenteiq-ai/Dhir-2B antes de un uso comercial.
- Los datos de rendimiento proceden de un unico equipo y una unica GPU; no hay validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RakshithFury/dhir-2b-faster
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
