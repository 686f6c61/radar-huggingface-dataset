# Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 es una cuantizacion weight-only en formato NVFP4 del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicado por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales a precision FP4 (W4A16) realizada con NVIDIA ModelOpt y empaquetada en safetensors listos para transformers y vLLM. El objetivo es reducir el espacio ocupado en disco y en memoria de 61,067 GB en BF16 a 18,094 GB, manteniendo las activaciones en 16 bits.

El modelo base es un transformer de tipo Mixture-of-Experts (arquitectura qwen3_moe) con 30 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, disenado para generacion de texto conversacional. La cuantizacion afecta a las 18.624 proyecciones de atencion y de expertos MoE en las 48 capas, mientras que los embeddings, las normalizaciones, los 48 routers MoE y la cabeza lm_head permanecen en BF16 bit-exacto.

La relevancia de esta ficha radica en que permite desplegar un modelo de 30B MoE en GPUs NVIDIA Hopper o Blackwell con un footprint de pesos de unos 18 GB, algo inviable en BF16 para muchas configuraciones. La model card reporta una divergencia KL media de 0,018872 frente a la referencia BF16, ligeramente mejor que un Q4_K_M de llama.cpp, lo que la convierte en una opcion atractiva para inferencia en produccion siempre que se disponga de hardware compatible con FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30B (no verificado en la model card; segun denominacion del modelo base) |
| Parametros activos | ~3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 NVFP4 (E2M1 con escalas de grupo E4M3 de tamano 16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer con capas de atencion y bloques Mixture-of-Experts distribuidos en 48 capas. Esta version concreta no introduce entrenamiento nuevo: es una cuantizacion weight-only de los pesos originales. Las 18.624 proyecciones de atencion y de expertos MoE se convierten a FP4 E2M1 con escalas de grupo E4M3 de tamano 16, mientras que los embeddings, las capas de normalizacion, los 48 routers MoE y lm_head se conservan en BF16 sin perdida. El resultado se empaqueta en formato safetensors de NVIDIA ModelOpt.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada. La innovacion tecnica de esta version es la propia cuantizacion NVFP4: al mantener routers y lm_head en BF16 se preserva la seleccion de expertos y la distribucion de salida, lo que explica la baja divergencia KL reportada. La model card indica que el modelo se sirve con vLLM mediante el flag de cuantizacion modelopt en GPUs Hopper o Blackwell.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Instruct.
- Razonamiento y respuesta a instrucciones en formato chat.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion; depende de las capacidades del modelo base.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es text-generation.
- Modo thinking: no confirmado en la informacion disponible.
- Inferencia eficiente en memoria gracias a pesos FP4 con activaciones BF16.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo puede atender conversaciones multi-turno con un footprint de pesos de 18 GB, lo que permite desplegarlo en una sola GPU Hopper o Blackwell y reducir costes de memoria frente a la version BF16 de 61 GB.
- Despliegue en vLLM con cuantizacion modelopt: adecuado para equipos que ya operan vLLM y necesitan servir un MoE de 30B con throughput alto en H200 o GPUs Blackwell, usando el flag de cuantizacion documentado.
- Asistentes internos de empresa: al ser Apache 2.0, permite uso comercial sin restricciones de licencia, integrable en aplicaciones de soporte o productividad sobre infraestructura propia.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para comparar NVFP4 frente a GGUF Q4_K_M en terminos de divergencia KL y precision Top-1 en tareas de chat y texto.
- Prototipado de pipelines de generacion de texto: la reduccion de tamano facilita iterar en entornos con VRAM limitada dentro de GPUs de centro de datos, sin renunciar a un modelo de 30B.
- Investigacion sobre degradacion por cuantizacion: la model card publica metricas de KL por split (WikiText-2, chat y texto reservado), lo que permite estudiar el impacto de FP4 en distintos dominios.

## Benchmarks y rendimiento

La model card reporta metricas de divergencia KL y precision frente a la referencia BF16 en NVIDIA H200, comparando con un Q4_K_M de llama.cpp.

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | KL media | Top-1 | 33 items |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 18,094 | 0,018934 | 0,019676 | 0,018006 | 0,018872 | 94,54% | 32/33 |
| llama.cpp Q4_K_M | GGUF | 18,557 | 0,023820 | 0,024920 | 0,022270 | 0,023670 | 93,87% | 32/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,094 GB; a ello hay que sumar el coste de activaciones, cache KV y overhead del runtime, por lo que se recomienda al menos 24-32 GB de VRAM para contextos moderados (estimacion, no confirmada en la model card).
- GPU recomendadas: NVIDIA Hopper (H100, H200) y NVIDIA Blackwell, segun indica la model card para vLLM con cuantizacion modelopt.
- Compatibilidad con GPU de consumo: no confirmada; NVFP4 requiere soporte de hardware/runtime especifico y la model card no menciona GPUs consumer.
- Opciones de despliegue: vLLM con `--quantization modelopt`; otros runtimes (llama.cpp, Ollama, TGI) no estan confirmados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 | 30B totales, ~3B activos | no disponible | safetensors NVFP4 (18,094 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales, ~3B activos | no disponible | safetensors BF16 (61,067 GB) | Apache 2.0 | Hugging Face |
| Q4_K_M GGUF de llama.cpp (referencia de la model card) | 30B totales, ~3B activos | no disponible | GGUF (18,557 GB) | Apache 2.0 (heredada) | Hugging Face / llama.cpp |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia respecto al modelo BF16: KL media de 0,018872 y Top-1 del 94,54%, por lo que no es equivalente bit a bit al original.
- Requiere hardware NVIDIA Hopper o Blackwell y un runtime compatible con ModelOpt; no se garantiza funcionamiento en GPUs consumer ni en otros backends.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas de esta cuantizacion; deben heredarse las del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE, NOTICE y MANIFEST del repositorio para cumplir las obligaciones de atribucion.
- El recuento de parametros no esta verificado en la model card y se deduce de la denominacion del modelo base; no debe usarse para inferir requisitos de VRAM.
- Algunas capacidades del modelo base (tool calling, agentes, multilingue) no estan confirmadas para esta version cuantizada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/NOTICE
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/MANIFEST
