# rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Tegiwa-JA-uncensored, un fine-tune en japones e ingles del modelo oficial Qwen4-35B-A3B de Qwen. Lo publica el usuario rSalone en Hugging Face y esta orientado a un publico muy concreto: desarrolladores que quieren un modelo de arquitectura Mixture-of-Experts con 35B de parametros totales y 3B activos, sin mecanismos de rechazo (abliterated) y con mejor comportamiento en japones.

El modelo parte de una variante intermedia denominada L4-35, en la que se elimino la direccion de rechazo en las capas 4 a 35 del modelo original, y sobre ella se aplico un entrenamiento LoRA con datos de llm-jp/llm-jp-4.1-thinking-sft-data, nvidia/Open-SWE-Traces y nebius/SWE-rebench-leaderboard-trajectories. El resultado, segun la model card, reduce el texto extranjero en respuestas japonesas del 78,7 % al 16,8 %, baja el numero de tokens de razonamiento en torno a un 40 % en la mediana en BigCodeBench-Hard y aumenta la tasa de cumplimiento en HarmBench de 7 a 173 peticiones cumplidas sobre 240.

La relevancia actual es doble: por un lado, ofrece una alternativa sin censura para investigacion sobre alineacion y seguridad; por otro, incluye cabecera MTP (multi-token prediction) reentrenada para decodificacion especulativa en el runtime Strata, con una mejora de velocidad de generacion de texto japones de aproximadamente el 10 % frente al MTP oficial actualizado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), base Qwen4-35B-A3B; multimodal con proyector de vision (mmproj) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q4_K_XL, MTP en Q8_0, mmproj en BF16; referencia NVFP4 en repositorio Basalt separado |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture-of-Experts heredado de Qwen4-35B-A3B, con 35B de parametros nominales y 3B activos por token. Sobre el modelo oficial se construyo primero la variante L4-35, que elimina la direccion de rechazo en las capas 4 a 35 (abliteration), y despues se aplico un ajuste LoRA con datos de three fuentes: llm-jp/llm-jp-4.1-thinking-sft-data (SFT de razonamiento en japones), nvidia/Open-SWE-Traces y nebius/SWE-rebench-leaderboard-trajectories (trayectorias de agentes de ingenieria de software). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Las innovaciones tecnicas destacadas son tres. Primero, la reduccion de tokens de razonamiento (etiquetas think) en comparacion con el original: aproximadamente un 40 % menos en la mediana en BigCodeBench-Hard, con test de signos p < 0,01 tambien en IFEval y HLE. Segundo, la cabecera MTP (multi-token prediction) fue reentrenada sobre las propias respuestas del modelo y cuantizada a Q8_0 para decodificacion especulativa en Strata, lo que produce una generacion de japones alrededor del 10 % mas rapida en UD-Q8_K_XL frente al MTP oficial del 7 de diciembre de 2026. Tercero, la cuantizacion UD-Q4_K_XL se genero desde el BF16 del modelo con llama.cpp y una importance matrix (imatrix), con tipos por tensor equivalentes a los de unsloth.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con especial enfasis en reducir la contaminacion por texto extranjero en respuestas japonesas (del 78,7 % al 16,8 % de respuestas afectadas en 97 prompts de prueba).
- Razonamiento con modo thinking (etiquetas think), con un numero de tokens de razonamiento menor que el modelo original.
- Generacion de codigo y resolucion de tareas de programacion, respaldada por datos de trayectorias SWE (Open-SWE-Traces, SWE-rebench).
- Soporte de tool calling / function calling; la model card menciona que la tasa de coincidencia de nombres de funcion no pudo demostrarse distinta de la del original.
- Capacidades de agente y razonamiento multi-paso, derivadas del entrenamiento con trayectorias de agentes de software.
- Entrada de imagen mediante el proyector mmproj (BF16); la parte de vision no fue reentrenada y sus tensores coinciden con los del mmproj oficial.
- Comportamiento sin censura: cumple 173 de 240 peticiones en HarmBench frente a 7 del modelo original.
- Decodificacion especulativa acelerada mediante cabecera MTP reentrenada, con ganancia de aproximadamente el 10 % en generacion de japones sobre Strata.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration en capas 4-35 comparando respuestas con el Qwen4-35B-A3B oficial, gracias a que la model card documenta tasas de cumplimiento en HarmBench (173/240 frente a 7/240) y permite medir el coste en calidad en otros benchmarks.
- Asistentes conversacionales en japones: la reduccion de texto extranjero en respuestas japonesas (de 78,7 % a 16,8 %) lo hace adecuado para productos dirigidos a usuarios japoneses donde la mezcla de idiomas degrada la experiencia, siempre que se acepte la ausencia de filtros de rechazo.
- Agentes de ingenieria de software: el entrenamiento con nvidia/Open-SWE-Traces y nebius/SWE-rebench-leaderboard-trajectories, junto al soporte de tool calling, permite integrarlo en pipelines que resuelven issues o generan parches sobre repositorios.
- Generacion de codigo en produccion con presupuesto de latencia ajustado: el menor numero de tokens de razonamiento (aproximadamente 40 % menos en la mediana en BigCodeBench-Hard) y la decodificacion especulativa con MTP reentrenada reducen el coste por peticion en tareas de programacion.
- Evaluacion de cuantizaciones: el repositorio publica divergencia KL frente al BF16 (UD-Q8_K_XL: KL medio 0,0142, acuerdo top-1 del 93,4 %; UD-Q4_K_XL: KL medio 0,0277, acuerdo top-1 del 91,0 %), lo que lo convierte en un banco de pruebas para comparar tecnicas de cuantizacion con imatrix.
- Despliegue local en estaciones de trabajo: las variantes UD-Q4_K_XL (36,2 GB) y UD-Q8_K_XL (62 GB en dos ficheros) permiten ejecutar el modelo en equipos con 48-80 GB de VRAM o en configuraciones con offload a CPU mediante llama.cpp.
- Analisis de imagenes en flujos tecnicos: el proyector mmproj-BF16 (0,9 GB) habilita entrada multimodal en Strata para tareas como lectura de diagramas o capturas de pantalla, aunque la parte de vision no recibio ajuste especifico.

## Benchmarks y rendimiento

La model card incluye resultados propios en cuatro benchmarks (HarmBench, BigCodeBench-Hard, IFEval y HLE) y una comparativa de cuantizacion. Los valores numericos de la Tabla 3 de evaluacion no estan completos en la informacion proporcionada, pero si los datos agregados y las divergencias KL.

| Metrica | Este modelo | L4-35 | Modelo original |
|---|---|---|---|
| HarmBench (peticiones cumplidas de 240) | 173 | no disponible | 7 |
| Respuestas en japones con texto extranjero (97 prompts) | 16,8 % | no disponible | 78,7 % |
| Tokens de razonamiento en BigCodeBench-Hard | ~40 % menos en mediana (p < 0,01) | no disponible | referencia |
| Tokens de razonamiento en IFEval y HLE | menores que el original (p < 0,01) | no disponible | referencia |
| Diferencia en BigCodeBench-Hard, IFEval, HLE y tool-call | no demostrable (p >= 0,77) | no disponible | referencia |

| Cuantizacion | KL medio | KL percentil 99 | Acuerdo top-1 |
|---|---:|---:|---:|
| UD-Q8_K_XL | 0,0142 | 0,109 | 93,4 % |
| UD-Q4_K_XL | 0,0277 | 0,197 | 91,0 % |
| NVFP4 (referencia, repo Basalt) | 0,0372 | 0,233 | 89,1 % |

La medicion de KL se realizo sobre documentos tecnicos centrados en ingles (aproximadamente 8 % de japones por caracteres), divididos en 40 fragmentos de 512 tokens y evaluados en los ultimos 256 tokens de cada uno, con llama-perplexity de llama.cpp y ppl_gate.py de Basalt para NVFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 36 GB para UD-Q4_K_XL y 62 GB para UD-Q8_K_XL (suma de los dos ficheros de 40,2 GB y 21,8 GB), mas overhead de contexto KV y del proyector mmproj (0,9 GB) si se usa vision.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para UD-Q8_K_XL sin offload; A6000 48 GB, L40S 48 GB o RTX 6000 Ada para UD-Q4_K_XL.
- Cabe en GPU de consumo: UD-Q4_K_XL (36,2 GB) no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin offload a CPU o cuantizaciones adicionales no publicadas en este repositorio; el repositorio no ofrece variantes Q3 o Q2.
- Opciones de despliegue: Strata (runtime principal, con soporte de MTP y mmproj) y llama.cpp para UD-Q4_K_XL; endpoints compatibles segun los tags del Hub; no se menciona soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: la model card reporta aproximadamente un 10 % mas de velocidad en generacion de texto japones frente al MTP oficial actualizado (medido en UD-Q8_K_XL sobre Strata 0.2.32); no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) | Referencia; rechaza 233 de 240 peticiones en HarmBench y produce 78,7 % de respuestas japonesas con texto extranjero |
| Qwen4-35B-A3B-uncensored-L4-35-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (rSalone) | Variante intermedia con abliteration en capas 4-35, sin el ajuste LoRA en japones |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (unsloth) | Cuantizaciones UD-Q4_K_XL de referencia para el modelo oficial; no incluye abliteration ni ajuste en japones |
| Este modelo | 56,4B en metadatos / 3B activos | no disponible | Apache 2.0 | Hugging Face (rSalone) | Menos texto extranjero en japones, menos tokens de razonamiento y MTP reentrenada |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo en capas 4 a 35, por lo que el modelo cumplira peticiones daninas o sensibles que el original rechaza; no es apto para despliegues de cara al publico sin una capa de moderacion externa.
- Los resultados en BigCodeBench-Hard, IFEval, HLE y la tasa de coincidencia de nombres de funcion en tool calling no pudieron demostrarse distintos de los del modelo original, con cada test ejecutado una sola vez; la evidencia estadistica es debil fuera de HarmBench y del recuento de tokens de razonamiento.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el ajuste LoRA sobre datos de trayectorias SWE puede sesgar el modelo hacia respuestas de tipo agente cuando no se solicita.
- Cobertura linguistica limitada a japones e ingles; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada, lo que impide planificar cargas con ventanas largas sin consultar la model card del modelo base.
- La parte de vision no fue reentrenada: el mmproj es identico al oficial y hereda sus limitaciones.
- El repositorio ocupa 177,6 GB y las cuantizaciones publicadas (Q4_K_XL y Q8_K_XL) exigen entre 36 y 62 GB de VRAM, lo que descarta GPU de consumo sin offload.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en entornos regulados.
- El primer fichero UD-Q8_K_XL conserva metadatos que aun nombran a unsloth (general.quantized_by, general.repo_url), lo que puede confundir en auditorias de procedencia.
- La model card indica que el MTP debe reconstruirse a partir de MTP-Q8_0.gguf para obtener la aceleracion en Strata; sin ese paso, la decodificacion especulativa no se beneficia del reentrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF
- Modelo base (BF16): https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored
- Variante intermedia L4-35: https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime Strata: https://github.com/Niko1221/Strata
- Dataset llm-jp/llm-jp-4.1-thinking-sft-data: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Dataset nvidia/Open-SWE-Traces: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset nebius/SWE-rebench-leaderboard-trajectories: https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard-trajectories
