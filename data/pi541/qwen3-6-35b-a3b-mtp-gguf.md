# PI541/Qwen3.6-35B-A3B-MTP-GGUF

## Resumen

Qwen3.6-35B-A3B-MTP-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.6-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y distribuida por el usuario PI541. Se trata de un modelo de lenguaje causal con encoder de vision (image-text-to-text), construido sobre una arquitectura MoE (Mixture of Experts) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token. La variante MTP (Multi-Token Prediction) incorpora decodificacion especulativa nativa que, segun la model card, acelera la inferencia entre 1,5 y 2 veces sin perdida de precision.

El modelo se presenta como la primera variante de pesos abiertos de la serie Qwen3.6, tras el lanzamiento de Qwen3.5 en febrero. Esta orientado a cargas de trabajo de codigo agentico, razonamiento a nivel de repositorio y flujos de trabajo frontend, e incorpora una opcion de "thinking preservation" que retiene el contexto de razonamiento de mensajes historicos. Su ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000 tokens.

La relevancia de esta ficha radica en que combina un modelo de gran tamano con una cuantizacion dinamica (Unsloth Dynamic 2.0) y soporte de MTP en llama.cpp, lo que permite desplegarlo en hardware mas modesto que los pesos originales en safetensors. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; layout hibrido Gated DeltaNet + Gated Attention con MoE |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | GGUF (incluye UD-Q4_K_XL de Unsloth Dynamic 2.0; otras variantes no detalladas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 531,4 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo emplea un transformer hibrido con 40 capas organizadas en un patron de 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Gated Attention -> MoE). La parte de atencion lineal (Gated DeltaNet) usa 32 cabezas para V y 16 para QK con dimension de cabeza 128; la parte de atencion completa (Gated Attention) usa 16 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512. La dimension oculta es 2048 y el vocabulario (padded) alcanza 248.320 tokens.

El entrenamiento combina pre-entrenamiento y post-entrenamiento. La model card menciona que el modelo fue entrenado con multi-step MTP (Multi-Token Prediction), lo que habilita la decodificacion especulativa integrada. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO de forma explicita, aunque la referencia a "post-trained model" sugiere un pipeline de ajuste posterior. Entre las innovaciones destacables figuran la preservacion del contexto de razonamiento entre mensajes y mejoras en el parseo de objetos anidados para tool calling.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens nativos.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante encoder de vision.
- Codigo agentico: razonamiento a nivel de repositorio y flujos de trabajo frontend.
- Tool calling / function calling con mejoras en el parseo de objetos anidados.
- Soporte de agentes y razonamiento multi-paso.
- Modo de preservacion de pensamiento (thinking preservation) para retener contexto de razonamiento historico.
- Decodificacion especulativa MTP integrada (~1,5-2x mas rapida sin perdida de precision).
- Soporte de Developer Role para integracion en Codex, OpenCode y entornos similares.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en IDE y terminal: el modelo puede integrarse en herramientas como Codex u OpenCode gracias al soporte de Developer Role, gestionando contexto de repositorio completo dentro de su ventana de 262K tokens.
- Revision de pull requests a nivel de repositorio: su razonamiento agentico y contexto largo permiten analizar diffs grandes y dependencias cruzadas entre ficheros.
- Generacion de interfaces frontend: la model card destaca mejoras especificas en flujos de trabajo frontend, adecuadas para scaffolding de componentes y refactorizacion de UI.
- Agentes autonomos con tool calling: el parseo mejorado de objetos anidados reduce fallos en llamadas a funciones encadenadas, util en pipelines de automatizacion.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para tareas de extraccion y resumen.
- Despliegue en hardware de consumo: la cuantizacion GGUF UD-Q4_K_XL y el soporte en llama.cpp con MTP permiten ejecutar el modelo en GPUs consumer y en Mac/CPU, habilitando prototipado local.
- Desarrollo iterativo con contexto persistente: la opcion de thinking preservation reduce el coste de repetir razonamiento en sesiones largas de depuracion.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos (Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Qwen3.6-35B-A3B) en la seccion de lenguaje, pero los valores numericos no estan disponibles en la informacion proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; depende de la cuantizacion GGUF elegida. La variante UD-Q4_K_XL es la recomendada en la guia de llama.cpp incluida en la model card.
- GPU recomendadas: no especificadas en la informacion disponible. El repo de 531,4 GB contiene multiples cuantizaciones, por lo que el requisito varia segun la variante descargada.
- Cabe en GPU consumer: si, segun la model card, que menciona ejecucion en Mac, CPU y GPU mediante llama.cpp y Unsloth Studio con ajuste automatico de MTP.
- Opciones de despliegue: llama.cpp (llama-server con `--spec-type draft-mtp`), Unsloth Studio, y por compatibilidad del modelo base, vLLM, SGLang y KTransformers.
- Latencia y throughput: la model card indica una aceleracion de ~1,5-2x con MTP frente a inferencia sin MTP; no se proporcionan valores absolutos de tokens/s.
- Nota: `-np > 1` y `--mmproj` no estan soportados aun con MTP segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.6-35B-A3B (este) | 35B totales / ~3B activos | 262K (hasta 1,01M) | Apache 2.0 | MTP, vision, agentico |
| Qwen3.5-35BA3B | no disponible | no disponible | no disponible | Comparado en benchmarks de la model card |
| Qwen3.5-27B | 27B | no disponible | no disponible | Comparado en benchmarks de la model card |
| Gemma4-31B | 31B | no disponible | no disponible | Comparado en benchmarks de la model card |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de factualidad.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto nativo es de 262K y la extension a 1,01M puede degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el LICENSE del modelo base.
- En produccion: `-np > 1` y `--mmproj` no estan soportados con MTP en llama.cpp; el repo tiene 531,4 GB y descargar cuantizaciones completas requiere espacio considerable.
- Es una cuantizacion de terceros (PI541), no una publicacion oficial de Qwen; la calidad depende del proceso de cuantizacion Unsloth Dynamic 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PI541/Qwen3.6-35B-A3B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia MTP de Unsloth: https://unsloth.ai/docs/models/qwen3.6#mtp-guide
- Benchmarks de cuantizacion Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Documentacion Qwen3.6 en Unsloth: https://unsloth.ai/docs/models/qwen3.6
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
