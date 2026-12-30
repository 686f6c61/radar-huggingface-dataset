# omegaschwyz/GLM-5.4-Uncensored-GSQ-RCO-GGUF

## Resumen

GLM-5.4 Uncensored GSQ-RCO GGUF es una cuantizacion experimental en formato GGUF del modelo GLM-5.4 de Z.ai (publicado originalmente en BF16 como `zai-org/GLM-5.4-BF16`), realizada por AtomicChat y redistribuida bajo el identificador `omegaschwyz/GLM-5.4-Uncensored-GSQ-RCO-GGUF`. Se trata de un modelo de lenguaje de arquitectura MoE con 743.377.032.194 parametros registrados en los metadatos del Hub, orientado a generacion de texto conversacional y distribuido unicamente en cuantizaciones extremadamente agresivas (IQ1_M e IQ2_XXS) para hacer viable la inferencia local de un modelo de este tamano.

La particularidad del build es que incorpora en los propios pesos una edicion de "uncensoring" (eliminacion de respuestas de rechazo) denominada GSQ-RCO, de modo que no requiere aplicar un LoRA adicional. El repositorio pesa 396,4 GB e incluye dos variantes: IQ1_M (185,00 GB repartidos en cinco ficheros GGUF) e IQ2_XXS (211,42 GB repartidos en seis ficheros). Ambas sumas SHA-256 estan publicadas para verificacion.

El interes actual radica en que permite ejecutar un modelo MoE de ~743.000 millones de parametros en hardware local mediante cuantizacion de 1 a 2 bits, aunque con las contrapartidas habituales: perdida de calidad, requisitos de runtime muy especificos (soporte de "GLM Loop" en llama.cpp) y una licencia heredada del modelo base que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con "GLM Loop": de los 78 bloques de pesos, 28 se ejecutan dos veces con entradas de cache KV separadas) |
| Parametros totales | 743.377.032.194 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de despliegue usan `-c 4096`) |
| Tipos de cuantizacion | GGUF IQ1_M (185,00 GB, 5 partes) e IQ2_XXS (211,42 GB, 6 partes); cuantizacion con imatrix |
| Idiomas soportados | no disponible |
| Licencia | other (`glm-5.4`, heredada de `zai-org/GLM-5.4-BF16`) |
| Formato de pesos | GGUF (multiparte, safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo base es GLM-5.4 de Z.ai, una arquitectura MoE de tipo transformer con una innovacion estructural denominada "GLM Loop": segun la documentacion de AtomicChat, de los 78 bloques de pesos, 28 se ejecutan dos veces con entradas de cache KV independientes. Esta recursion parcial implica que el runtime debe soportar explicitamente ese patron; los autores indican que se necesita una build de llama.cpp con soporte de GLM Loop (PR #35707 del repositorio ggml-org/llama.cpp), y para las pruebas usaron el commit `2f8813f` en las pruebas con GPU y `24cc58d` para verificar logits en CPU con IQ1_M.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base empleo RLHF o DPO. Respecto a la edicion "uncensored", la model card indica que la modificacion de rechazo esta incorporada directamente en los pesos (no requiere LoRA adicional) y que los adaptadores de cribado y ficheros de experimento se publican por separado en `AtomicChat/GLM-5.4-Ablit`. La cuantizacion GSQ-RCO se ha realizado con imatrix sobre el modelo base en BF16, en version exclusivamente de texto.

## Capacidades

- Generacion de texto y conversacion multi-turno (`conversational`, `text-generation`).
- Inferencia en modo chat mediante plantilla Jinja (`--jinja` en llama-server), compatible con endpoints.
- Razonamiento y codigo: capacidades derivadas del modelo base GLM-5.4, aunque no cuantificadas ni evaluadas en la informacion disponible.
- Edicion de rechazo integrada en pesos: el build reduce las respuestas de rechazo del modelo original; segun los autores, IQ1_M elimina mas rechazos que IQ2_XXS.
- Capacidades de agentes y multi-step reasoning: no disponibles de forma verificada; los autores advierten que el soporte de tool calls no esta validado en estos builds.
- Multilingue: no disponible.
- Vision y audio: no disponibles; el autor describe explicitamente la cuantizacion como "text-only".
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local de un modelo de ~743.000 millones de parametros en un nodo con 8 GPU de 40 GB: el build IQ1_M (185 GB) cabe agregado en 320 GB de VRAM; AtomicChat valido generacion con llama-server sobre ocho A100 de 40 GB, lo que permite desplegar un MoE de gran escala sin infraestructura de mayor presupuesto.
- Investigacion sobre tecnicas de cuantizacion extrema: IQ1_M e IQ2_XXS son puntos de medida util para estudiar el impacto de cuantizaciones de 1-2 bits en un MoE de 743.000 millones de parametros, comparando distribuciones del primer token sobre prompts de validacion.
- Estudio de modificaciones de alineamiento y refusal: la edicion GSQ-RCO integrada en pesos permite comparar el comportamiento del modelo editado frente al no editado (`AtomicChat/GLM-5.4-GSQ-RCO-GGUF`) usando los mismos prompts y runtime.
- Evaluacion de runtimes con arquitectura "GLM Loop": util para desarrolladores que quieran validar el soporte de ejecucion doble de 28 de los 78 bloques en llama.cpp (PR #35707) y comprobar la estabilidad de colocacion de capas en recalculos sucesivos.
- Chat conversacional local sin filtros de rechazo: escenarios de generacion creativa o simulacion de personajes donde las politicas de refusal del modelo base resultan limitantes, asumiendo la responsabilidad de moderacion por parte del operador.
- Benchmarking de degradacion por cuantizacion: comparar IQ1_M frente a IQ2_XXS en tareas concretas para decidir el compromiso entre 185 GB y 211 GB de peso en disco y la tasa de rechazos residual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos empiricos de la informacion proporcionada son de estabilidad numerica: con IQ2_XXS y la misma colocacion de capas, 15 prompts de validacion produjeron distribuciones identicas del primer token tanto en el build de un solo fichero como en el de seis partes; una recarga de un shard del build editado cambio el token top en 4 de 15 prompts (KL top-50 media de 0,156), y una recarga del build sin editar lo cambio en 1 de 15 (media 0,056). Para IQ1_M, ocho entradas cortas en CPU dieron logits identicos con el commit `24cc58d`.

## Requisitos de hardware

- VRAM para inferencia: el build IQ1_M ocupa 185,00 GB y el IQ2_XXS 211,42 GB; estas cifras excluyen cache KV y buffers del runtime.
- Configuracion recomendada: ocho GPU A100 de 40 GB (320 GB agregados), configuracion utilizada por AtomicChat para las pruebas con `-ngl 999`.
- GPU consumer: no cabe en una GPU consumer individual; el propio autor describe como propuesta pendiente un escenario de GPU de 12 GB con 32 o 64 GB de RAM y offload a NVMe.
- Runtime: llama-server de llama.cpp con soporte de GLM Loop (PR #35707); ejemplo indicado por los autores: `llama-server -m ...-00001-of-00005.gguf -ngl 999 -c 4096 -np 1 --jinja --host 127.0.0.1 --port 8080`. Solo se carga la primera parte y las demas deben permanecer en el mismo directorio.
- Descarga: `hf download AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF` con patrones por variante. Requiere al menos 185 GB libres (IQ1_M) o 211,42 GB (IQ2_XXS).
- Latencia y throughput: no disponibles.
- Nota de fiabilidad: los autores advierten que llama-server puede cambiar la colocacion de GPU al recargar si el buffer de computo CUDA no entra en el intento de pipeline-parallel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 Uncensored GSQ-RCO GGUF (este) | 743,38 mil millones | no disponible | GGUF IQ1_M / IQ2_XXS | other (glm-5.4) | GGUF multipla |
| GLM-5.4 GSQ-RCO GGUF (AtomicChat) | 743,38 mil millones | no disponible | GGUF GSQ-RCO | other (glm-5.4) | GGUF |
| GLM-5.3 GGUF (AtomicChat) | no disponible | no disponible | GGUF | no disponible | GGUF |
| GLM-5.4-BF16 (zai-org) | 743,38 mil millones | no disponible | BF16 (sin cuantizar) | other (glm-5.4) | pesos BF16 |

## Limitaciones y advertencias

- Cuantizacion extrema (1-2 bits): la perdida de calidad frente al BF16 no esta medida en la informacion disponible; IQ1_M elimina mas rechazos que IQ2_XXS segun los propios autores, lo que indica comportamientos distintos entre builds.
- Soporte de runtime limitado: requiere una build de llama.cpp con GLM Loop (PR #35707) y, para las pruebas con GPU, un commit concreto; el propio autor indica que el soporte de GLM-5.4 para Atomic Chat y llama.cpp esta en desarrollo.
- Advertencia explicita de estabilidad: la colocacion de capas en llama-server puede variar entre recargas si el buffer de computo no cabe, alterando la salida del primer token (4 de 15 prompts en una recarga del build editado).
- Licencia: `other` con nombre `glm-5.4`; las condiciones comerciales dependen integramente del fichero LICENSE del modelo base y no se resumen en la informacion disponible.
- Filtros de seguridad modificados: el build ha eliminado respuesta de rechazo en pesos, por lo que el operador asume la responsabilidad de moderacion y de cumplimiento normativo.
- Solo texto: no hay soporte de vision ni audio en esta cuantizacion.
- Idiomas y longitud de contexto no documentados: los ejemplos usan ventana de 4096 tokens.
- Requisito de disco y memoria muy alto: 185-211 GB solo en pesos, ademas de cache KV y buffers.
- Idoneidad para produccion no verificada: no hay benchmarks publicados ni evaluacion de tool calling o agentes con estos builds.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/omegaschwyz/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Repositorio de referencia del cuantizador: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Modelo base en BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/cc29741e07738f2658a64edb0279031cff54cac4/LICENSE
- Sumas SHA-256: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Adaptadores y ficheros de experimento: https://huggingface.co/AtomicChat/GLM-5.4-Ablit
- Build sin editar: https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF
- GGUFs de la version anterior: https://huggingface.co/AtomicChat/GLM-5.3-GGUF
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_glm_5_4&utm_content=btn_atomic
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- llama.cpp PR #35707 (soporte GLM Loop): https://github.com/ggml-org/llama.cpp/pull/35707
- Commit de pruebas GPU: https://github.com/AtomicBot-ai/llama.cpp/commit/2f8813fff5d54c2c8fbf736daddb16d0b0650890
- Commit de verificacion CPU: https://github.com/AtomicBot-ai/llama.cpp/commit/24cc58d7fc4d439bc5a736f8c1813ef7aefece57
- API de modelos sin censura: https://aimlapi.com/uncensored-ai
