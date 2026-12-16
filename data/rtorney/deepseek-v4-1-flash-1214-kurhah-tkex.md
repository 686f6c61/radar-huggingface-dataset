# RTorney/DeepSeek-V4.1-Flash-1214-Kurhah-TKEX

## Resumen

DeepSeek-V4.1-Flash-1214-Kurhah-TKEX es una cuantizacion de los expertos enrutados (routed experts) del modelo MoE DeepSeek-V4.1-Flash-1214, publicada por el usuario RTorney (Ruben Torney) bajo el formato propietario TKEX0001 v2. No es un modelo entrenado desde cero, sino un conjunto de pesos cuantizados en permutacion RHT y TVQ disenados para ejecutarse en el motor de inferencia C++20/CUDA `kurhah-v2`, con soporte de decodificacion especulativa DSpark-5 Q8_0 y streaming multi-shard con `io_uring` O_DIRECT.

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE de 40 capas con 384 expertos enrutados por capa (15.360 expertos en total) y enrutamiento top-6. Esta cuantizacion separa las capas densas (8,52 GiB) y la tabla Engram N-gram (150,2 GiB, mapeada via NVMe) de los expertos enrutados, de modo que el usuario puede combinar cualquier GGUF base del modelo con los shards TKEX. Los metadatos del Hub indican 14.225.362.146 parametros de pesos completos y un tamano de repositorio de 47,7 GB.

Su relevancia radica en que permite ejecutar un modelo MoE de gran escala en estaciones de trabajo con 2x RTX 3090 o 4090 (48 GB de VRAM) mas 128 GB de RAM, con velocidades de decodificacion de 39,95 a 44,43 tok/s de media y picos de 59,74 tok/s, segun los datos del autor. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados por capa, top-6) |
| Parametros totales | 14.225.362.146 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TKEX0001 v2 (Permuted-RHT TVQ) en variantes HQ+ (139,52 GiB) y XL (174,32 GiB); DSpark-5 Q8_0 para el cabezal especulativo |
| Idiomas soportados | en, zh, fr, code |
| Licencia | MIT |
| Formato de pesos | GGUF (base) + TKEX0001 v2 multi-shard nativo (expertos enrutados) + CHRP (perfil de enrutamiento) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 40 capas y 384 expertos enrutados por capa, lo que suma 15.360 expertos con enrutamiento top-6. La cuantizacion TKEX0001 v2 aplica permutacion RHT (Randomized Hadamard Transform) y TVQ (Tensor Vector Quantization) exclusivamente a los expertos enrutados, manteniendo intactas las capas densas y la tabla Engram N-gram del modelo original.

El autor no detalla en la model card los datos de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO, ya que se trata de una cuantizacion y no de un entrenamiento. La innovacion tecnica destacable es el formato multi-shard nativo con `io_uring` O_DIRECT, que evita la concatenacion manual de ficheros y el espacio duplicado en disco, junto con el cabezal especulativo DSpark-5 Q8_0 (MTP) que aporta un 12-20% adicional de velocidad de decodificacion. El motor `kurhah-v2` implementa split dual-GPU S2 y streaming desde NVMe.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo no-thinking (`enable_thinking=False` en las evaluaciones del autor).
- Generacion de codigo: 96,34% en HumanEval-164 segun los datos del autor.
- Matematicas: 98,0% en GSM8K-200 y 77,0% en MATH-500-100.
- Salida estructurada en JSON (evaluada en el conjunto P4-12).
- Capacidades multilingues en ingles, chino y frances, ademas de codigo.
- Decodificacion especulativa opcional mediante el cabezal DSpark-5 Q8_0.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Generacion de codigo en produccion: con 96,34% en HumanEval-164 y soporte de salida JSON, el modelo puede integrarse en pipelines de generacion y validacion de codigo, aunque requiere el motor `kurhah-serve` y no es compatible con vLLM o llama.cpp estandar.
- Resolucion de problemas matematicos: el 98,0% en GSM8K y el 77,0% en MATH-500 lo hacen adecuado para tutoria automatica o generacion de problemas con solucion verificada en entornos educativos.
- Asistente conversacional multi-turno en ingles, chino o frances: el modelo base es conversacional y la cuantizacion mantiene la calidad de las capas densas intacta.
- Despliegue en estaciones de trabajo con 2x RTX 3090: la variante HQ+ (139,52 GiB) cabe en 48 GB de VRAM mas 128 GB de RAM con velocidades de 39,95-44,43 tok/s, lo que permite prototipado local de un MoE de gran escala sin infraestructura de datacenter.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye comparativas detalladas frente a Unsloth UD-IQ3_XXS (436/476 frente a 438/476 tareas), util para investigadores que estudian el impacto de RHT/TVQ en calidad.
- Generacion de JSON estructurado para integracion con APIs: el conjunto P4-12 evalua este caso, aunque la tasa de acierto es de 7/12 en HQ+ y 10/12 en XL, por lo que conviene validar la salida en produccion.
- Investigacion sobre decodificacion especulativa: el cabezal DSpark-5 Q8_0 permite medir el impacto de MTP en throughput con un kernel CUDA propio (`ds_dspark.cu`).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, evaluados en 2x RTX 3090 con `temp=0.0`, `top_p=1.0` y `enable_thinking=False`:

| Modelo (expertos enrutados) | HumanEval-164 | GSM8K-200 | MATH-500-100 | P4-12 | Agregado 476 tareas |
|---|---:|---:|---:|---:|---:|
| Kurhah TKEX_139G_HQ+ (139,52 GiB) | 158/164 (96,34%) | 196/200 (98,0%) | 77/100 (77,0%) | 7/12 | 438/476 (92,02%) |
| Kurhah TKEX_174G_XL (174,32 GiB) | 158/164 (96,34%) | 196/200 (98,0%) | no disponible | 10/12 | no disponible |
| Unsloth UD-IQ3_XXS (208,9 GiB) | no disponible | no disponible | no disponible | no disponible | 436/476 (91,60%) |

Velocidad de decodificacion en 2x RTX 3090:

| Variante | Media (tok/s) | Pico (tok/s) | Aceleracion vs Unsloth |
|---|---:|---:|---:|
| TKEX_139G_HQ+ | 39,95-44,43 | 59,74 | 2,55x |
| TKEX_174G_XL | 26,93-29,25 | 41,73 | 1,68x |

El autor indica que la variante XL supera a GGUF Q3_K_S (225 GiB) en KL de Code/Math/JSON en 40 capas. Estos datos proceden exclusivamente de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: 48 GB (2x RTX 3090 o 2x RTX 4090) para HQ+ con 128 GB de RAM; 96 GB (RTX Pro 6000) o 2x 3090/4090 con 128-192 GB de RAM para XL.
- GPU recomendadas: 2x RTX 3090, 2x RTX 4090, 1x RTX 3090/4090/5090, RTX Pro 6000.
- Cabe en GPU de consumo: si, en 2x RTX 3090 o 4090 (48 GB); tambien en 1x 24-32 GB con NVMe como almacenamiento de expertos.
- Opciones de despliegue: exclusivamente el motor `kurhah-v2` (`kurhah-serve`), con soporte de `io_uring` O_DIRECT y split dual-GPU S2. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,95-44,43 tok/s de media y 59,74 tok/s de pico en HQ+ con 2x RTX 3090; 26,93-29,25 tok/s de media y 41,73 tok/s de pico en XL. El cabezal DSpark-5 Q8_0 anade un 12-20% adicional (36,5 tok/s de media y 38,0 de pico en P4).
- Almacenamiento: 139,52 GiB (HQ+) o 174,32 GiB (XL) para los expertos, mas 8,52 GiB de capas densas y 150,2 GiB de tabla Engram N-gram mapeada desde NVMe.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento (476 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurhah TKEX_139G_HQ+ | 139,52 GiB (expertos) | no disponible | 438/476 (92,02%) | MIT | Hugging Face, motor kurhah-v2 |
| Kurhah TKEX_174G_XL | 174,32 GiB (expertos) | no disponible | no disponible (10/12 en P4) | MIT | Hugging Face, motor kurhah-v2 |
| Unsloth UD-IQ3_XXS | 208,9 GiB | no disponible | 436/476 (91,60%) | no disponible | GGUF estandar |
| GGUF Q3_K_S | 225 GiB | no disponible | inferior en KL segun el autor | no disponible | GGUF estandar |

La comparativa se limita a las variantes del mismo modelo base citadas por el autor; no hay datos de modelos de otros desarrolladores en la informacion disponible.

## Limitaciones y advertencias

- Dependencia total del motor `kurhah-v2`: los shards TKEX0001 v2 no son cargables por vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Los benchmarks proceden unicamente del autor y no han sido verificados de forma independiente; las cifras de velocidad y calidad deben tratarse con cautela.
- La tasa de acierto en P4-12 (JSON estructurado) es de 7/12 en HQ+ y 10/12 en XL, insuficiente para produccion sin validacion posterior.
- El modelo solo soporta ingles, chino, frances y codigo; no hay datos de otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- La tabla Engram N-gram (150,2 GiB) requiere NVMe y anade latencia de acceso a disco.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (16 de diciembre de 2026), por lo que no hay evidencia de uso en comunidad.
- La licencia MIT cubre la cuantizacion, pero no se detallan las condiciones del modelo base DeepSeek-V4.1-Flash-1214 en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/DeepSeek-V4.1-Flash-1214-Kurhah-TKEX
- Motor kurhah-v2: https://github.com/RubenTorney/kurhah-v2
- Releases de kurhah-v2: https://github.com/RubenTorney/kurhah-v2/releases
- Tarkh (movil y Raspberry Pi 5): https://github.com/RubenTorney/tarkh
- Sitio del autor: https://rubentorney.com
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash (referenciado en los metadatos del Hub)
