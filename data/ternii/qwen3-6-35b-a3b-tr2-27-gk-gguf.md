# Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF

## Resumen

Qwen3.6-35B-A3B-TR2.27-GK es una cuantizacion ternaria del modelo Qwen3.6-35B-A3B, publicada por Ternii (Wai Chung) en formato GGUF y pensada para ejecutarse con una bifurcacion parcheada de llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen, con 34.660.610.688 parametros totales y licencia Apache-2.0. La cuantizacion reduce el peso del repositorio a 16,64 GB, lo que permite ejecutar un modelo de casi 35.000 millones de parametros en equipos con 24 GB de memoria unificada, como Macs con Apple Silicon o un DGX Spark.

El esquema propietario "TR Quantisation" emplea codigos ternarios (trits) con una media de 2,27 trits por peso sobre los pesos traducidos. Los codigos se calibran con GPTQ y los escalares por grupo se ajustan a datos de calibracion. Esta version TR2.27-GK mejora la fidelidad respecto a la anterior TR2.25-G: la divergencia media (KLD) frente al original en Q8_0 baja de 0,176 a 0,087, la coincidencia del token superior sube del 79,7 % al 88,3 % y la perplejidad cae de 8,12 a 7,38 (frente a 7,06 del original), a cambio de solo 0,15 GB mas de tamano y una perdida de velocidad de decodificacion del 3 % en Mac y del 7 % en DGX Spark.

Su relevancia practica es doble: por un lado, demuestra que es posible comprimir un MoE de 35B hasta 16,6 GB con una degradacion de calidad moderada y medible; por otro, impone una dependencia estricta del runtime, ya que los tipos de tensor `TQ9_128` y `TQ27_128` no existen en llama.cpp upstream, de modo que ni las compilaciones estandar, ni LM Studio, ni Ollama pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ternaria TR Quantisation, 2,27 trits por peso de media; tipos de tensor `TQ9_128` y `TQ27_128`; cabecera de salida y algunos tensores no expertos a 3 trits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (no hay checkpoint vLLM de este fichero) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento: no hay reentrenamiento ni ajuste fino. Se parte del checkpoint original Qwen/Qwen3.6-35B-A3B (revision `995ad96e`), un transformer MoE del equipo Qwen, y se aplica el esquema TR Quantisation, que traduce los pesos a codigos ternarios. Los codigos se calibran con GPTQ (de ahi la letra G) y los escalares por grupo se ajustan a datos de calibracion (de ahi la letra K). En esta variante, la cabecera de salida y algunos tensores no expertos usan 3 trits en lugar de 2, mientras que los expertos enrutados mantienen el mismo numero de trits que en TR2.25-G.

El autor declara que el modelo base se entreno con datos que incluyen nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math y openai/gsm8k, aunque no se detalla el volumen de tokens ni la composicion completa del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el propio formato ternario con calibracion GPTQ y escalares ajustados, que permite una fidelidad notablemente superior a la de un esquema ternario ingenuo. El fichero es solo de texto: no incluye codificador de vision ni cabeza MTP, y la decodificacion especulativa se limita a n-gram drafting, ya que una cabeza MTP construida para este fichero solo aportaba un factor de 1,03 sobre n-gram en una prueba corta y no se publico.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Razonamiento matematico: los benchmarks GSM8K alcanzan el 90,90 % en DGX Spark con CUDA.
- Generacion de codigo: HumanEval+ del 92,68 % y MBPP+ del 90,21 % en las mismas condiciones.
- Uso como modelo de proposito general en tareas de instrucciones, dado que el modelo base se entreno con OpenCodeInstruct, hendrycks_math y gsm8k.
- Capacidades multilingues limitadas al ingles segun la model card.
- No dispone de vision, audio ni cabeza MTP.
- No se documenta soporte de tool calling ni de function calling en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local: con HumanEval+ del 92,68 % y MBPP+ del 90,21 %, el modelo puede autocompletar funciones, generar tests y explicar codigo en un portatil Mac con 24 GB o mas, sin enviar codigo a la nube.
- Razonamiento matematico y resolucion de problemas: su 90,90 % en GSM8K lo hace util para tutoria automatica de matematicas o para verificar calculos en pipelines internos, ejecutandose integramente en el puesto de trabajo.
- Prototipado de agentes conversacionales en ingles: al ser un MoE de 35B comprimido a 16,6 GB, permite iterar sobre prompts y flujos multi-turno en hardware de consumo antes de desplegar en infraestructura mayor.
- Procesamiento de documentacion tecnica: generacion de resumenes, extraccion de fragmentos y reescritura de textos en ingles sobre corpus locales, con la ventaja de que los datos no salen del equipo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de esquemas ternarios frente a Q4_K_M en terminos de KLD, perplejidad y coincidencia de token superior, gracias a las metricas publicadas.
- Despliegue en un DGX Spark para inferencia de un solo usuario: el autor reporta 80,4 tokens/s de decodificacion y 1.977 tokens/s de procesamiento de prompt de 512 tokens, suficiente para uso interactivo en escritorio.
- Entornos con restricciones de memoria: en un Mac de 16 GB funciona con la cache de expertos de 8.400 MiB a unos 38 tokens/s, lo que permite ejecutar un modelo de 35B en un MacBook Air M5 de 16 GB.

## Benchmarks y rendimiento

| Metrica | TR2.27-GK (este fichero) | TR2.25-G | Q4_K_M (referencia) |
|---|---|---|---|
| Tamano del fichero | 16,64 GB | 16,49 GB | 21,17 GB (propio) / 20,54 GB (ggml-org) |
| KLD media frente a Q8_0 (menor es mejor) | 0,087 | 0,176 | 0,046 |
| Coincidencia de token superior con el original | 88,3 % | 79,7 % | 90,9 % |
| Perplejidad (original Q8_0: 7,06) | 7,38 | 8,12 | 7,06 |
| GSM8K (DGX Spark, CUDA, r5) | 90,90 % | 90,37 % | no medido |
| HumanEval+ (DGX Spark, CUDA, r5) | 92,68 % | 92,07 % | no medido |
| MBPP+ (DGX Spark, CUDA, r5) | 90,21 % | 91,27 % | no medido |
| Decodificacion, tokens/s, Mac M5 Max (Metal) | 131,1 | 134,5 | 111,6 (ggml-org) |
| Decodificacion, tokens/s, DGX Spark (CUDA) | 80,4 | 86,6 | 70,1 (ggml-org) |
| Procesamiento de prompt, tokens/s, Mac M5 Max (512 tokens) | 2.525 | 2.543 | 3.408 (ggml-org) |
| Procesamiento de prompt, tokens/s, DGX Spark (512 tokens) | 1.977 | 1.995 | 2.744 (ggml-org) |

Las cifras de KLD, perplejidad y coincidencia de token se midieron con 10 fragmentos de 512 tokens de WikiText-2 frente al modelo original en Q8_0, usando `llama-perplexity` en la CPU de un M5 Max. Las cifras de velocidad y precision se midieron con la release r5 del runtime parcheado, sin modificar. En DGX Spark, la release r6 decodifica este fichero a 87,7 tokens/s frente a 79,7 con r5 (factor 1,10, misma salida) y lee prompts de 512 tokens a 2.134 frente a 2.000 (factor 1,07), aunque su nueva ruta de prompt cambia las salidas (`GGML_CUDA_TQ_MM_V2=1` recupera las de r5).

## Requisitos de hardware

- VRAM o memoria unificada estimada: 16,64 GB de pesos; en un Mac de 24 GB cabe completamente en memoria con 4k de contexto y deja unos 0,19 GB libres.
- Mac de 16 GB: funciona con la cache de expertos de 8.400 MiB, a unos 38 tokens/s en un MacBook Air M5 de 16 GB, con 0,15 GB adicionales de memoria wired.
- GPU recomendadas: DGX Spark (GB10) con CUDA, y Apple Silicon con Metal (probado en M5 Max). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos de ejecucion en RTX 4090 u otras GPU consumer; el runtime solo se ha probado en Metal, CPU Arm y CUDA sobre DGX Spark.
- Opciones de despliegue: exclusivamente la bifurcacion parcheada de llama.cpp del autor (serie de parches sobre ggml-org/llama.cpp en el commit `ff5a233`), con binarios precompilados llama.cpp-tr-b11721-r7 para macOS arm64 (Metal) y Linux arm64 (CPU y CUDA para DGX Spark). No funciona en compilaciones estandar de llama.cpp, LM Studio ni Ollama.
- Latencia y throughput: 131,1 tokens/s de decodificacion en Mac M5 Max y 80,4 tokens/s en DGX Spark; 2.525 y 1.977 tokens/s de procesamiento de prompt de 512 tokens respectivamente.
- En CUDA, la ruta de prompt con tensor cores cambia las salidas; se desactiva con `GGML_CUDA_TQ_MM=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente al original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TR2.27-GK (este fichero) | 34,66 B (MoE) | no disponible | KLD 0,087; perplejidad 7,38; 88,3 % token superior | apache-2.0 | GGUF con runtime parcheado |
| TR2.25-G | 34,66 B (MoE) | no disponible | KLD 0,176; perplejidad 8,12; 79,7 % token superior | apache-2.0 | GGUF con runtime parcheado, instalador de una linea y checkpoint vLLM |
| Q4_K_M del mismo base | 34,66 B (MoE) | no disponible | KLD 0,046; perplejidad 7,06; 90,9 % token superior | apache-2.0 | GGUF estandar, compatible con LM Studio y Ollama |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del runtime: los tipos de tensor `TQ9_128` y `TQ27_128` no existen en llama.cpp upstream, por lo que las compilaciones estandar, LM Studio y Ollama no pueden cargar el fichero.
- Solo texto: no incluye codificador de vision ni cabeza MTP; la decodificacion especulativa se limita a n-gram drafting.
- Solo ingles: la model card declara unicamente el idioma en, sin datos de rendimiento en castellano ni en otros idiomas.
- Degradacion de calidad medible: la perplejidad sube de 7,06 (Q8_0) a 7,38 y la coincidencia de token superior con el original es del 88,3 %, inferior al 90,9 % de Q4_K_M.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada, pero es inherente a un modelo de lenguaje cuantizado; conviene validar salidas en produccion.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el runtime parcheado es una bifurcacion independiente cuyo mantenimiento y soporte no estan garantizados por el autor del modelo base.
- En CUDA, la ruta de prompt con tensor cores cambia las salidas; hay que fijar `GGML_CUDA_TQ_MM=0` si se requiere reproducibilidad.
- Las cifras de precision con la release r6 se midieron sobre TR2.25-G y Qwen3.8-Flash-Next, no sobre este fichero.
- No hay checkpoint vLLM de este fichero, lo que limita el despliegue en servidores de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Version anterior TR2.25-G: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF
- Runtime parcheado (repositorio): https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios precompilados llama.cpp-tr-b11721-r7: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r7
- Binarios precompilados llama.cpp-tr-b11721-r5: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r5
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
