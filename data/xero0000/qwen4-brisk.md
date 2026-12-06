# xero0000/qwen4-brisk

## Resumen

Brisk es un adaptador LoRA de atención (attention-only) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer híbrido de tipo MoE con atención lineal y mecanismos SSM. Lo desarrolla el usuario xero0000 y se publica bajo licencia Apache 2.0. Su objetivo es reducir el consumo de tokens de razonamiento del modelo base: en lugar de gastar el presupuesto de generación pensando, el modelo entrega una respuesta corta y verificada en muchas menos iteraciones.

El adaptador no modifica los pesos del modelo base ni elimina rechazos de seguridad; se aplica en tiempo de inferencia sobre un GGUF de Qwen4-35B-A3B y actúa únicamente sobre las capas de atención (y la proyección SSM de salida), dejando intactos los expertos, la torre de visión y la tabla de engramas. El artefacto publicado es un fichero GGUF de 13,3 MB con 200 tensores en f16, con rango 8 y alpha 16.

La relevancia actual del proyecto es práctica: demuestra que un ajuste fino muy pequeño y quirúrgico puede recortar más de la mitad de los tokens de decodificación en tareas de código y razonamiento, con la consiguiente reducción de latencia y coste, sin necesidad de reentrenar el modelo completo ni de disponer de hardware de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido MoE (atención lineal + SSM) del modelo base Qwen4-35B-A3B |
| Parámetros totales | 6.635.520 (tensores del adaptador; el modelo base no se incluye en el repo) |
| Parámetros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible de forma explícita; las pruebas se realizaron con contexto de 8192 tokens |
| Tipos de cuantización | adaptador en f16; el modelo base se probó en Unsloth UD-IQ4_XS y con KV cache en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `qwen4-brisk-f16.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 (llama.cpp aplica alpha/rank = 2) que se inserta exclusivamente en las capas de atención del modelo base. Los tensores afectados son `blk.N.attn_qkv_gate.weight.lora_a` y `lora_b` (la mitad de puerta de B es cero), `blk.N.ssm_out.weight.lora_a` y `lora_b`, y en las capas de atención completa `attn_q`, `attn_k`, `attn_v` y `attn_output`. Los expertos MoE, la torre de visión y la tabla de engramas no forman parte del adaptador, por lo que el ajuste no altera el conocimiento factual del modelo ni sus capacidades multimodales.

El entrenamiento se realizó sobre un fichero de 100 ejemplos y los pesos publicados corresponden a la segunda época, reanudando desde un LoRA de atención anterior de la misma forma. Cincuenta ejemplos consisten en cross-entropy con label smoothing y cincuenta en una actualización de clasificación con `cross_entropy` sobre índices de clase. El texto del asistente es una única función Python delimitada por un bloque de código, y el texto de razonamiento en esos ejemplos se recorta. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con trazas de razonamiento más cortas que el modelo base.
- Generación de código Python: el adaptador cierra funciones dentro de unos pocos cientos de tokens, frente a las 700-2048 que necesita el modelo base en varios casos.
- Implementación correcta de detalles técnicos como label smoothing, log-softmax sobre la dimensión de clases y cálculo de medias por lote.
- Razonamiento matemático y probabilístico (problemas de dados, álgebra básica, probabilidad condicional) con la misma respuesta final que el modelo base pero con menos tokens.
- No modifica el comportamiento de rechazo del modelo base ni actúa como modelo abliterado.
- No incluye capacidades de visión ni tool calling propias; estas dependen exclusivamente del modelo base.
- Multilingüismo: no disponible.

## Casos de uso

- Generación de código en producción con presupuesto de tokens ajustado: el adaptador permite obtener una función Python completa en menos de 200 tokens en la mayoría de las pruebas, lo que reduce la latencia y el coste por petición en pipelines de CI/CD o asistentes de código.
- Autocompletado y revisión de código en IDE: al cerrar funciones en pocos tokens, encaja en flujos interactivos donde el usuario espera respuesta en menos de dos segundos.
- Razonamiento matemático en asistentes educativos: mantiene la respuesta correcta en problemas de probabilidad y álgebra con trazas más breves, lo que abarata la generación en aplicaciones de tutoría.
- Servicios de inferencia con límite de tokens de salida: útil cuando el proveedor factura por token generado y se necesita mantener la calidad del modelo base con un presupuesto reducido.
- Despliegue en hardware de gama media: al no requerir el modelo completo en memoria adicional, se puede aplicar sobre un GGUF cuantizado en una RTX 3060 Ti de 8 GB o similar.
- Evaluación comparativa de técnicas de reducción de razonamiento: sirve como referencia reproducible para investigadores que estudian LoRAs de atención y su efecto en la longitud de las trazas.
- Prototipado rápido de agentes con razonamiento acotado: el adaptador reduce el número de tokens por paso, lo que disminuye la latencia acumulada en cadenas multi-paso.

## Benchmarks y rendimiento

Los datos publicados corresponden a una única semilla (seed 0), temperatura 0,2 y top_p 0,8, medidos en llama-server con el reloj de decodificación `predicted_ms`. El hardware empleado fue RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, con contexto de 8192 y KV en q8_0. El modelo base fue Unsloth UD-IQ4_XS.

Comprobaciones de código (8 prompts, esfuerzo de razonamiento bajo, tope de 700 tokens):

| Comprobación | Base 700 tokens | LoRA 700 tokens | Tokens base | Tokens LoRA | Tiempo base | Tiempo LoRA |
|---|---|---|---:|---:|---:|---:|
| softmax-class-dim | pasa | pasa | 187 | 25 | 2,61 s | 0,29 s |
| smooth-once | pasa | pasa | 382 | 119 | 4,24 s | 1,33 s |
| backward-outside-nograd | falla, cortado | falla, función incorrecta | 700 | 103 | 8,57 s | 1,09 s |
| val-loader | falla, cortado | pasa | 700 | 115 | 8,74 s | 1,15 s |
| ce-class-index | pasa | pasa | 442 | 50 | 5,30 s | 0,53 s |
| dont-scale-label | falla, cortado | falla, sin bloque Python | 700 | 102 | 8,70 s | 1,04 s |
| paired-shuffle | falla, cortado | pasa | 700 | 175 | 8,44 s | 1,70 s |
| cosine-fraction | pasa | pasa | 60 | 70 | 0,62 s | 0,77 s |
| **Total** | **4/8** | **6/8** | **3871** | **759** | **47,22 s** | **7,90 s** |

En las seis comprobaciones que ambos modelos pueden superar, usando el margen ampliado del base donde lo necesitó, los totales son: base 3957 tokens y 47,40 s; LoRA 554 tokens y 5,77 s.

Preguntas de razonamiento (3 preguntas, esfuerzo alto, tope 3072 tokens, ambos se detienen solos y coinciden en la respuesta):

| Pregunta | Tokens base | Tokens LoRA | Tiempo base | Tiempo LoRA |
|---|---:|---:|---:|---:|
| Dos dados, al menos un 6. Probabilidad de que ambos sean 6. | 823 | 229 | 9,12 s | 2,70 s |
| Lámpara y bombilla cuestan 48 $, la lámpara 18 $ más. Precio de la bombilla. | 331 | 157 | 3,25 s | 1,59 s |
| El presentador no sabe dónde está el coche y abre una cabra por suerte. Probabilidad de cambiar. | 1406 | 772 | 15,54 s | 9,12 s |
| **Total** | **2560** | **1158** | **27,91 s** | **13,41 s** |

Reducción de 1402 tokens (55 %) y 14,5 s de decodificación (52 %). La velocidad de decodificación fue de unos 90 tokens/s para el base y unos 85 tokens/s con el adaptador; el ahorro proviene de la menor longitud generada, no de un kernel más rápido.

## Requisitos de hardware

- VRAM estimada: depende del modelo base. Con UD-IQ4_XS el modelo base ocupa aproximadamente 4-5 GB, por lo que cabe en GPUs de 8 GB. El adaptador añade solo 13,3 MB.
- GPU recomendadas: RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB, RTX 3080 10 GB (probadas). Para mayor contexto o cuantizaciones más altas se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, en las tres GPUs probadas con contexto 8192 y KV en q8_0.
- Opciones de despliegue: llama.cpp / llama-server con soporte para los nombres fusionados de atención lineal `qwen4exp`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: aproximadamente 85-90 tokens/s de decodificación en las GPUs probadas. El ahorro de tiempo proviene de la reducción de tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brisk (este adaptador) | 6,6 M (adaptador) | no disponible | LoRA de atención para reducir razonamiento | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B (MoE) | no disponible | Modelo completo | no disponible en la información | Hugging Face |
| Alternativas de reducción de razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no corrige todos los fallos del modelo base: en `backward-outside-nograd` sigue produciendo una función incorrecta y en `dont-scale-label` no genera bloque Python.
- Los resultados publicados provienen de una única semilla y once prompts, no de un leaderboard general de código.
- No modifica los rechazos de seguridad del modelo base; no es un modelo abliterado.
- No incluye los expertos MoE, la torre de visión ni la tabla de engramas, por lo que no altera el conocimiento factual ni las capacidades multimodales.
- Requiere un build de llama.cpp que reconozca los nombres fusionados de atención lineal `qwen4exp`; un servidor con nombres distintos cargará el fichero pero no lo aplicará.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que deben verificarse por separado.
- No se especifican los idiomas soportados ni el comportamiento multilingüe del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/xero0000/qwen4-brisk
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
