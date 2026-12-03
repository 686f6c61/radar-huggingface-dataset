# Xylolabs/gemma-4-E2B-GGUF

## Resumen

`Xylolabs/gemma-4-E2B-GGUF` es una distribucion cuantizada en formato GGUF del modelo `google/gemma-4-E2B`, publicada por Xylolabs para su ejecucion con llama.cpp en CUDA, Metal o CPU. El modelo base es un Gemma de cuarta generacion de Google; esta version elimina las torres de vision y audio del modelo original y conserva unicamente el decodificador de texto, por lo que se orienta a generacion de texto pura en entornos locales y con recursos limitados.

El repositorio incluye ocho niveles de cuantizacion (desde Q8_0 hasta Q2_K) y una importance matrix (imatrix) empleada para calibrar los niveles cuantizados. Los pesos totales del modelo ascienden a 4.647.450.147 parametros segun los safetensors del modelo base, y el repositorio ocupa 28,7 GB en total. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de ~4,6B parametros en hardware de consumo: el archivo Q4_K_M ocupa 3,43 GB y mantiene un 91,22% de coincidencia top-1 con el BF16 de referencia en WikiText-2. Los idiomas declarados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4); sin torres de vision ni audio en esta version GGUF |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 de referencia para comparacion |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B` es un transformer decoder-only de la familia Gemma 4, con 4.647.450.147 parametros totales. La model card de esta distribucion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia al modelo original de Google y no se incluye aqui. La unica innovacion documentada en este repositorio es el proceso de cuantizacion: se ha generado una importance matrix (`gemma-4-E2B.imatrix`, 5,66 MB) que se emplea para calibrar los niveles cuantizados, y se publican metricas de divergencia KL y coincidencia top-1 frente al BF16 de referencia sobre WikiText-2 y texto crudo reservado.

La distribucion elimina explicitamente las torres de vision y audio del modelo original, de modo que el GGUF resultante es solo texto. Los archivos estan pensados para llama.cpp `b8730` o superior y se ejecutan en CUDA, Metal o CPU mediante `-ngl`.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 4 (no se detallan capacidades especificas en la model card de esta distribucion).
- Ejecucion local en CPU, CUDA y Metal mediante llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No incluye vision ni audio: las torres correspondientes se han eliminado en esta version GGUF.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo: el archivo Q4_K_M (3,43 GB) cabe en GPUs de consumo con 8 GB de VRAM y permite generar texto sin conexion usando llama.cpp con `-ngl 99`.
- Generacion de texto en CPU: el nivel Q2_K (2,99 GB) o Q3_K_M (3,20 GB) permiten ejecutar el modelo en equipos sin GPU dedicada, aceptando la perdida de fidelidad (69,04% y 82,28% de top-1 respectivamente).
- Prototipado rapido de aplicaciones de texto: al ser compatible con endpoints y con llama.cpp, se puede integrar en servicios HTTP locales para pruebas de prompts antes de migrar a un modelo mayor.
- Procesamiento de texto en coreano e ingles: el modelo declara soporte para ambos idiomas, util para traduccion o resumen bilingue en entornos con recursos limitados.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite incorporar el modelo en productos comerciales sin obligaciones de atribucion adicionales mas alla de las de la propia licencia.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad para un caso concreto.
- Fine-tuning ligero o adaptacion sobre GGUF: no disponible en la informacion proporcionada (los GGUF no son el formato habitual para entrenamiento).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente al BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 | 9,31 GB | referencia | referencia | referencia | referencia |
| Q8_0 | 4,96 GB | 0,001667 | 98,17% | 0,002171 | 97,71% |
| Q6_K | 3,84 GB | 0,004696 | 96,99% | 0,005515 | 95,75% |
| Q5_K_M | 3,63 GB | 0,011240 | 95,15% | 0,012424 | 93,96% |
| Q4_K_M | 3,43 GB | 0,040073 | 91,22% | 0,043000 | 88,92% |
| Q4_K_S | 3,37 GB | 0,043101 | 90,70% | 0,048305 | 88,22% |
| IQ4_XS | 3,30 GB | 0,048299 | 90,48% | 0,057354 | 88,00% |
| Q3_K_M | 3,20 GB | 0,177145 | 82,28% | 0,191855 | 78,75% |
| Q2_K | 2,99 GB | 0,526959 | 69,04% | 0,675012 | 62,90% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas el overhead de contexto. Q8_0 requiere ~5 GB, Q4_K_M ~3,5 GB, Q2_K ~3 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4090). Para Q8_0 se recomienda 8 GB o mas. En A100/H100 el modelo es pequeno y el cuello de botella sera el ancho de banda de memoria.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas para cuantizaciones Q4 y Q5; Q8_0 requiere ~6 GB efectivos.
- Opciones de despliegue: llama.cpp (version `b8730` o superior, segun la model card). No se mencionan vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas para este modelo ni para alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas objetivas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-GGUF | 4,65B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| google/gemma-4-E2B (base) | 4,65B | no disponible | no disponible | safetensors | Hugging Face |
| Alternativas de ~4-5B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se han identificado en la informacion proporcionada modelos comparables adicionales con datos verificables.

## Limitaciones y advertencias

- Solo texto: las torres de vision y audio del modelo base han sido eliminadas; no se puede usar para tareas multimodales.
- Idiomas limitados: solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado.
- Perdida de fidelidad en cuantizaciones bajas: Q3_K_M cae al 82,28% de top-1 y Q2_K al 69,04% en WikiText-2, lo que puede degradar tareas de razonamiento o generacion precisa.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; inherente a los modelos de lenguaje.
- Sesgos: no documentados en la model card de esta distribucion.
- Longitud de contexto: no declarada; el ejemplo de llama.cpp usa 8.192 tokens, pero no se confirma como maximo.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio por si incluye atribuciones adicionales.
- Requiere llama.cpp `b8730` o superior; versiones anteriores pueden no cargar correctamente el formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de KL media por tamano: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de coincidencia top-1: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF/resolve/main/accuracy-top1-dark.png
