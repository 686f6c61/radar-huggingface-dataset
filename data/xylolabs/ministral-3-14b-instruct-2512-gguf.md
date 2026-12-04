# Xylolabs/Ministral-3-14B-Instruct-2512-GGUF

## Resumen

Ministral-3-14B-Instruct-2512-GGUF es una cuantizacion en formato GGUF del modelo Ministral-3-14B-Instruct-2512-BF16, desarrollado originalmente por Mistral AI y cuantizado por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de 13.506.073.600 parametros (aproximadamente 13,5 mil millones) orientado a generacion de texto y conversacion, con licencia Apache 2.0.

Esta version concreta del repositorio incluye una unica cuantizacion IQ4_XS generada con importance matrix (imat), que ocupa 7,411 GB y esta pensada para ejecutarse en GPUs de consumo como la RTX 4090 o la RTX 3090 con 24 GB de VRAM, permitiendo ventanas de contexto de hasta 64K tokens. En hardware con mas memoria (H100, H200, B200, Mac Studio con memoria unificada) la model card indica que se pueden alcanzar contextos de hasta 256K tokens.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 14B en hardware asequible sin renunciar a una calidad cercana al BF16 original: la cuantizacion IQ4_XS-imat mantiene un top-1 agreement del 94,529% frente a BF16 y una divergencia KL de 0,011683 en WikiText-2, lo que la situa entre las mejores opciones de su tamano para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral-3 de Mistral AI); no se detalla en la informacion disponible |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 64K en 24 GB VRAM; hasta 256K en 80 GB o mas (segun model card) |
| Tipos de cuantizacion | IQ4_XS-imat (unica incluida en este repo); la tabla de accuracy referencia tambien Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K, Q2_K_L, UD-Q8_K_XL, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ2_M, UD-IQ2_XXS (estas ultimas de Unsloth, no incluidas en el repo) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo para el modelo base BF16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Ministral-3-14B-Instruct-2512-BF16 mas alla de que se trata de un transformer denso de 13,5 mil millones de parametros y que la model card del cuantizador lo describe como "text-only". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si se documenta con detalle es el proceso de cuantizacion: Xylolabs ha generado una unica cuantizacion IQ4_XS utilizando una importance matrix (imat) de 14,84 MB, lo que mejora ligeramente la fidelidad respecto a la IQ4_XS estandar de Unsloth (KL de 0,011683 frente a 0,011853; top-1 de 94,529% frente a 94,397%). Los ficheros GGUF incluyen el modelo de lenguaje completo, el tokenizer original y la plantilla de chat, pero excluyen explicitamente la torre de vision, por lo que esta version es estrictamente text-only.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y coreano.
- Razonamiento y respuesta a instrucciones en formato chat (la plantilla de chat original se conserva en el GGUF).
- Generacion de codigo y matematicas: capacidad esperable en un modelo Instruct de 14B, aunque no se documentan benchmarks especificos en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues limitadas a en y ko segun los metadatos del repositorio.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: no incluida (la torre de vision se excluye del GGUF).
- Audio: no disponible.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede gestionar dialogos multi-turno con contexto de hasta 64K tokens en una RTX 4090, lo que permite mantener historiales largos sin truncar y desplegarse sin dependencia de la nube.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse con llama.cpp sobre hardware local, permite autocompletar y explicar codigo sin enviar el codigo fuente a terceros, algo critico en entornos regulados.
- Procesamiento de documentos largos: con 64K-256K tokens de contexto, es adecuado para resumir contratos, informes o transcripciones extensas en una sola pasada, sin necesidad de chunking agresivo.
- Prototipado rapido de aplicaciones LLM: la cuantizacion IQ4_XS-imat de 7,4 GB permite iterar en un portatil con GPU de consumo o incluso en CPU, reduciendo el coste de experimentacion frente a alternativas en BF16.
- Despliegue en edge o en estaciones de trabajo sin GPU dedicada: llama.cpp soporta CPU y Metal, por lo que el modelo puede correr en Macs con memoria unificada o en servidores sin acelerador, manteniendo calidad cercana a BF16.
- Fine-tuning ligero o evaluacion comparativa: al estar bajo Apache 2.0 y en formato GGUF, sirve como base para experimentos de cuantizacion, evaluacion de tecnicas de imatrix o comparativas de calidad entre cuantizaciones.
- Traduccion y asistencia bilingue en/ko: aunque el soporte multilingue es limitado, el par ingles-coreano esta explicitamente cubierto y puede emplearse en tareas de traduccion o atencion al cliente en esos idiomas.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de cuantizacion frente a BF16 (WikiText-2 KL y top-1 agreement), que reproducimos para la cuantizacion incluida en este repo y las alternativas mas cercanas:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 14,359 GB | 0,000402 | 98,799% | 0,000447 | 98,775% |
| llama.cpp Q6_K | 11,088 GB | 0,001669 | 97,760% | 0,001675 | 97,755% |
| llama.cpp Q5_K_M | 9,621 GB | 0,003756 | 96,755% | 0,003371 | 96,853% |
| llama.cpp Q4_K_M | 8,239 GB | 0,011679 | 94,775% | 0,010556 | 95,049% |
| Unsloth IQ4_XS | 7,432 GB | 0,011853 | 94,397% | 0,011744 | 94,892% |
| **IQ4_XS-imat (este repo)** | **7,411 GB** | **0,011683** | **94,529%** | **0,011220** | **94,784%** |
| Unsloth Q3_K_M | 6,682 GB | 0,029685 | 91,917% | 0,026567 | 91,863% |
| Unsloth Q2_K | 5,247 GB | 0,104115 | 85,667% | 0,096624 | 86,078% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,4 GB solo para los pesos en IQ4_XS-imat; el consumo real depende del contexto y del backend (KV cache aparte).
- GPU recomendadas segun la model card:
  - RTX 4090 / RTX 3090 (24 GB): contexto de 64K.
  - RTX 5090 (32 GB): contexto de 64K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): contexto de 128K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB unificada): contexto de 256K.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 5090 y en general cualquier GPU con 8 GB o mas de VRAM para contextos moderados.
- Opciones de despliegue: llama.cpp (version `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior), con `llama-cli` y `llama-server`; soporta CUDA, Metal y CPU. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Comando de ejemplo documentado: `./build/bin/llama-cli -m Ministral-3-14B-Instruct-2512-IQ4_XS-imat.gguf --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-GGUF (este) | 13,5B | 64K-256K segun hardware | GGUF IQ4_XS-imat | Apache 2.0 | Hugging Face (Xylolabs) |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 13,5B | no disponible | Safetensors BF16 | Apache 2.0 | Hugging Face (mistralai) |
| Cuantizaciones Unsloth del mismo base (UD-Q4_K_XL, Q4_K_M, IQ4_XS, etc.) | 13,5B | no disponible | GGUF | Apache 2.0 | Hugging Face (Unsloth) |
| Cuantizaciones llama.cpp estandar del mismo base (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | 13,5B | no disponible | GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otras familias (p. ej. Llama, Qwen, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo text-only: la torre de vision del modelo base no se incluye en el GGUF, por lo que no puede procesar imagenes.
- Idiomas limitados a ingles y coreano segun los metadatos; el rendimiento en castellano no esta documentado y podria ser deficiente.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible; se recomienda evaluacion propia antes de uso en produccion.
- La cuantizacion IQ4_XS-imat introduce una divergencia medible frente a BF16 (KL 0,011683; top-1 94,529%), aceptable para la mayoria de usos pero no despreciable en tareas de alta precision.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original de Mistral AI.
- Requiere llama.cpp en version `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior; versiones anteriores pueden no cargar correctamente el fichero.
- El repositorio solo incluye una cuantizacion (IQ4_XS-imat); si se necesita otra, hay que recurrir a los repos de Unsloth o llama.cpp.
- No se documentan capacidades de tool calling ni de agente para esta version; conviene validarlas empiricamente antes de integrarlas en pipelines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF
- Modelo base BF16: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Licencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/blob/main/LICENSE
- llama.cpp (version recomendada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de KL media por tamano: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1 agreement por tamano: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/resolve/main/accuracy-top1-dark.png
