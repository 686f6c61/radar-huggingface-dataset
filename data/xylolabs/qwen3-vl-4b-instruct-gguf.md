# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen3-VL-4B-Instruct, producidas por Xylolabs y calibradas con imatrix para su uso en llama.cpp. El modelo base es un transformer multimodal (vision-lenguaje) de 4.022.468.096 parametros que combina un LLM de la familia Qwen3 con un codificador visual, y esta disenado para tareas de generacion de texto y comprension de imagenes en un formato compacto.

El repositorio ofrece un rango amplio de cuantizaciones, desde IQ1_S (1,06 GB) hasta Q8_0 (4,28 GB), junto con archivos mmproj (Q8_0 y BF16) para el procesamiento multimodal. La relevancia practica de esta ficha reside en que permite ejecutar un modelo vision-lenguaje de 4B en GPUs de consumo de 8 GB o en Apple Silicon, con contextos de hasta 32K, manteniendo una calidad medible frente al referencia BF16.

La licencia Apache 2.0 del modelo base facilita el uso comercial, y el formato GGUF lo hace compatible con el ecosistema llama.cpp, Ollama y servidores compatibles con endpoints de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador visual), segun modelo base Qwen3-VL-4B-Instruct |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (para configuracion Q8_0 en 8 GB) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal de la familia Qwen3-VL, que integra un modelo de lenguaje con un codificador de vision para tareas de comprension de imagenes y generacion de texto condicionada por imagenes. Esta ficha corresponde a la version cuantizada en GGUF, no al entrenamiento original: el proceso realizado por Xylolabs consiste en cuantizacion calibrada con imatrix sobre el checkpoint `ebb281ec` del modelo base, con el objetivo de preservar la fidelidad respecto al BF16 en rangos de bits bajos.

La model card reporta metricas de fidelidad frente al GGUF BF16 de referencia sobre WikiText-2 y prosa reservada (held-out), mediante divergencia KL media y acuerdo top-1 de token. Los resultados muestran una degradacion progresiva y controlada: Q4_K_M alcanza 92,48% de acuerdo top-1 en WikiText-2 y 92,32% en held-out, Q5_K_M sube a 95,50% en ambos conjuntos y Q8_0 llega a 98,22% y 98,19% respectivamente. Las cuantizaciones de 1-2 bits (IQ1_S a Q2_K) presentan una caida notable de fidelidad (30,01% top-1 para IQ1_S; 76,05% para Q2_K). No se dispone de detalles sobre el dataset de entrenamiento del modelo base, el uso de RLHF/DPO ni innovaciones tecnicas especificas en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato instruct.
- Procesamiento multimodal de imagenes mediante el archivo mmproj (Q8_0 o BF16) con `llama-mtmd-cli` o `--mmproj` en llama-cli.
- Razonamiento y comprension de texto derivados del modelo base Qwen3-VL-4B-Instruct.
- Capacidad de codigo y matematicas heredada del modelo base (no se detallan benchmarks en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados en el repositorio).
- Modo thinking: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints de texto (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local en equipos de consumo: con Q4_K_M (2,50 GB) el modelo cabe en GPUs de 8 GB y permite ejecutar un chatbot instruct con contexto amplio sin depender de la nube, usando `llama-cli -hf Xylolabs/Qwen3-VL-4B-Instruct-GGUF:Q4_K_M`.
- Analisis de imagenes en local: combinando el GGUF con `mmproj-Qwen3-VL-4B-Instruct-Q8_0.gguf` (0,45 GB) mediante `llama-mtmd-cli`, se pueden hacer preguntas sobre capturas, diagramas o fotos en un portatil con Apple Silicon o GPU de 8 GB.
- Prototipado de pipelines de vision-lenguaje: util para validar prompts y flujos multimodales antes de escalar a un modelo mayor, gracias a la baja huella de memoria de las cuantizaciones IQ3/IQ4.
- Despliegue en entornos con restricciones de VRAM: las variantes IQ2/IQ3 (1,25-1,96 GB) permiten ejecutar el modelo en GPUs de 4 GB o en CPUs con llama.cpp, a costa de una menor fidelidad (68-86% top-1).
- Generacion de codigo y asistencia tecnica offline: el modelo base Qwen3-VL-4B-Instruct ofrece capacidades de codigo; en formato Q5_K_M o Q6_K se mantiene alta fidelidad (95-96% top-1) para tareas de autocompletado y explicacion de codigo en entornos sin conexion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 por cuantizacion, lo que facilita elegir el punto de equilibrio tamano/calidad para un caso concreto en produccion.
- Integracion en servidores compatibles con endpoints de texto: el tag `endpoints_compatible` permite servir el GGUF desde backends que consumen modelos GGUF para aplicaciones de chat.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo base. Si publica metricas de fidelidad de cuantizacion frente al BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 2,790621 | 30,01% | 3,201127 | 21,18% |
| IQ1_M | 1,13 GB | 1,837741 | 42,93% | 2,014792 | 38,32% |
| IQ2_XXS | 1,25 GB | 0,991356 | 59,08% | 1,138719 | 55,83% |
| IQ2_XS | 1,35 GB | 0,581805 | 68,42% | 0,639814 | 66,99% |
| IQ2_S | 1,42 GB | 0,491058 | 70,79% | 0,539476 | 69,16% |
| IQ2_M | 1,51 GB | 0,362293 | 74,77% | 0,414050 | 72,99% |
| Q2_K | 1,67 GB | 0,336552 | 76,05% | 0,353277 | 75,66% |
| IQ3_XXS | 1,67 GB | 0,223205 | 79,95% | 0,230852 | 80,12% |
| IQ3_S | 1,90 GB | 0,116309 | 85,41% | 0,115448 | 85,91% |
| IQ3_M | 1,96 GB | 0,113538 | 85,72% | 0,107317 | 85,93% |
| Q3_K_M | 2,08 GB | 0,109679 | 86,50% | 0,107540 | 86,75% |
| IQ4_XS | 2,27 GB | 0,040277 | 91,82% | 0,036905 | 91,78% |
| IQ4_NL | 2,38 GB | 0,037630 | 91,76% | 0,036000 | 91,61% |
| Q4_K_S | 2,38 GB | 0,037197 | 91,94% | 0,037601 | 91,64% |
| Q4_K_M | 2,50 GB | 0,034793 | 92,48% | 0,031710 | 92,32% |
| Q5_K_M | 2,89 GB | 0,014166 | 95,50% | 0,012058 | 95,50% |
| Q6_K | 3,31 GB | 0,005376 | 96,76% | 0,005425 | 96,53% |
| Q8_0 | 4,28 GB | 0,001742 | 98,22% | 0,001975 | 98,19% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,1 GB (IQ1_S) hasta ~4,3 GB (Q8_0) solo para los pesos; anadir ~0,45 GB para `mmproj-Qwen3-VL-4B-Instruct-Q8_0.gguf` si se usa vision, mas la memoria de contexto (KV cache).
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090, A100, H100) para cuantizaciones Q4_K_M a Q8_0; GPUs de 4 GB solo con IQ2/IQ3.
- Cabe en GPU de consumo: si, con Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) en GPUs de 8 GB; con Q8_0 (4,28 GB) en GPUs de 8 GB segun la model card, con contexto de hasta 32K.
- Apple Silicon: compatible, segun la model card, con hasta 32K de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (formato GGUF), y servidores compatibles con endpoints de texto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | 4,02B | hasta 32K | Apache 2.0 | GGUF (multitud de cuantizaciones) | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4,02B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-VL-4B-Instruct | 4,02B | no disponible | Apache 2.0 | GGUF | no disponible |

La comparativa con alternativas de otros autores no se ha podido completar con datos verificados en la informacion proporcionada; el principal diferenciador de este repositorio es su calibracion con imatrix y la publicacion de metricas de fidelidad por cuantizacion.

## Limitaciones y advertencias

- Las cuantizaciones de muy baja precision (IQ1_S a Q2_K) degradan gravemente la fidelidad: IQ1_S solo alcanza 30,01% de acuerdo top-1 en WikiText-2, por lo que no son recomendables para tareas sensibles a la calidad.
- El modelo base es de 4B parametros: su capacidad de razonamiento complejo y conocimiento factual es inferior a modelos mayores; se desconoce el nivel concreto de alucinacion sin benchmarks publicados.
- No se han publicado datos sobre sesgos, idiomas soportados ni rendimiento multilingue en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-4B-Instruct y de sus dependencias.
- El soporte de tool calling, agentes y modo thinking no esta documentado en la informacion disponible; no debe asumirse en produccion sin validacion.
- El uso multimodal requiere cargar el archivo mmproj adicional, lo que incrementa la memoria y anade un paso de configuracion en llama.cpp.
- Las metricas de fidelidad se miden sobre texto (WikiText-2 y prosa held-out); no hay evaluacion equivalente para la parte visual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
