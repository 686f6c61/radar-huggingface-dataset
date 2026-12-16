# Xylolabs/Qwen3-0.6B-NVFP4

## Resumen

Xylolabs/Qwen3-0.6B-NVFP4 es una versión cuantizada en NVFP4 del modelo Qwen3-0.6B de Alibaba Qwen, publicada por Xylolabs. La cuantización se ha realizado con ModelOpt y OBS/GPTQ sobre las 28 capas del decodificador, manteniendo en BF16 los embeddings, las normalizaciones y la cabeza de salida (`lm_head`). El resultado es un checkpoint de 0,559 GB con pesos FP4 E2M1 agrupados en grupos de 16 y esquema W4A16.

El modelo hereda la arquitectura y capacidades del Qwen3-0.6B original, un transformer decoder-only de 0,6 mil millones de parámetros orientado a generación de texto y conversación. Su interés radica en reducir el peso del checkpoint aproximadamente a la mitad respecto a BF16 con una degradación medida de KL moderada, lo que facilita el despliegue en GPUs con memoria limitada que soporten NVFP4.

La ficha se centra en lo que el autor documenta en la model card; los datos no publicados (idiomas, benchmarks estándar, contexto) se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas de decodificador |
| Parametros totales | 0,6B (según el modelo base Qwen/Qwen3-0.6B; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, W4A16); embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del Qwen/Qwen3-0.6B (revisión `c1899de289a04d12100db370d81485cdf75e47ca`). La cuantización NVFP4 se ha aplicado con ModelOpt usando OBS/GPTQ a lo largo de las 28 capas del decodificador, con formato FP4 E2M1 en grupos de 16 y esquema W4A16 (pesos en 4 bits, activaciones en 16 bits). Las capas de embedding, las normalizaciones y la `lm_head` permanecen en BF16 para preservar la precisión en las operaciones más sensibles.

No se documentan datos de entrenamiento adicionales, fine-tuning, RLHF ni DPO específicos para esta versión; se trata exclusivamente de una cuantización del modelo base. El tamaño del checkpoint resultante es de 0,559 GB, frente al tamaño del repo de 0,6 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo heredados del Qwen3-0.6B base (no se detallan capacidades específicas en la model card).
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el checkpoint de 0,559 GB cabe en GPUs de consumo con memoria modesta y permite iterar sobre prompts sin depender de servicios en la nube.
- Despliegue en entornos con VRAM limitada: el esquema W4A16 reduce el peso de los pesos a la mitad respecto a BF16, lo que permite servir el modelo en GPUs que soporten NVFP4 (arquitecturas Blackwell) o como referencia para evaluar el impacto de la cuantizacion.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir la degradacion de KL y top-1 frente a BF16 en tareas de WikiText-2, chat y texto reservado, usando los datos publicados por el autor.
- Generacion de texto en pipelines de CI/CD o pruebas unitarias: al ser un modelo pequeno y con licencia Apache 2.0, se puede integrar en tests automatizados de generacion de texto sin coste de licencia.
- Base para fine-tuning ligero: al mantener la licencia Apache 2.0 y el formato transformers, puede servir como punto de partida para ajustes especificos en dominios acotados.
- Servicio de inferencia con TGI: la etiqueta `text-generation-inference` y `endpoints_compatible` facilitan su despliegue en infraestructuras compatibles con Hugging Face TGI.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 medidas en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Quant | Size | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 0.559 GB | 0.075963 | 86.28% | 0.086962 | 87.39% | 0.088289 | 85.75% | 25/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,559 GB en pesos NVFP4; con overhead de activaciones y KV cache en BF16, se estima un consumo de aproximadamente 1-2 GB en GPUs compatibles con NVFP4.
- GPU recomendadas: NVIDIA H200 (donde se midieron las metricas) y GPUs con soporte nativo de NVFP4 (arquitecturas Blackwell). En GPUs sin soporte NVFP4, la inferencia puede requerir de-cuantizacion o kernels especificos.
- Cabe en GPU de consumo: si la GPU soporta NVFP4; en GPUs Ampere/Ada sin soporte nativo de FP4, el rendimiento puede degradarse o requerir conversion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles con Hugging Face. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-NVFP4 | 0,6B | No disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face (80 descargas) |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-0.6B (p. ej. GGUF/INT8) | 0,6B | No disponible | GGUF, INT8, etc. | Apache 2.0 | Hugging Face (varias) |

La comparativa se limita al modelo base y a cuantizaciones alternativas del mismo checkpoint; no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los sesgos del Qwen3-0.6B base.
- Riesgo de alucinacion: inherente a un modelo de 0,6B; la cuantizacion NVFP4 introduce ademas una degradacion medida (KL ~0,076-0,088 y top-1 ~85-87% frente a BF16).
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; consultar LICENSE y NOTICE del repo.
- Caveats para produccion: el soporte de NVFP4 depende de la GPU y de la version de transformers/kernels; en hardware sin soporte nativo puede requerir conversion. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el. El modelo tiene solo 80 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
