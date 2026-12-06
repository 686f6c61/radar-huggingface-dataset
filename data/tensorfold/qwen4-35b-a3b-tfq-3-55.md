# TensorFold/Qwen4-35B-A3B-TFQ-3.55

## Resumen

Qwen4-35B-A3B-TFQ-3.55 es un checkpoint cuantizado del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por TensorFold mediante su codec propietario TFQ (TensorFold Quantization) en su variante TFP6 v6. El modelo base es un transformer MoE con 40 capas de decodificador que combina 30 capas Gated DeltaNet con 10 capas de atencion GQA completa con indexadores dispersos, 256 expertos enrutados con top-8 mas un experto compartido con compuerta, Hyper-Connections de 4 flujos, una tabla PLE de n-gramas en la capa 1, una torre de vision y un drafter MTP nativo.

La relevancia de esta ficha reside en la compresion: el checkpoint reduce el footprint total de 113,6 GB en BF16 a 40,21 GB (incluyendo MTP y vision), con un peso de texto activo en GPU de 17,45 GB que cabe en GPUs de 24 GB manteniendo contexto largo y MTP. La cuantizacion se aplica a 3,55 bits por peso (bpw) en los expertos MoE, mientras que las capas densas usan Q8_g64 afino y la tabla PLE se mantiene en FP8 con la escala oficial de Qwen.

El modelo conserva la licencia Apache-2.0 del original y esta orientado a inferencia en Apple Silicon y CUDA. Esta pensado para desarrolladores que necesitan desplegar un MoE multimodal de gran tamano en hardware de consumo sin renunciar a contexto largo ni a capacidades de codigo y conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas GQA con indexadores dispersos, 4-stream Hyper-Connections, torre de vision, drafter MTP |
| Parametros totales | 24.485.178.003 (segun safetensors del repo) |
| Parametros activos | 256 expertos enrutados top-8 + 1 experto compartido con compuerta (numero exacto de parametros activos no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | TFQ TFP6 v6 (zero-LUT, int8 nativo con FLAG_A8_HADAMARD) a 3,55 bpw en MoE; Q8_g64 afino en capas densas/atencion/vocab; FP8 E4M3 en PLE; BF16 en routers, norms y GDN in_proj_a/b |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (40 shards verificados XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas de decodificador: 30 capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion GQA completa con indexadores dispersos. Incorpora 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, Hyper-Connections de 4 flujos para el flujo residual, una tabla PLE de n-gramas en la capa 1, una torre de vision de 27 capas y un drafter MTP (multi-token prediction) nativo para decodificacion especulativa.

La cuantizacion TFQ de TensorFold aplica un codec TFP6 v6 zero-LUT puramente ALU con enteros con signo de 8 bits y flag A8_HADAMARD sobre los expertos MoE, con una asignacion MCKP (multiple-choice knapsack problem) basada en el jacobiano SwiGLU y "water-filled" a 3,55 bpw, ocupando 14,55 GB. Las capas densas, atencion y vocabulario usan Q8_g64 afino (2,89 GB en GPU), mientras que la tabla PLE se mantiene en FP8 con la escala oficial de Qwen (20,48 GB, alojada en host RAM o NVMe). Los routers, norms y las proyecciones GDN in_proj_a/b permanecen en BF16. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y codigo (etiquetas del repo: coding, conversational).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre de vision de 27 capas).
- Decodificacion especulativa mediante drafter MTP nativo.
- Contexto largo (el checkpoint esta disenado para "long ctx + MTP" en GPU de 24 GB).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: el checkpoint ocupa 17,45 GB de VRAM de texto activa, por lo que cabe en una RTX 4090 o RTX 3090 de 24 GB manteniendo contexto largo y el drafter MTP, lo que permite ejecutar un MoE multimodal de gran tamano en una sola tarjeta.
- Asistente de codigo en estacion de trabajo: las etiquetas del modelo incluyen coding y el MoE con top-8 activa solo una fraccion de los expertos por token, lo que reduce el coste computacional por token frente a un denso equivalente y hace viable la generacion de codigo interactiva en local.
- Procesamiento de documentos con imagenes: la torre de vision y el pipeline image-text-to-text permiten extraer y razonar sobre contenido de capturas, diagramas o formularios en un flujo unico de imagen a texto.
- Inferencia en Apple Silicon: el checkpoint esta etiquetado para apple-silicon y el equipo indica compatibilidad con Mac de 48 GB, lo que permite ejecutar el modelo en un MacBook Pro o Mac Studio sin GPU discreta.
- Servicio de chat con contexto largo: la combinacion de Gated DeltaNet (atencion lineal) y atencion GQA con indexadores dispersos reduce el coste de memoria del contexto, adecuado para conversaciones multi-turno extensas en produccion.
- Decodificacion acelerada con MTP: el drafter MTP nativo incluido en el repo (1,68 GB) permite decodificacion especulativa para aumentar el throughput en servidores con vLLM o motores compatibles.
- Prototipado de agentes multimodales: al conservar la torre de vision y el formato safetensors, se puede integrar en pipelines que combinen percepcion visual y generacion de texto sin reentrenar.

## Benchmarks y rendimiento

Los datos publicados por el autor son metricas de fidelidad de cuantizacion (KL divergence y Top-1 frente al BF16 gold con vocabulario de 248.320 tokens), no benchmarks de tarea estandar.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1) | WT2 16x2K KL (Top-1) | 40x4K 5-dominios KL (Top-1) |
|---|---:|---:|---|---|---|
| TFQ 4.60 | 21,68 GB | 42,16 GB | 0,028773 (93,18%) | 0,037067 (92,43%) | 0,018488 (95,26%) |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53%) | 0,043808 (91,76%) | 0,022252 (94,78%) |
| TFQ 3.55 (este) | 17,45 GB | 37,93 GB | 0,045190 (91,70%) | 0,054813 (90,99%) | 0,028201 (94,29%) |
| EXLR8 K3 (3,00 bpw) | 17,81 GB | 38,29 GB | no disponible | 0,0887 (88,61%) | no disponible |
| EXLR8 K4 (4,00 bpw) | 21,84 GB | 42,32 GB | 0,034835 (92,56%) | 0,0430 (92,15%) | no disponible |

Frente a EXLR8 K3, el TFQ 3.55 presenta un KL un 38,2% inferior (0,054813 frente a 0,0887) y un Top-1 un 2,38% superior (90,99% frente a 88,61%) con 0,36 GB menos de VRAM. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de texto activa en GPU: 17,45 GB (14,55 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atencion/vocab).
- Texto + PLE en host: 37,93 GB (20,48 GB de PLE FP8 en RAM de sistema o NVMe, sin ocupar VRAM discreta).
- Repo completo: 40,21 GB (incluye 1,68 GB de drafter MTP y 0,60 GB de torre de vision).
- GPU objetivo: cabe en GPU de 24 GB (RTX 3090, RTX 4090, A10G, L4 de 24 GB) con contexto largo y MTP.
- Apple Silicon: compatible con Mac de 48 GB segun el autor; las variantes menores llegan a Mac de 36 GB.
- Opciones de despliegue: el autor referencia TFQ (github.com/ashhart/TFQ) y TensorFold (github.com/ashhart/TensorFold); compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto GPU | KL (WT2 16x2K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-3.55 | 24,49 B (MoE) | no disponible | 17,45 GB | 0,054813 (90,99% Top-1) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-TFQ-4.05 | 24,49 B (MoE) | no disponible | 19,46 GB | 0,043808 (91,76% Top-1) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-4.60 | 24,49 B (MoE) | no disponible | 21,68 GB | 0,037067 (92,43% Top-1) | Apache-2.0 | Hugging Face |
| EXLR8 K3 (3,00 bpw) | no disponible | no disponible | 17,81 GB | 0,0887 (88,61% Top-1) | no disponible | publicacion externa |
| EXLR8 K4 (4,00 bpw) | no disponible | no disponible | 21,84 GB | 0,0430 (92,15% Top-1) | no disponible | publicacion externa |

La comparativa se limita a variantes de cuantizacion del mismo modelo base y al codec EXLR8; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: al ser una cuantizacion a 3,55 bpw, la fidelidad frente al BF16 gold es del 90,99% en Top-1 (WT2 16x2K), por lo que puede introducir desviaciones adicionales respecto al modelo original en tareas sensibles.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Idiomas: la lista de idiomas soportados no esta disponible; no se puede garantizar cobertura multilingue.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada, aunque el checkpoint esta disenado para contexto largo en GPU de 24 GB.
- Licencia: Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen4-35B-A3B y de los pesos originales antes de produccion.
- Dependencia de codec propietario: la inferencia requiere el runtime TFQ de TensorFold; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- PLE en host: la tabla PLE de 20,48 GB debe residir en RAM de sistema o NVMe, lo que anade latencia de acceso y requiere al menos 38 GB de memoria de host.
- Madurez: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor marca inference: false en la model card; conviene validar el checkpoint antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repo TensorFold: https://github.com/ashhart/TensorFold
- Repo TFQ: https://github.com/ashhart/TFQ
- Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55/blob/main/LICENSE
