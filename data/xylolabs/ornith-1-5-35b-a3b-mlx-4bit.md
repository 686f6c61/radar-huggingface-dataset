# Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit

## Resumen

Ornith-1.5-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo ornith-ai/Ornith-1.5-35B-A3B, realizada por Xylolabs en formato MLX para su uso con la libreria mlx-lm y el servidor oMLX en Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) de tipo qwen3_5_moe; su denominacion indica 35B parametros totales y unos 3B activos por token, aunque estos datos proceden del nombre y no aparecen verificados en la model card. La cuantizacion ocupa 22,298 GB en disco, lo que permite ejecutar un modelo MoE de esa escala en Macs de 36 GB o superiores con contextos de 32K.

Su relevancia radica en la eficiencia y en la fidelidad de la cuantizacion: los pesos de 4 bits estan por debajo de 4,5 bits por peso (bpw) y alcanzan un 92,0 % de coincidencia top-1 con el modelo BF16, con una divergencia KL media de 0,0415 frente al original. Incluye soporte de decodificacion especulativa MTP mediante oMLX 0.8.6rc1 o superior, y se distribuye con licencia MIT, lo que facilita tanto uso personal como comercial en entornos de desarrollo sobre macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen3_5_moe segun las etiquetas); detalles no disponibles |
| Parametros totales | 35B segun la denominacion del modelo; no verificado en la model card |
| Parametros activos | A3B (unos 3B) segun la denominacion; no verificado |
| Longitud de contexto | 32K documentados en un Mac de 36 GB; longitud maxima no disponible |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); existen variantes 3-bit, 6-bit y 8-bit del mismo publicador |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (libreria mlx; longitud de repo 22,3 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un MoE de la familia qwen3_5_moe, cuantizado a 4 bits por Xylolabs y empaquetado para mlx-lm: los pesos MLX en safetensors ocupan 22,298 GB. El pipeline de cuantizacion emplea el metodo de la serie Xylolabs, referenciado en el repositorio tensix-bfp-gptq. La cuantizacion pondera la fidelidad frente al modelo BF16: KL media de 0,0415 y 92,0 % de coincidencia top-1 en WikiText-2, chat y texto reservado. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas post-entrenamiento; tampoco se detallan innovaciones de atencion o entrenamiento.

Se menciona soporte de decodificacion especulativa MTP (multi-token prediction) mediante oMLX >= 0.8.6rc1 activando `mtp_enabled = true`, orientada a reducir la latencia de generacion. El modelo base original es ornith-ai/Ornith-1.5-35B-A3B y la relacion con este repositorio es de cuantizacion.

## Capacidades

- Generacion de texto conversacional segun la etiqueta del pipeline (text-generation, conversational).
- Arquitectura MoE con 35B parametros y unos 3B activos segun la denominacion, lo que reduce el coste por token.
- Decodificacion especulativa MTP opcional con oMLX 0.8.6rc1 o superior.
- Soporte de cuantizacion mixta: el publicador ofrece variantes 3-bit, 6-bit y 8-bit con distintas curvas de fidelidad y tamano.
- Razonamiento, codigo, matematicas, tool calling, agentes o multimodalidad: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo asistido en Mac: el modelo puede cargarse con `mlx_lm.generate` o `omlx serve` en un Mac de 36 GB y usarse con agentes de codigo que le pasen la URL del repositorio; la cuantizacion de 22,3 GB permite mantenerlo residente junto al IDE.
- Prototipado de asistentes conversacionales multilingues en local: al ser un MoE con unos 3B parametros activos, la inferencia es practica en Apple Silicon sin depender de la nube; la longitud de contexto documentada de 32K cubre conversaciones de varios turnos.
- Evaluacion rapida de modelos MoE para investigadores: la tabla de fidelidad (KL y top-1) publicada permite cuantificar el compromiso precision/tamano antes de integrar el modelo en una tarea concreta.
- Servidor local de generacion de texto con oMLX: `omlx serve --model-dir ./models` expone el modelo como servicio para aplicaciones internas en red local, con la opcion de activar MTP para reducir latencia.
- Pipelines de generacion por lotes en entornos Apple: la version 4-bit frente a la de 8-bit (37,7 GB) reduce el consumo de memoria aproximadamente un 40 %, lo que permite ejecutar mas instancias o contextos mas largos en el mismo equipo.
- Distribucion reproducible con licencia MIT: el modelo y su cuantizacion se pueden incluir en productos o repositorios sin las restricciones de licencias de uso personal, siempre que se cumpla la atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Pesos | Tamano (GB) | KL media (menor mejor) | Coincidencia top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 17,601 | 0,1017 | 87,4 % |
| Xylolabs MLX 4-bit (este) | 22,298 | 0,0415 | 92,0 % |
| ornith-ai MLX 6-bit | 28,169 | 0,0296 | 93,0 % |
| Xylolabs MLX 6-bit | 29,074 | 0,0215 | 94,1 % |
| Xylolabs MLX 8-bit | 37,734 | 0,0173 | 94,7 % |

Las metricas se calculan sobre WikiText-2, chat y texto reservado.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 22,298 GB; la model card indica que un Mac de 36 GB aloja un contexto de 32K. La memoria total necesaria se desprende de esos datos: pesos mas cache KV, sin cifra de cache publicada.
- Hardware: Apple Silicon (formato MLX); no se distribuye una version GGUF ni safetensors de PyTorch en este repositorio.
- Cabe en Mac con 36 GB o mas de memoria unificada (el publicador ya lo recomienda para 32K de contexto). No disponible para equipos NVIDIA o AMD.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit --prompt "Hello"`) y oMLX (`omlx serve --model-dir ./models`). vLLM, llama.cpp, Ollama o TGI no aplican por el formato MLX.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP, con oMLX >= 0.8.6rc1, esta orientada a mejorar ambos, pero no se publican cifras.
- Descarga: `hf download Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit --local-dir ./models/Ornith-1.5-35B-A3B-MLX-4bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad/tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Ornith 1.5 35B-A3B MLX 4-bit (este) | 35B / ~3B activos (segun denominacion) | 32K en Mac de 36 GB | KL 0,0415; top-1 92,0 %; 22,298 GB | MIT | MLX 4-bit |
| Xylolabs Ornith 1.5 35B-A3B MLX 3-bit | 35B / ~3B activos | No disponible | KL 0,1017; top-1 87,4 %; 17,601 GB | MIT | MLX 3-bit |
| ornith-ai Ornith 1.5 35B-A3B MLX 6-bit | 35B / ~3B activos | No disponible | KL 0,0296; top-1 93,0 %; 28,169 GB | No disponible | MLX 6-bit |
| Xylolabs Ornith 1.5 35B-A3B MLX 8-bit | 35B / ~3B activos | No disponible | KL 0,0173; top-1 94,7 %; 37,734 GB | MIT | MLX 8-bit |

No se dispone de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion 4-bit: pierde el 8,0 % de coincidencia top-1 respecto al BF16 y genera divergencia KL de 0,0415; no es equivalente al modelo original para tareas de alta precision.
- La model card no documenta idiomas soportados; no se puede asumir cobertura multilingue sin verificarla.
- No hay benchmarks de tarea (razonamiento, codigo, matematicas) en la informacion disponible; el rendimiento real en aplicaciones concretas es una incognita.
- El recuento de parametros (35B totales, 3B activos) procede de la denominacion y aparece marcado como no verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Compatible solo con MLX en Apple Silicon: no se ejecuta en GPUs NVIDIA o AMD mediante vLLM, llama.cpp u Ollama sin convertir los pesos.
- La decodificacion especulativa MTP requiere oMLX >= 0.8.6rc1, una version candidata.
- La licencia MIT es permisiva, pero hereda las condiciones del modelo base; los terminos concretos de ornith-ai/Ornith-1.5-35B-A3B no constan en la informacion disponible.
- Posibles sesgos y riesgos de alucinacion no se detallan en la model card; deben evaluarse antes de produccion.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variantes del publicador: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit, https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit, https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-4bit/
- libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
