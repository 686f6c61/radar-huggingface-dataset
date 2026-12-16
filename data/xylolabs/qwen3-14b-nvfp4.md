# Xylolabs/Qwen3-14B-NVFP4

## Resumen

Qwen3-14B-NVFP4 es una version cuantizada en formato NVFP4 del modelo Qwen3-14B de Qwen (Alibaba), publicada por Xylolabs. El checkpoint aplica cuantizacion de pesos a 4 bits en formato FP4 E2M1 con agrupacion de 16 elementos (group-16) y esquema W4A16, generado con ModelOpt y OBS/GPTQ sobre las 40 capas del decodificador. Embeddings, normalizaciones y la cabeza de salida (`lm_head`) permanecen en BF16.

El resultado es un checkpoint de 10,544 GB (frente a los aproximadamente 28 GB que ocuparia el modelo en BF16), lo que reduce de forma significativa los requisitos de memoria para inferencia manteniendo una fidelidad alta respecto al modelo original: segun la model card, la divergencia KL media frente a BF16 en WikiText-2 es de 0,025985 con un 93,68% de coincidencia top-1, y en texto held-out alcanza un 94,90% de top-1. Es relevante porque permite desplegar un modelo de 14B en GPUs con menos VRAM y con aceleracion hardware para FP4 en arquitecturas NVIDIA recientes.

La ficha se centra en el checkpoint cuantizado; las capacidades funcionales (razonamiento, codigo, tool calling, modo thinking) heredan las del modelo base Qwen3-14B, aunque la informacion disponible aqui no detalla esas capacidades de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 40 capas de decodificador |
| Parametros totales | No disponible de forma verificada (modelo base Qwen3-14B; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, W4A16) via ModelOpt; embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 10,544 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`). La cuantizacion se aplica a los pesos de las 40 capas del decodificador con esquema NVFP4: formato de punto flotante de 4 bits E2M1 con bloques de 16 elementos y activaciones en 16 bits (W4A16). El metodo de cuantizacion combina OBS y GPTQ, tecnicas de cuantizacion consciente de la perdida que compensan el error introducido al reducir la precision de los pesos. Las capas de embedding, las normalizaciones y la cabeza de salida se mantienen en BF16 para preservar la calidad en los puntos mas sensibles del modelo.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion NVFP4.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades heredadas del modelo base Qwen3-14B (razonamiento, codigo, matematicas, tool calling, modo thinking), no detalladas de forma explicita en la informacion disponible.
- Soporte de cuantizacion NVFP4 optimizada para aceleracion hardware en GPUs NVIDIA compatibles.
- Compatibilidad con `transformers` y con `text-generation-inference` y endpoints compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 14B en GPUs con VRAM limitada: el checkpoint de 10,544 GB permite servir el modelo donde la version BF16 (aproximadamente 28 GB) no cabria, manteniendo un 93,68% de coincidencia top-1 respecto al original en WikiText-2.
- Inferencia de baja latencia en GPUs NVIDIA con soporte FP4: el esquema W4A16 con group-16 aprovecha las unidades de calculo FP4 de arquitecturas recientes para reducir el ancho de banda de memoria en la carga de pesos.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de calidad (KL y top-1) de NVFP4 frente a BF16 en tareas de texto general, chat y texto held-out.
- Generacion de texto conversacional en produccion: el tag `conversational` y la compatibilidad con TGI permiten integrarlo en servicios de chat con `transformers` o endpoints compatibles.
- Prototipado y experimentacion en investigacion: al reducir el peso a 10,544 GB, facilita pruebas de modelos de 14B en entornos de investigacion con recursos acotados.
- Integracion en pipelines de `transformers`: al mantener la libreria y el formato safetensors, se puede cargar directamente con la API estandar de `transformers` sin conversiones adicionales.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a BF16 medidas en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Metrica | Valor |
|---|---|
| Tamano | 10,544 GB |
| WikiText-2 KL | 0,025985 |
| WikiText-2 top-1 | 93,68% |
| Chat KL | 0,030929 |
| Chat top-1 | 94,29% |
| Held-out KL | 0,019684 |
| Held-out top-1 | 94,90% |
| Answer check | 39/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la divergencia respecto al modelo BF16, no el rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 10,544 GB en disco; en memoria se requiere ese tamano mas overhead de activaciones y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: NVIDIA H200 (donde se midieron las metricas de la model card); se espera soporte en GPUs NVIDIA con aceleracion FP4, aunque la informacion disponible no detalla una lista de GPUs compatibles.
- Cabe en GPU consumer: no disponible de forma explicita; el tamano de 10,544 GB sugiere que podria caber en GPUs consumer de 16 GB o mas, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y endpoints compatibles; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-NVFP4 | 14B (base, sin verificar) | No disponible | NVFP4, safetensors (10,544 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (BF16) | 14B | No disponible | BF16, safetensors (~28 GB) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-14B (p. ej. GPTQ, AWQ) | 14B | No disponible | 4-bit/8-bit | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genericas; no se dispone de datos de benchmarks de terceros para comparar rendimiento absoluto.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad respecto a BF16: la coincidencia top-1 es del 93,68% en WikiText-2 y del 94,29% en chat, con una divergencia KL no nula.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la model card del modelo base Qwen3-14B para condiciones adicionales.
- La cuantizacion NVFP4 requiere hardware y software compatibles (ModelOpt, GPUs NVIDIA con soporte FP4); no se garantiza funcionamiento en otras plataformas.
- El checkpoint tiene un numero muy bajo de descargas (82) y 0 likes, por lo que su validacion en produccion por terceros es limitada.
- No se documentan opciones de despliegue fuera de `transformers` y TGI, lo que puede limitar la integracion en stacks basados en vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
