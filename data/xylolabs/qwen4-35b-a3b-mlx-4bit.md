# Xylolabs/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen4-35B-A3B, desarrollada por Xylolabs y publicada el 4 de diciembre de 2026. El modelo base es un Mixture of Experts (MoE) de Qwen con 35 mil millones de parametros nominales (A3B indica aproximadamente 3 mil millones de parametros activos por token), disenado para generacion de texto y conversacion. Esta version cuantizada esta pensada especificamente para ejecutarse en Apple Silicon mediante la libreria MLX, lo que permite desplegar un modelo de gran tamano en hardware de consumo con memoria unificada.

La relevancia de esta publicacion radica en su receta de cuantizacion: no es una cuantizacion RTN (round-to-nearest) simple, sino que emplea optimizacion tipo OBS (Optimal Brain Surgeon) con informacion de Hessiano en dos pasadas para las proyecciones gate/up, mantiene `switch_mlp.down_proj` en 5 bits y las capas densas (incluido `lm_head`) en 8 bits. El resultado ocupa 34,34 GB y logra una divergencia KL media de 0,057336 frente a la referencia BF16, con una tasa de acuerdo top-1 del 90,56% en WikiText-2.

El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y requiere `mlx >= 0.32.5` junto con una version de `mlx-lm` que soporte la arquitectura `qwen4_exp` (PR #2140 o posterior). El tokenizer y la plantilla de chat estandar estan en la raiz del repositorio y funcionan con `trust_remote_code=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), cuantizada para MLX |
| Parametros totales | 55.518.000.128 (segun safetensors); nominal 35B-A3B |
| Parametros activos | ~3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 128K en Mac Studio de 128 GB; 32K en 64 GB; 16K en 48 GB |
| Tipos de cuantizacion | 4-bit mixta: 4-bit OBS en gate/up, 5-bit en `switch_mlp.down_proj`, 8-bit en capas densas y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 34,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts, identificado en los tags como `qwen4_moe`. El sufijo A3B indica que activa aproximadamente 3 mil millones de parametros por token sobre un total nominal de 35B, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. Los pesos reales en safetensors suman 55.518.000.128 parametros, cifra que refleja el total almacenado tras la cuantizacion mixta.

La innovacion tecnica de esta ficha concreta reside en el proceso de cuantizacion de Xylolabs. Se aplica una optimizacion OBS con Hessiano en dos pasadas para las proyecciones gate/up en 4 bits, se eleva `switch_mlp.down_proj` a 5 bits para preservar calidad en la parte del experto mas sensible, y se mantienen las capas densas y `lm_head` en 8 bits con OBS. Ademas se incorpora un "BF16 control shield" que actua como referencia de control. La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se reproducen aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Capacidad multilingue: no disponible en la informacion proporcionada (el campo de idiomas figura como no disponible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX, con contexto escalable hasta 128K segun memoria unificada.

## Casos de uso

- Asistente conversacional local en Mac: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 48 GB con contexto de 16K, suficiente para sesiones de chat multi-turno sin enviar datos a la nube.
- Prototipado de aplicaciones de texto en Apple Silicon: gracias a la integracion con `mlx-lm`, se puede iterar sobre prompts y plantillas de chat en local antes de decidir un despliegue en servidor.
- Procesamiento de documentos largos en Mac Studio de 128 GB: con contexto de hasta 128K tokens, el modelo puede resumir o analizar contratos, informes o transcripciones extensas en una sola pasada.
- Generacion de codigo asistida en estaciones de trabajo Mac: el modelo base Qwen es conocido por su rendimiento en codigo; esta version permite autocompletado y explicacion de fragmentos sin conexion.
- Investigacion sobre cuantizacion: la receta OBS mixta y las metricas KL/top-1 publicadas convierten este repo en una referencia para estudiar el impacto de distintas estrategias de cuantizacion en modelos MoE.
- Evaluacion comparativa de runtimes: al incluir comparaciones frente a `unsloth MLX-4bit` y `mlx-community 4bit-text`, sirve para medir diferencias de calidad entre recetas sobre el mismo modelo base.
- Despliegue de bajo coste en hardware de consumo: al caber en 48 GB de memoria unificada, evita el coste de GPU dedicadas para cargas de inferencia moderadas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16 GGUF, sobre 80 chunks de WikiText-2 y 40 chunks held-out con contexto de 512.

| Receta | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 control shield) | 59,35 GB | 0,025963 | 93,30% | 0,027813 | 93,79% |
| MLX 4bit (OBS mixta, esta ficha) | 34,34 GB | 0,057336 | 90,56% | 0,075213 | 91,06% |
| Misma receta RTN (pre-OBS) | 34,34 GB | 0,069099 | 89,70% | 0,091355 | 89,59% |
| unsloth MLX-4bit | 34,90 GB | 0,055541 | 90,53% | 0,073415 | 90,74% |
| mlx-community 4bit-text | 31,26 GB | 0,398131 | 75,09% | 0,539761 | 75,23% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 34,34 GB de pesos; en la practica se necesita margen para el contexto y el runtime.
- MacBook Pro / Mac mini con 48 GB de memoria unificada: cabe con contexto de 16K.
- MacBook Pro / Mac Studio con 64 GB: cabe con contexto de 32K.
- Mac Studio con 128 GB: cabe con contexto de 128K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; los pesos son MLX y estan pensados para Apple Silicon. No se documenta soporte en CUDA.
- Despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y soporte `qwen4_exp`, PR #2140 o posterior). Comando de ejemplo: `mlx_lm.generate --model Xylolabs/Qwen4-35B-A3B-MLX-4bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (WikiText-2 KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 55,5B totales / ~3B activos | 16K-128K segun RAM | 0,057336 | apache-2.0 | MLX, Apple Silicon |
| unsloth MLX-4bit (mismo base) | 55,5B / ~3B | no disponible | 0,055541 | apache-2.0 | MLX |
| mlx-community 4bit-text (mismo base) | 55,5B / ~3B | no disponible | 0,398131 | apache-2.0 | MLX |
| Qwen/Qwen4-35B-A3B (BF16) | 55,5B / ~3B | no disponible | referencia | apache-2.0 | safetensors / GGUF |

## Limitaciones y advertencias

- La cuantizacion en 4 bits introduce perdida de calidad medible: KL de 0,057336 frente a 0,025963 del 8-bit, y acuerdo top-1 del 90,56% frente al 93,30%.
- El modelo esta empaquetado exclusivamente para MLX; no es directamente utilizable en vLLM, TGI, llama.cpp ni Ollama sin conversion adicional.
- Requiere una version especifica de `mlx-lm` (PR #2140 o posterior); versiones anteriores no cargaran la arquitectura `qwen4_exp`.
- El contexto maximo depende de la memoria unificada disponible: 16K en 48 GB, 32K en 64 GB y 128K en 128 GB. Superar esos limites provoca fallos de memoria.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de un uso comercial a gran escala.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente de las metricas publicadas.
- Las metricas de calidad se limitan a perplejidad y acuerdo top-1 sobre WikiText-2; no cubren tareas de razonamiento, codigo o matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la receta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de soporte `qwen4_exp` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
