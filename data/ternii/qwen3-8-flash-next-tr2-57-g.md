# Ternii/Qwen3.8-Flash-Next-TR2.57-G

## Resumen

Qwen3.8-Flash-Next TR2.57-G es una cuantizacion experimental del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario Ternii (Wai Chung) bajo la licencia Qwen Community 1.0. Se trata de una traduccion de pesos a ternario (trits, digitos de base 3) mediante una tecnica propia denominada TR Quantisation, con una media de 2,57 trits por peso y escalas de 16 bits por grupo. El objetivo es reducir el peso en memoria y acelerar la decodificacion sin reentrenar ni ajustar el modelo base: la arquitectura, el tokenizador y la plantilla de chat son los de Qwen.

El modelo base es un Mixture-of-Experts de aproximadamente 180.000 millones de parametros totales (125B con 6B activados, mas 51B de embedding n-gram y 4B de cabeza MTP, segun el desglose de Qwen). El repositorio contiene 40.165.408.163 parametros en safetensors y ocupa 104,3 GB, frente a los 132,73 GB del checkpoint NVFP4 de NVIDIA. La variante aqui descrita esta pensada para servirse con vLLM 0.32.0 y el plugin `tritq-qwen38`, en una unica DGX Spark de 128 GB.

Su relevancia actual es practica: demuestra que una cuantizacion ternaria calibrada con GPTQ puede igualar en precision a FP8 y NVFP4 en varias suites (GSM8K, HumanEval+, MBPP+, IFEval, MGSM, BFCL v4, LiveCodeBench) y, al mismo tiempo, duplicar el throughput de decodificacion respecto al checkpoint NVFP4 de NVIDIA en el mismo hardware. Es, sin embargo, un artefacto de investigacion con `inference: false` en la model card y sin soporte en llama.cpp para esta variante concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con embedding n-gram y cabeza de prediccion multi-token (MTP); pesos en ternario (TR Quantisation) |
| Parametros totales | 40.165.408.163 en safetensors (modelo base: ~180B segun desglose de Qwen: 125B con 6B activos + 51B embedding n-gram + 4B MTP) |
| Parametros activos | 6B (segun el desglose de Qwen para el modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 8192`) |
| Tipos de cuantizacion | Ternario (trits) con 2,57 trits por peso de media; rejilla simetrica de 9 o 27 niveles; escala de 16 bits por grupo; calibracion GPTQ; expertos enrutados a 3 trits (frecuentes) o 2 trits (resto) |
| Idiomas soportados | Ingles (`language: [en]`); el benchmark MGSM cubre 11 idiomas pero no se declaran como soportados |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | Safetensors (tensores trit empaquetados) + `ngram_tq27.bin` (tabla de embedding n-gram empaquetada a 3 trits por fila) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion estandar, enrutadores, pesos de hiper-conexion, normas y una cabeza MTP que se conservan en BF16 tal cual vienen del checkpoint de Qwen. La cuantizacion TR sustituye unicamente los pesos de las capas lineales por tensores trit empaquetados, con una escala de 16 bits por grupo. Los expertos enrutados se mantienen a dos profundidades segun la frecuencia de uso del router: los mas utilizados a 3 trits y el resto a 2 trits, lo que da la media de 2,57 trits por peso. Los codigos se calibran con GPTQ, sin reentrenamiento ni fine-tuning posterior.

La innovacion principal es la separacion de la tabla de embedding n-gram (`ngram_tq27.bin`, 51B de parametros) del resto del modelo: el runtime la lee desde el SSD en lugar de mantenerla en memoria, lo que permite que un modelo de ~180B quepa en una DGX Spark de 128 GB. El despliegue usa decodificacion especulativa con la cabeza MTP (6 tokens de borrador, umbral de confianza 0,7 y profundidad de fallback 3) y backend Triton para las capas MoE. No se documentan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); los datasets listados en los tags (OpenCodeInstruct, hendrycks_math, gsm8k, oasst2) parecen corresponder a la calibracion de la cuantizacion, no al entrenamiento original.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat de Qwen.
- Razonamiento matematico: 92,11 en GSM8K y 89,96 en MGSM (11 idiomas) segun los resultados publicados por el autor.
- Generacion de codigo: 92,07 en HumanEval+ y 79,10 en MBPP+; 64,54 en LiveCodeBench con modo thinking y 32k tokens.
- Function calling: 74,04 en BFCL v4.
- Seguimiento de instrucciones: 83,73 en IFEval (prompt strict).
- Modo thinking opcional, desactivable mediante `chat_template_kwargs` (`enable_thinking: false`); los benchmarks se ejecutaron con thinking desactivado salvo LiveCodeBench.
- Decodificacion especulativa con cabeza MTP integrada en el runtime.
- Capacidades multimodales: el encoder de vision ha sido eliminado en este repositorio; solo texto.
- Capacidades de agente multi-paso: no documentadas explicitamente en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de ~180B en hardware de un solo nodo: la tabla n-gram leida desde SSD y los pesos ternarios permiten servir el modelo en una DGX Spark de 128 GB, algo inviable con el checkpoint BF16 o FP8 original.
- Inferencia de bajada latencia en ingles: con 84,3 tokens/s por usuario y 95,2 tokens/s agregados con 6 usuarios, es adecuado para asistentes interactivos donde el coste por token importa.
- Generacion de codigo en pipelines internos: los resultados en HumanEval+ (92,07) y MBPP+ (79,10) lo hacen util para autocompletado y generacion de tests en entornos con GPU limitada.
- Razonamiento matematico multilingue: MGSM a 89,96 en 11 idiomas permite usarlo en tutoria o resolucion de problemas, aunque la model card solo declara ingles como idioma soportado.
- Function calling en agentes: BFCL v4 a 74,04 permite integrarlo como backend de herramientas en flujos con llamadas a APIs, siempre que se valide el comportamiento en produccion.
- Evaluacion e investigacion en cuantizacion: sirve como referencia reproducible para comparar tecnicas ternarias frente a FP8 y NVFP4 en el mismo hardware y con las mismas suites.
- Experimentacion con decodificacion especulativa MTP: el runtime expone configuracion de `num_speculative_tokens`, umbral de confianza y profundidad de fallback, util para estudiar el equilibrio latencia/calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor (medias de dos servidores donde se ejecutaron dos; thinking desactivado salvo LiveCodeBench):

| Suite | TR2.57-G | NVIDIA NVFP4 | Qwen FP8 (original) |
|---|---|---|---|
| GSM8K (1.319, 8 peticiones en vuelo) | 92,11 | 91,85 | 91,96 |
| HumanEval+ | 92,07 | 93,90 | 92,68 |
| MBPP+ | 79,10 | 78,84 | 79,10 |
| IFEval (prompt strict) | 83,73 | 84,84 | no ejecutado |
| MGSM (11 idiomas) | 89,96 | 89,13 | no ejecutado |
| BFCL v4 function calling | 74,04 | 72,20 | no ejecutado |
| LiveCodeBench (thinking, 32k, 454) | 64,54 | 61,45 | 64,98 |

Rendimiento y tamano:

| Metrica | TR2.57-G | NVIDIA NVFP4 | Receta NVFP4 de la comunidad |
|---|---|---|---|
| Pesos en GPU (con cabeza MTP) | 63,84 GiB | 75,63 GiB | 73,51 GiB |
| Descarga | 104,35 GB | 132,73 GB | no disponible |
| Decodificacion, 1 usuario (tokens/s) | 84,3 | 40,5 | 71,9 |
| Decodificacion, 6 usuarios (tokens/s totales) | 95,2 | 62,0 | 85,2 |
| Procesamiento de prompt | no comparado | no comparado | no comparado |

El autor advierte que "sin diferencia significativa" no equivale a igualdad: con estos tamanos de test, una diferencia de 2-3 puntos en HumanEval+ o LiveCodeBench no seria detectable. La velocidad se midio solo con prompts en ingles y el checkpoint de NVIDIA se ejecuto sin ajustar, con su tabla n-gram leida mediante el lookup en disco del propio autor.

## Requisitos de hardware

- VRAM estimada: 63,84 GiB de pesos en GPU (incluida la cabeza MTP) mas cache KV; el ejemplo oficial reserva 10 GiB para KV cache (`--kv-cache-memory-bytes 10737418240`).
- GPU recomendada: NVIDIA DGX Spark de 128 GB (un servidor por instancia, `--tensor-parallel-size 1`). No se documenta soporte para A100, H100 ni RTX 4090 en la informacion proporcionada.
- GPU de consumo: no cabe en GPUs consumer convencionales por el tamano de pesos y la dependencia del runtime; la variante GGUF para Mac y llama.cpp es otro fichero distinto (todo a 3 trits) y experimental.
- Almacenamiento: es necesario mantener el modelo en un NVMe local, ya que la tabla n-gram se lee desde disco durante la inferencia.
- Despliegue: vLLM 0.32.0 con el plugin `tritq-qwen38` (imagen Docker `ghcr.io/ternii-ai/tritq-qwen38:0.3`); API compatible con OpenAI en `http://localhost:8000/v1`.
- Arranque: la primera ejecucion tarda 11-12 minutos por compilacion de kernels, salvo que se monte un directorio de cache.
- Throughput: 84,3 tokens/s con 1 usuario y 95,2 tokens/s totales con 6 usuarios en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next TR2.57-G | 40,2B en safetensors (base ~180B) | no disponible | qwen-community-1.0 | Safetensors trit + bin n-gram | Hugging Face, runtime propio |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~180B (6B activos) | no disponible | qwen-community-1.0 | Safetensors BF16 | Hugging Face |
| Checkpoint NVFP4 de NVIDIA (base Qwen3.8-Flash-Next) | ~180B (6B activos) | no disponible | qwen-community-1.0 | NVFP4 | Referenciado en la model card |
| Qwen FP8 (release oficial) | ~180B (6B activos) | no disponible | qwen-community-1.0 | FP8 | Referenciado en la model card |

En precision, las tres variantes cuantizadas se mantienen dentro del margen de ruido en las suites medidas; en tamano y velocidad, TR2.57-G ocupa un 16 % menos de VRAM y decodifica 2,08 veces mas rapido que el checkpoint NVFP4 de NVIDIA en el mismo hardware.

## Limitaciones y advertencias

- Modelo experimental: la model card marca `inference: false` y el autor lo describe como artefacto de investigacion; no hay garantia de soporte a largo plazo.
- Solo texto: el encoder de vision ha sido eliminado del repositorio.
- Idioma: solo se declara ingles; el resto de idiomas no estan garantizados aunque MGSM se evaluara en 11 idiomas.
- Dependencia de runtime propietario: requiere vLLM 0.32.0 con el plugin `tritq-qwen38`; no funciona en llama.cpp ni en Ollama para esta variante.
- Requiere NVMe local para la tabla n-gram; sin el, el modelo no puede servirse.
- Precaucion del propio autor: las diferencias de 2-3 puntos en HumanEval+ o LiveCodeBench no son detectables con los tamanos de test usados; "sin diferencia significativa" no implica igualdad.
- La velocidad se midio solo con prompts en ingles y el checkpoint NVFP4 de NVIDIA se ejecuto sin ajustar, lo que puede favorecer a TR en la comparacion.
- Procesamiento de prompt no comparado: no hay datos de latencia en prefill.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los del original.
- Licencia Qwen Community 1.0: conviene revisar las restricciones de uso comercial antes de desplegar en produccion.
- Primera ejecucion lenta (11-12 minutos) por compilacion de kernels.

## Enlaces

- Hugging Face: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.57-G
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime (plugin vLLM + Docker): https://github.com/ternii-ai/tritq-vllm
- Variante GGUF experimental: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR3-G-GGUF
- Imagen Docker: ghcr.io/ternii-ai/tritq-qwen38:0.3
