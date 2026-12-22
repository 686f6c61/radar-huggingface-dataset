# Xylolabs/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es la version cuantizada para llama.cpp del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs. Se trata de un modelo de generacion de texto de aproximadamente 8,84 mil millones de parametros, con arquitectura de mezcla de expertos (MoE, segun las etiquetas del repositorio), distribuido en formato GGUF para inferencia autoregresiva en local.

El modelo base emplea tecnicas de difusion aplicadas a la generacion de lenguaje, una linea de investigacion que busca alternativas a la decodificacion autoregresiva clasica. Esta ficha cubre la variante GGUF, orientada a despliegue en CPU, GPU consumer y entornos con memoria limitada mediante cuantizacion OBS/GPTQ.

Su relevancia practica radica en que permite ejecutar un modelo de 8B con cuantizaciones desde 3,77 hasta 8,62 bits por peso (bpw), con tamanos de archivo entre 4,17 GB y 9,53 GB, lo que facilita su uso en hardware modesto. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del repositorio; modelo base con difusion aplicada a generacion de texto |
| Parametros totales | 8.840.069.624 (aprox. 8,84B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (retenida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZAYA1.5-8B-Diffusion combina una arquitectura de mezcla de expertos con un esquema de difusion para generacion de texto. Las etiquetas del repositorio confirman la naturaleza MoE, pero no se dispone de datos sobre el numero de expertos, la topologia de enrutamiento ni los parametros activos por token.

La variante publicada por Xylolabs se genera mediante cuantizacion OBS/GPTQ aplicada sobre los pesos del modelo base para su uso en llama.cpp en modo autoregresivo, con calibracion imatrix. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados ni si el modelo base empleo tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y respuesta a preguntas, segun la evaluacion "answer check" del autor (preguntas de conocimiento general; el BF16 obtiene 19/33 + 6/7).
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en equipos con GPU consumer: las cuantizaciones Q4_K_M (5,61 GB) o Q4_K_S (5,31 GB) permiten ejecutar el modelo en tarjetas de 8-12 GB de VRAM con llama.cpp, manteniendo una calidad cercana a BF16 en la evaluacion del autor.
- Despliegue en servidores sin GPU dedicada: las variantes Q3_K_M (4,55 GB) y Q3_K_S (4,17 GB) estan pensadas para entornos con memoria limitada, ejecutandose en CPU con llama.cpp.
- Prototipado de asistentes conversacionales: el pipeline text-generation y la etiqueta "conversational" indican que el modelo puede usarse para dialogos multi-turno, aunque la longitud de contexto no esta documentada.
- Evaluacion de tecnicas de difusion para lenguaje: investigadores que quieran comparar generacion por difusion frente a modelos autoregresivos pueden desplegar esta variante GGUF en llama.cpp sin necesidad de infraestructura de entrenamiento.
- Integracion en aplicaciones de escritorio o edge: el formato GGUF y el soporte de llama.cpp facilitan la integracion en herramientas locales de generacion de texto con requisitos modestos de memoria.
- Uso comercial en productos derivados: la licencia Apache 2.0 permite redistribucion y modificacion, lo que habilita su inclusion en pipelines comerciales siempre que se cumplan las condiciones de atribucion y avisos.

## Benchmarks y rendimiento

El autor publica una evaluacion propia ("answer check") sobre preguntas de conocimiento general, comparando cuantizaciones con el modelo en BF16:

| Cuantizacion | Tamano | BPW | Answer check |
|---|---:|---:|---:|
| BF16 (referencia) | no disponible | no disponible | 19/33 + 6/7 |
| Q8_0 | 9,527 GB | 8,62 | 19/33 + 5/7 |
| Q6_K | 7,389 GB | 6,69 | 19/33 + 5/7 |
| Q5_K_M | 6,470 GB | 5,85 | 19/33 + 6/7 |
| Q5_K_S | 6,289 GB | 5,69 | 19/33 + 6/7 |
| Q4_K_M | 5,612 GB | 5,08 | 18/33 + 5/7 |
| Q4_K_S | 5,307 GB | 4,80 | 18/33 + 7/7 |
| IQ4_XS | 5,055 GB | 4,57 | 19/33 + 5/7 |
| Q3_K_L | 4,877 GB | 4,41 | 19/33 + 6/7 |
| Q3_K_M | 4,553 GB | 4,12 | 21/33 + 7/7 |
| Q3_K_S | 4,168 GB | 3,77 | 20/33 + 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion anterior es una prueba propia del cuantizador, no un benchmark de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,2 GB (Q3_K_S) y 9,5 GB (Q8_0) solo para pesos; hay que anadir el espacio de la cache KV, cuyo tamano depende de la longitud de contexto (no documentada).
- GPU recomendadas: no hay recomendaciones oficiales. Por tamano, cuantizaciones Q4 y Q5 encajan en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB); Q8_0 requiere 12-16 GB (RTX 4080, RTX 4090) o GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, en cuantizaciones Q3 a Q5 para tarjetas de 6-12 GB; Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con soporte de offload parcial a GPU mediante `-ngl`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos con otros modelos en la informacion proporcionada. A nivel de formato, esta variante GGUF es comparable a otras distribuciones GGUF de modelos de 8B (por ejemplo, cuantizaciones GGUF de modelos Llama 3 8B o Qwen 2.5 7B), pero no hay benchmarks que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark comparable |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-GGUF | 8,84B (MoE) | no disponible | Apache 2.0 | GGUF | solo answer check propio |
| Alternativas GGUF de 8B | no disponible | no disponible | no disponible | GGUF | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; la evaluacion publicada solo cubre 33+7 preguntas de conocimiento general, insuficiente para estimar fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y atribucion del modelo base Zyphra/ZAYA1.5-8B-Diffusion.
- Caveat importante: las cuantizaciones por debajo de 4,5 bpw (Q3_K_L, Q3_K_M, Q3_K_S) estan destinadas a entornos con memoria limitada y pueden degradar la calidad; la Q2_K se retiene y no se publica.
- El modelo base usa difusion para generacion de texto, pero esta variante se ejecuta en llama.cpp en modo autoregresivo; el comportamiento puede diferir del modelo original.
- No hay informacion sobre soporte de tool calling, agentes ni contexto largo, por lo que no se recomienda su uso en produccion para esas tareas sin evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variante NVFP4: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/zaya1.5-8b-diffusion-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
