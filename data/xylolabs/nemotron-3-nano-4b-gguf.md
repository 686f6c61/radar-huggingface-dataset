# Xylolabs/Nemotron-3-Nano-4B-GGUF

## Resumen

Nemotron-3-Nano-4B-GGUF es la version cuantizada en formato GGUF del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de lenguaje pequeno (SLM) de 3.973.556.832 parametros entrenado desde cero por NVIDIA Corporation entre diciembre de 2025 y enero de 2026. La cuantizacion ha sido realizada por Xylolabs mediante imatrix, generando 10 ficheros GGUF con distintos niveles de compresion (desde Q8_0 de 4,23 GB hasta IQ2_M de 2,18 GB) para facilitar su ejecucion en hardware con recursos limitados.

El modelo base esta disenado como un modelo unificado para tareas de razonamiento y no razonamiento: genera primero una traza de razonamiento y luego una respuesta final, un comportamiento que puede controlarse mediante system prompt. Su relevancia actual radica en que permite ejecutar un modelo de NVIDIA con capacidades de razonamiento en GPU de consumo o incluso en CPU, gracias a la cuantizacion GGUF compatible con llama.cpp.

La ficha se centra en la version cuantizada distribuida por Xylolabs, aunque incluye la informacion disponible del modelo base proporcionada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje transformer segun la model card del base; no se detalla) |
| Parametros totales | 3.973.556.832 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

La model card del modelo base indica que NVIDIA-Nemotron-3-Nano-4B-BF16 es un modelo de lenguaje pequeno entrenado desde cero por NVIDIA, disenado como modelo unificado para tareas de razonamiento y no razonamiento. No se proporcionan detalles sobre el tipo de arquitectura (transformer, MoE, SSM o hibrida) ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO. La fecha de corte de los datos de preentrenamiento es septiembre de 2024.

La version distribuida por Xylolabs es una cuantizacion GGUF con imatrix del checkpoint BF16 `dfaf35de3e` de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16. Xylolabs publica metricas de divergencia KL frente al modelo BF16 medidas en NVIDIA H200 con llama.cpp (build b13270, `-ngl 99`) sobre WikiText-2, chat y texto held-out. La cuantizacion Q8_0 alcanza una KL media de 0,00069 con un 98,64% de acuerdo top-1, mientras que Q4_K_M obtiene una KL media de 0,00939 con un 94,99% de acuerdo top-1. Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) estan marcadas como destinadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento controlable mediante system prompt: el modelo genera una traza de razonamiento antes de la respuesta final, o puede configurarse para responder directamente sin traza intermedia.
- Modo de razonamiento y modo no razonamiento unificados en un mismo modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion local en equipos con GPU de consumo: los ficheros Q4_K_M (2,84 GB) o IQ4_XS (2,41 GB) permiten ejecutar el modelo en tarjetas con 4-6 GB de VRAM mediante llama.cpp, algo inviable con el checkpoint BF16 original.
- Despliegue en CPU y entornos sin GPU: las cuantizaciones de menor tamano (IQ3_XXS de 2,23 GB, IQ2_M de 2,18 GB) permiten inferencia en servidores o portatiles sin acelerador dedicado, a costa de una mayor divergencia KL (0,05011 y 0,08113 respectivamente).
- Asistentes conversacionales locales: el modelo esta etiquetado como conversational y puede integrarse en aplicaciones de chat mediante llama-cli o llama-server, manteniendo la conversacion en local sin enviar datos a servicios externos.
- Razonamiento con control de coste computacional: al poder desactivar la traza de razonamiento via system prompt, el modelo puede usarse en escenarios donde la latencia importa mas que la precision en prompts complejos.
- Prototipado e investigacion: el modelo base forma parte de la familia Nemotron 3 de NVIDIA, con datasets de preentrenamiento y post-entrenamiento publicados en Hugging Face, lo que facilita experimentos reproducibles sobre modelos pequenos de razonamiento.
- Evaluacion de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv con numeros brutos de KL y acuerdo top-1, utiles para seleccionar el compromiso tamano/precision adecuado en un pipeline de despliegue.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con llama.cpp (b13270, `-ngl 99`):

| Cuantizacion | Fichero | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL media | Top-1 | Respuestas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | Nemotron-3-Nano-4B-Q8_0.gguf | 4,23 GB | 0,00073 | 0,00059 | 0,00076 | 0,00069 | 98,64% | 7/7 |
| Q6_K | Nemotron-3-Nano-4B-Q6_K.gguf | 3,93 GB | 0,00112 | 0,00094 | 0,00113 | 0,00106 | 98,26% | 7/7 |
| Q5_K_M | Nemotron-3-Nano-4B-Q5_K_M.gguf | 3,09 GB | 0,00450 | 0,00402 | 0,00462 | 0,00438 | 96,67% | 7/7 |
| Q5_K_S | Nemotron-3-Nano-4B-Q5_K_S.gguf | 3,04 GB | 0,00490 | 0,00436 | 0,00507 | 0,00478 | 96,49% | 7/7 |
| Q4_K_M | Nemotron-3-Nano-4B-Q4_K_M.gguf | 2,84 GB | 0,00964 | 0,00890 | 0,00962 | 0,00939 | 94,99% | 7/7 |
| Q4_K_S | Nemotron-3-Nano-4B-Q4_K_S.gguf | 2,77 GB | 0,01046 | 0,00958 | 0,01040 | 0,01015 | 94,84% | 7/7 |
| IQ4_XS | Nemotron-3-Nano-4B-IQ4_XS.gguf | 2,41 GB | 0,02230 | 0,01911 | 0,02289 | 0,02143 | 92,60% | 7/7 |
| Q3_K_M | Nemotron-3-Nano-4B-Q3_K_M.gguf | 2,40 GB | 0,04025 | 0,03566 | 0,04177 | 0,03923 | 90,28% | 6/7 |
| IQ3_XXS | Nemotron-3-Nano-4B-IQ3_XXS.gguf | 2,23 GB | 0,04960 | 0,05323 | 0,04752 | 0,05011 | 89,09% | 7/7 |
| IQ2_M | Nemotron-3-Nano-4B-IQ2_M.gguf | 2,18 GB | 0,08064 | 0,08136 | 0,08137 | 0,08113 | 86,46% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun el fichero GGUF elegido, entre aproximadamente 2,2 GB (IQ2_M) y 4,2 GB (Q8_0) de pesos, mas la memoria para el contexto KV. Para Q4_K_M se parte de 2,84 GB de pesos.
- GPU recomendadas: las mediciones publicadas se realizaron en NVIDIA H200, pero el modelo esta pensado para ejecutarse tambien en GPU de consumo. Cualquier GPU con 4-6 GB de VRAM puede alojar Q4_K_M o inferiores; Q6_K y Q8_0 requieren alrededor de 4-5 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 (12 GB) o superiores; las cuantizaciones de 2-3 GB caben incluso en GPU de 4 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el modelo esta marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-GGUF (este) | ~4B | no disponible | NVIDIA Nemotron Open Model License | GGUF cuantizado | Hugging Face (Xylolabs) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | NVIDIA Nemotron Open Model License | safetensors BF16 | Hugging Face (NVIDIA) |
| Alternativas de ~4B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona una "rival table" en BENCHMARKS.md, pero su contenido no esta incluido en la informacion proporcionada, por lo que no se pueden detallar alternativas concretas con datos verificables.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo BF16: en IQ2_M la KL media sube a 0,08113 y el acuerdo top-1 baja al 86,46%, lo que puede degradar respuestas en tareas complejas.
- Las cuantizaciones marcadas por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) estan destinadas a entornos con memoria limitada y no son recomendables cuando la precision es prioritaria.
- Q3_K_M obtuvo 6/7 respuestas correctas en la evaluacion de Xylolabs, frente a 7/7 del resto.
- La model card del modelo base advierte de que desactivar la traza de razonamiento puede reducir la precision en prompts dificiles que requieren razonamiento.
- La fecha de corte de los datos de preentrenamiento es septiembre de 2024, por lo que el modelo no conoce informacion posterior.
- La licencia NVIDIA Nemotron Open Model License es de tipo "other" y no es una licencia permisiva estandar; es necesario revisar sus terminos antes de uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni requisitos especificos de atribucion en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de post-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Papers referenciados en los tags: arxiv:2511.16664, arxiv:2504.03624, arxiv:2512.20856, arxiv:2512.20848, arxiv:2412.02595
