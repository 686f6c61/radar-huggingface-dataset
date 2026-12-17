# Xylolabs/Qwen3-4B-NVFP4

## Resumen

Xylolabs/Qwen3-4B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3-4B, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto en formato safetensors, con pesos cuantizados a 4 bits en NVFP4 y activaciones en 16 bits (esquema W4A16) generado con ModelOpt. El repositorio ocupa 2,822 GB en un unico shard, frente al tamano del modelo base en BF16.

El modelo conserva la arquitectura y las capacidades del Qwen3-4B original, pero reduce el peso en memoria aproximadamente a la mitad, lo que facilita su despliegue en GPU con soporte de NVFP4 (arquitecturas Blackwell de NVIDIA). La model card reporta metricas de fidelidad frente al modelo BF16 en WikiText-2, conversacion y texto reservado, con una divergencia KL baja y una tasa de acuerdo top-1 superior al 92 % en los tres conjuntos.

Es relevante ahora porque NVFP4 es un formato de cuantizacion de 4 bits con escalado por bloque que permite mantener la precision del BF16 con menor huella de memoria y mayor throughput en hardware compatible. El modelo se distribuye bajo licencia Apache 2.0 y es compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado NVFP4 W4A16 |
| Parametros totales | no disponible (modelo base Qwen3-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); embedding y lm_head atados, layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,822 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo Qwen/Qwen3-4B (revision `1cfa9a7208`), realizada con ModelOpt en el esquema W4A16_NVFP4. Los pesos de las capas lineales se almacenan en NVFP4 (4 bits con escalado por bloque), mientras que las activaciones se mantienen en 16 bits. Los embeddings `embed_tokens` y la cabeza `lm_head` estan atados y las layer norms se conservan en BF16 para limitar la perdida de precision. No se ha realizado un reentrenamiento ni ajuste fino adicional: la cuantizacion es puramente de inferencia.

No se dispone de informacion sobre los datos de entrenamiento del modelo base en la informacion proporcionada. La model card reporta mediciones de fidelidad frente al BF16 en H200 con PyTorch y transformers 5.27.0: divergencia KL de 0,0375 en WikiText-2, 0,0575 en conversacion y 0,0317 en texto reservado, con acuerdo top-1 del 92,39 %, 92,94 % y 93,12 % respectivamente. En una comprobacion de respuestas, el modelo cuantizado obtiene 35/40 frente a 36/40 del BF16.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredadas del Qwen3-4B.
- Razonamiento y matematicas basicas, segun las capacidades del modelo base.
- Generacion de codigo, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, segun el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Despliegue en produccion con GPU Blackwell: el formato NVFP4 aprovecha las unidades de 4 bits de estas GPU, reduciendo la memoria necesaria a 2,822 GB y permitiendo mayor concurrencia por dispositivo.
- Servicio de chat conversacional de baja latencia: el modelo mantiene el 92,94 % de acuerdo top-1 en conversacion frente al BF16, suficiente para asistentes multi-turno donde el coste por token es critico.
- Generacion de codigo en pipelines de CI/CD: el modelo base soporta tool calling y el checkpoint cuantizado conserva la fidelidad en texto reservado (93,12 % top-1), apto para tareas de autocompletado y revision.
- Prototipado en estaciones de trabajo con una sola GPU: el checkpoint cabe en GPU de gama alta consumer con soporte NVFP4, facilitando pruebas locales sin infraestructura de datacenter.
- Evaluacion de cuantizacion y benchmarking: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, util para comparar fidelidad de distintos esquemas de cuantizacion sobre Qwen3-4B.
- Inferencia con text-generation-inference: el modelo declara compatibilidad con endpoints y TGI, lo que permite integrarlo en servidores de inferencia estandar sin adaptadores personalizados.
- Clasificacion y extraccion de informacion en texto: tareas de resumen y extraccion estructurada donde el ahorro de memoria permite ejecutar mas instancias por nodo.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tarea estandar (MMLU, HumanEval, GSM8K).

| Metrica | Xylolabs NVFP4 | Referencia BF16 |
|---|---:|---:|
| Tamano | 2,822 GB | no disponible |
| WikiText-2 KL | 0,037546 | 0 |
| WikiText-2 top-1 | 92,39 % | 100 % |
| Chat KL | 0,057516 | 0 |
| Chat top-1 | 92,94 % | 100 % |
| Held-out KL | 0,031740 | 0 |
| Held-out top-1 | 93,12 % | 100 % |
| Answer check | 35/40 | 36/40 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB para los pesos en NVFP4, mas la memoria de activaciones, KV cache y overhead del runtime; el total depende de la longitud de contexto y del batch.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de la model card) y GPU Blackwell con soporte nativo NVFP4. En arquitecturas anteriores (Ampere, Hopper sin soporte NVFP4) el formato puede no ejecutarse de forma nativa.
- GPU consumer: no disponible; la compatibilidad con RTX 4090 u otras GPU consumer no esta confirmada en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (endpoints_compatible). No se confirma soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-NVFP4 | no disponible (base 4B) | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (BF16) | 4B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | no disponible | 4-8 bits | Apache 2.0 | no disponible en la informacion proporcionada |

El modelo se diferencia del Qwen3-4B BF16 por el formato NVFP4 y el menor tamano (2,822 GB). Frente a cuantizaciones GGUF o AWQ, NVFP4 requiere hardware NVIDIA con soporte nativo, pero ofrece mayor fidelidad medida en KL y top-1 segun la model card.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: KL de hasta 0,0575 en conversacion y una perdida de 1 respuesta en la comprobacion de 40.
- Requiere hardware con soporte NVFP4; en GPU sin esa capacidad el modelo puede no ser ejecutable o degradar su rendimiento.
- No se dispone de informacion sobre sesgos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion inherente al modelo base Qwen3-4B; la cuantizacion puede amplificarlo ligeramente.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio.
- El recuento de parametros no esta verificado; no se debe inferir el tamano del modelo a partir de el.
- El modelo es solo de texto (pipeline text-generation); no soporta vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
