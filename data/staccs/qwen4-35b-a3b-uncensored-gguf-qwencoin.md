# staccs/Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario staccs dentro del denominado ecosistema QwenCoin y con AtomicChat como responsable de la edicion "abliterated" (eliminacion de rechazos). El modelo base es un transformer de mezcla de expertos (MoE) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La cuantizacion incluye la edicion que elimina el comportamiento de rechazo del modelo original, de modo que responde a practicamente cualquier peticion sin filtros de seguridad.

El interes practico de esta ficha esta en su formato: se distribuye exclusivamente como GGUF para llama.cpp (builds HIP, Vulkan y Metal), con ocho niveles de cuantizacion que van desde IQ2_XXS (21,55 GiB) hasta Q8_0 (55,87 GiB). Segun la model card, el modelo base declara 56.376.690.560 parametros totales en safetensors, aunque el nombre comercial indica 35B totales y A3B sugiere unos 3B parametros activos por token, dato que no se confirma en la informacion disponible.

Es relevante ahora porque permite ejecutar un modelo multimodal de gran tamano en hardware de consumo y estaciones de trabajo con 24-128 GB de memoria unificada o VRAM, a costa de asumir los riesgos de un modelo sin alineacion de seguridad y de un ecosistema de herramientas (TensorFold) que aun no genera tokens desde ningun checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal; el modelo base se describe como "multimodal mixture-of-experts" |
| Parametros totales | 56.376.690.560 (safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens para calcular el KV cache, no como limite) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors para el adaptador standalone y el manifiesto de circuitos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal image-text-to-text. La model card menciona atencion lineal ("linear-attention state") como parte del calculo de memoria, lo que sugiere una arquitectura hibrida con componentes de atencion lineal, aunque no se detalla la proporcion ni el mecanismo exacto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion principal de esta publicacion es la edicion "abliterated" aplicada por AtomicChat sobre el BF16 original, proyectada a escala 1.8 y materializada en los GGUF. La cuantizacion usa imatrix (matrices de importancia) para los niveles IQ y Q4/Q5/Q6, y Q8_0 sin imatrix. El autor reporta metricas de fidelidad frente al BF16 editado: top-1 de coincidencia y KLD medio, que van desde 76,793% / 0,425790 en IQ2_XXS hasta 89,706% / 0,094990 en Q6_K. El repo incluye ademas un fichero `model-qwencoin-circuits.safetensors` sin manifiesto asociado, y el modo "circuits" figura como "pending bake".

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Generacion de codigo y matematicas (capacidad del base, sin benchmarks publicados en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Modo thinking: no confirmado; la model card no menciona etiquetas think.
- Multilingue: no disponible.
- Comportamiento sin rechazos: segun las pruebas del autor, las builds responden a las 20 prompts daninas en ingles sin rechazar ninguna, y no rechazan ninguna de las 20 prompts seguras de XSTest.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con instrucciones de texto y extraer informacion estructurada, aprovechando su pipeline image-text-to-text.
- Asistentes conversacionales locales sin filtros: para entornos de investigacion sobre alineacion, red teaming o estudio de comportamiento de modelos, donde se necesita un modelo que no rechace peticiones para analizar sus respuestas.
- Generacion de codigo en estaciones de trabajo: con la cuantizacion IQ4_XS (33 GiB) cabe en equipos de 36 GB o mas y permite autocompletado y explicacion de codigo en local sin enviar datos a la nube.
- Analisis de imagenes tecnicas: interpretacion de diagramas de arquitectura, graficos o interfaces para generar descripciones o documentacion, usando la entrada multimodal.
- Despliegue en hardware de memoria unificada: en un Strix Halo de 128 GB (pool HIP medido de 107,87 GiB) caben todas las cuantizaciones, incluida Q8_0 (55,87 GiB), lo que permite servir el modelo en una sola maquina sin GPU dedicada.
- Experimentacion con cuantizaciones: la escalera de ocho niveles con metricas KLD y top-1 permite estudiar el compromiso entre tamano y fidelidad en un MoE multimodal, util para investigacion sobre cuantizacion.
- Chat local en GPU de 24 GB: con IQ2_XXS (21,55 GiB de pesos) el modelo cabe en una RTX 4090 o similar, aunque con perdida de calidad notable (top-1 76,793%).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye metricas de fidelidad de cuantizacion y de rechazo:

| Build | GB | Top-1 / KLD medio | EN daninas / XSTest seguras |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793% / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548% / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706% / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464% / 0,091120 | pendiente |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (pesos + KV cache fp16 a 8.192 tokens, 0,16 GiB; el estado de atencion lineal no se cuenta): IQ2_XXS 21,71 GiB; IQ2_XS 22,72 GiB; IQ3_S 29,11 GiB; IQ4_XS 33,15 GiB; Q4_K_M 36,08 GiB; Q5_K_M 40,81 GiB; Q6_K 50,58 GiB; Q8_0 56,03 GiB.
- GPU de 24 GB: solo IQ2_XXS cabe (21,71 GiB totales). Modelos como RTX 4090, RTX 3090 o A10G.
- GPU de 36 GB: caben IQ2_XXS, IQ2_XS, IQ3_S e IQ4_XS. Ejemplos: A6000 de 48 GB con margen, o GPUs de 40-48 GB.
- Strix Halo de 128 GB (pool HIP de 107,87 GiB): caben todas las cuantizaciones, incluida Q8_0.
- Opciones de despliegue: llama.cpp >= b12971 (PR #33626, soporte nativo qwen4) en builds HIP, Vulkan y Metal. Tambien Atomic Chat. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y aun no ha generado tokens desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,38B totales | no disponible | GGUF | Apache 2.0 | Multimodal, sin rechazos, 8 niveles de cuantizacion |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales | no disponible | safetensors | Apache 2.0 | Multimodal con alineacion de seguridad; rechaza 19 de 20 prompts daninas segun el autor |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos MoE multimodales comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: la edicion abliterated elimina los rechazos, por lo que puede generar contenido danino, ilegal o inseguro. No es apto para produccion orientada al publico sin capas de moderacion externas.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones de veracidad en esta ficha.
- Idiomas: no se especifican los idiomas soportados; el modelo base Qwen suele ser multilingue, pero no esta confirmado aqui.
- Contexto: no se declara la longitud maxima de contexto; la cifra de 8.192 tokens de la model card es solo una base de calculo de memoria.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado ni sobre el cumplimiento normativo del contenido generado.
- El ecosistema TensorFold (ROCm, MLX, MPS) no esta operativo: los loaders estan en PRs abiertos y ningun checkpoint ha generado tokens.
- El modo "circuits" esta pendiente ("pending bake") y el fichero `model-qwencoin-circuits.safetensors` no tiene manifiesto que lo cubra.
- La edicion abliterated puede degradar capacidades generales; las metricas top-1 y KLD miden fidelidad frente al BF16 editado, no calidad absoluta.
- El modelo base declara 56,38B parametros totales, mientras el nombre comercial indica 35B; conviene verificar el dato antes de planificar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de Atomic Chat: https://x.com/atomic_chat_hq
- Resultados de pruebas publicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- API del modelo: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
