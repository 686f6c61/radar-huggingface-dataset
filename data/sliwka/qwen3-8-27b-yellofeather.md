# Sliwka/Qwen3.8-27B-YelloFeather

## Resumen

Qwen3.8-27B-YelloFeather es un checkpoint derivado de Qwen/Qwen3.8-27B, un modelo nativo vision-lenguaje de 27.781 millones de parametros desarrollado por Alibaba Qwen. Lo publica el usuario Sliwka en Hugging Face y consiste en el modelo base con un super-adapter LoRA de harness-hub fusionado directamente en los pesos en BF16, de modo que se elimina la sobrecarga de aplicar LoRA en tiempo de ejecucion y la incompatibilidad entre LoRA dinamica y decodificacion especulativa.

El interes practico del artefacto no esta en la arquitectura base, sino en el ajuste: el adaptador fusionado agrega tres especialistas entrenados con GRPO dentro de harnesses de agentes de codigo (pi de earendil-works, Hermes Agent de NousResearch y OpenCode de Anomaly), orientados a tareas de ingenieria de software y terminal. El resultado es un modelo de 27B con contexto nativo de 262.144 tokens, capacidades multimodales de imagen a texto y un sesgo claro hacia flujos de agentes y coding.

La relevancia es doble: por un lado, demuestra un patron de publicacion (fusion de adaptadores de harness en pesos BF16 con manifiesto de verificacion) que simplifica el despliegue en produccion; por otro, existe un hermano FP8 validado del mismo checkpoint, lo que reduce los requisitos de VRAM para servir el modelo. La licencia Apache 2.0 heredada facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer nativo vision-lenguaje (familia Qwen3.5, tag `qwen3_5`); atencion completa en 16 capas |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | BF16 (este repo); existe hermano FP8 estatico por bloques (Sliwka/Qwen3.8-27B-YelloFeather-FP8) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 55,6 GB |
| Modo de chat | Thinking on por defecto en el adaptador; desactivable por peticion |
| Parser de tool calls | `qwen3_xml` (vLLM) |
| Parser de razonamiento | `qwen3` (vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27,8B parametros con capacidad nativa de vision-lenguaje y 262.144 tokens de contexto. El checkpoint YelloFeather no entrena desde cero: aplica una fusion PEFT de un unico LoRA (rango 96, alpha 192) sobre los pesos base. Ese LoRA se compone a su vez de tres adaptadores especialistas, cada uno entrenado con GRPO mediante TRL dentro de un harness de agente distinto: pi (earendil-works), Hermes Agent (NousResearch) y OpenCode (Anomaly). Los datos de entrenamiento provienen de los datasets harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments, orientados a tareas de ingenieria de software y terminal.

La fusion se realiza en FP32 con una unica redondeo a BF16 segun la formula W' = round_bf16(W_fp32 + 2.0 · B@A), con escala LoRA 2.0 sobre 256 modulos: MLP en las 64 capas y q/k/v/o en las 16 capas de atencion completa. El manifiesto de fusion (merge-manifest.json) fija el sha256 del adaptador y de cada shard, y reporta un error relativo de verificacion maximo del 0,0754 %. No hay entrenamiento adicional en la fusion; es una operacion determinista de PEFT. El adaptador fue entrenado con thinking activado, aunque el despliegue de referencia lo desactiva por peticion mediante `--default-chat-template-kwargs={"enable_thinking": false}`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text): descripcion, VQA y extraccion de informacion visual.
- Codigo y tareas de ingenieria de software: el adaptador esta entrenado especificamente en harnesses de agentes de codigo.
- Operacion en terminal: ejecucion de comandos, interpretacion de salida y tareas de tipo termgrade.
- Tool calling / function calling con parser `qwen3_xml` en vLLM.
- Razonamiento multi-paso y uso de agentes (pi, Hermes Agent, OpenCode como harnesses de referencia).
- Modo thinking activable o desactivable por peticion; parser `qwen3` para separar el razonamiento.
- Compatible con decodificacion especulativa (drafter DFlash2 K7 en el despliegue de referencia).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo en produccion: integrado en un harness tipo OpenCode o pi, el modelo puede recibir issues, navegar el repositorio, editar ficheros y ejecutar tests en bucle; el ajuste GRPO sobre tareas de software engineering reduce la tasa de acciones invalidas frente al base.
- Automatizacion de terminal y DevOps: ejecucion de comandos, lectura de logs y diagnostico de fallos en entornos tipo termgrade; el entrenamiento con datos de terminal es directamente aplicable a runbooks y tareas de mantenimiento.
- Atencion al cliente con vision: el pipeline image-text-to-text permite adjuntar capturas de pantalla o fotos de producto y responder con contexto de hasta 262.144 tokens, util para historiales largos de incidencias.
- Revision de codigo asistida: con contexto largo se puede cargar un diff completo y el historial de un PR en una sola ventana y generar comentarios estructurados con tool calling hacia la API de GitHub.
- Extraccion de datos de documentos tecnicos: diagramas de arquitectura, capturas de paneles y tablas en imagenes combinados con texto para generar resumenes o incidencias.
- Servicio de inferencia de alto rendimiento: con el hermano FP8 y el drafter DFlash2 K7 se puede servir en vLLM con decodificacion especulativa, adecuado para backends de agentes con muchas peticiones concurrentes.
- Prototipado de asistentes multimodales en local: en BF16 cabe en una sola GPU de 80 GB; con FP8 se reduce el requisito y se puede desplegar en nodos mas modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el error relativo maximo de la fusion (0,0754 %) y el manifiesto de verificacion; no incluye MMLU, HumanEval, GSM8K ni metricas de agente.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 55,6 GB de pesos, mas overhead de activaciones y KV cache; en la practica requiere una GPU de 80 GB (A100 80GB, H100 80GB, H200) para contexto largo.
- VRAM en FP8: el hermano Sliwka/Qwen3.8-27B-YelloFeather-FP8 reduce los pesos a ~28 GB, lo que permite servir en una RTX 4090 (24 GB) solo con cuantizacion adicional o en GPUs de 40-48 GB con margen.
- Consumer GPU: BF16 no cabe en ninguna consumer actual; FP8 con contexto corto es viable en RTX 4090/5090 si se limita la ventana de contexto.
- Despliegue recomendado: vLLM con `--reasoning-parser=qwen3`, parser de tool calls `qwen3_xml` y `--default-chat-template-kwargs={"enable_thinking": false}`; tambien compatible con transformers y TGI.
- Decodificacion especulativa: el despliegue de referencia usa el drafter magiccodingman/Qwen3.8-27B-heretic-ara-DFlash2-fp8 (K7), lo que mejora el throughput en generacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-YelloFeather (este) | 27,8B | 262.144 | Texto + imagen | Apache 2.0 | Base + super-adapter de agentes fusionado en BF16 |
| Qwen/Qwen3.8-27B (base) | 27,8B | 262.144 | Texto + imagen | Apache 2.0 | Sin ajuste de agentes; referencia de partida |
| Sliwka/Qwen3.8-27B-YelloFeather-FP8 | 27,8B | 262.144 | Texto + imagen | Apache 2.0 | Mismo checkpoint en FP8 estatico por bloques |
| harness-hub/Qwen3.8-27B-super-adapter | No aplica (adaptador) | No aplica | No aplica | Apache 2.0 | Requiere cargar el base y aplicar LoRA en runtime |

La comparativa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado con thinking activado; el despliegue de referencia lo desactiva manualmente. Si se olvida ese ajuste, el comportamiento puede diferir del validado.
- La fuerza del adaptador es fija (escala 2.0); no se puede modular en inferencia como con LoRA dinamica. Para recuperar el comportamiento del base hay que usar Qwen/Qwen3.8-27B directamente.
- El ajuste esta muy sesgado a tareas de agentes de codigo y terminal; en dominios ajenos puede degradar respecto al base.
- Riesgo de alucinacion inherente a modelos de 27B, especialmente en tool calling con esquemas complejos y en tareas de varios pasos.
- Idiomas soportados no documentados en la informacion proporcionada; conviene validar el rendimiento en castellano antes de produccion.
- Sesgos conocidos: no documentados en la model card.
- La decodificacion especulativa depende de un drafter externo no re-alojado en este repo; su disponibilidad y licencia deben verificarse por separado.
- El checkpoint se publico en diciembre de 2026 y tiene 28 descargas y 0 likes; no hay evidencia de validacion independiente fuera del autor.
- Licencia Apache 2.0 permite uso comercial, pero se hereda de base y adaptador; revisar LICENSE y las condiciones del drafter si se usa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Sliwka/Qwen3.8-27B-YelloFeather
- Hermano FP8: https://huggingface.co/Sliwka/Qwen3.8-27B-YelloFeather-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Blog del recipe: https://huggingface.co/blog/harness-hub/harness-adapters-at-scale
- Dataset scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset harness-adapters: https://huggingface.co/datasets/harness-hub/harness-adapters
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
- Harness pi: https://github.com/earendil-works/pi
- Harness Hermes Agent: https://github.com/NousResearch/hermes-agent
- Harness OpenCode: https://opencode.ai
- Drafter DFlash2 K7 (FP8): https://huggingface.co/magiccodingman/Qwen3.8-27B-heretic-ara-DFlash2-fp8
- Drafter DFlash2 original: https://huggingface.co/alphakek/Qwen3.8-27B-heretic-ara-DFlash2
