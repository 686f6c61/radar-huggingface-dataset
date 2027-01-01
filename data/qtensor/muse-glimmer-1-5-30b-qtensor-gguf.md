# Qtensor/Muse-Glimmer-1.5-30B-qtensor-GGUF

## Resumen
Muse-Glimmer-1.5-30B-QTensor-12G es una distribucion cuantizada en formato GGUF del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, elaborada por Qtensor (Trent Ian Parsons, Australia) mediante cuantizacion post-entrenamiento (PTQ). El objetivo es comprimir un modelo denso de unos 29,6B de parametros (27.854.794.240 pesos reales segun los metadatos del Hub) hasta 12,2046 GiB de pesos para que el modelo, junto con un proyector de vision de 1,55 GiB y una cache KV `q8_0` de 32K, quepa integramente en una GPU de 16 GB de VRAM.

El modelo base es un transformer denso de 52 capas con atencion GQA en proporcion 16:1, una mezcla 3:1 de atencion de ventana deslizante de 2048 tokens y atencion global, `gated_attention` y un vocabulario de 202.048 tokens. La build emplea un metodo propio de asignacion de precision por rol denominado "Role-Constrained Corridor-Preserving MILP", que fija distintos tipos de cuantizacion segun el tipo de tensor (atención global, atención SWA, FFN, embeddings y salida).

Su relevancia actual esta en que permite ejecutar un modelo multimodal de casi 30B con contexto de 32K en tarjetas consumer de 16 GB (por ejemplo, RTX 5080), sin forks de `llama.cpp`: requiere `llama.cpp >= b13489` (PR #35153 para el soporte `mmproj` de `muse-glimmer-1.5`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion GQA 16:1, atencion hibrida SWA-2048/global 3:1 y `gated_attention` |
| Parametros totales | 27.854.794.240 (pesos); 29,6B nominales segun la model card |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (cache KV `q8_0`); ventana deslizante local de 2048 tokens |
| Tipos de cuantizacion | Mezcla por rol: `Q6_K`, `Q5_K`, `Q4_K`, `IQ4_XS`, `IQ3_S`, `IQ3_XXS` (y `IQ3_XXS`/`IQ4_XS` en embeddings y FFN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos principales + `mmproj-Q4_K_M.gguf` para vision) |

Tamanos de fichero publicados: pesos `12.2046 GiB` (variante `v2_ffn_max`), proyector de vision `1.55 GiB`, cache KV `q8_0` de 32K; repositorio completo de 14,8 GB.

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 52 capas con 29,6B de parametros nominales, atencion GQA con ratio 16:1, una combinacion de atencion de ventana deslizante de 2048 tokens y atencion global en proporcion 3:1, y `gated_attention` en los bloques de atencion. El vocabulario es de 202.048 tokens, mucho mayor que el habitual en modelos de su talla, lo que afecta especialmente a la cuantizacion de `token_embd` y de la capa `output`.

Esta distribucion concreta no implica entrenamiento ni ajuste fino: es una cuantizacion PTQ pura del modelo base. El algoritmo empleado, "Role-Constrained Corridor-Preserving MILP", asigna una precision distinta a cada familia de tensores (26 tensores `attn_kv_global` en `Q6_K`, 78 `attn_kv_swa` repartidos entre `Q4_K` y `Q5_K`, 104 `ffn_gate_up` mayoritariamente en `IQ3_S`, 52 `ffn_down` en `IQ3_S`/`IQ4_XS`/`Q4_K`, entre otros) mediante un problema de programacion lineal entera mixta con restricciones de corredor de precision, con el objetivo de minimizar la degradacion de perplejidad dentro de un presupuesto de VRAM de 16 GB. Segun el autor, la perplejidad general y de dominio queda dentro del margen de error estadistico devuelto por una build Unsloth `UD-IQ3_XXS`.

En la model card se menciona que el modelo base recurre por defecto a razonamiento extenso (del orden de 500-950 tokens de razonamiento por prompt), lo que obliga a configurar `max_tokens >= 2048` en tareas de codigo, tool calling y vision para evitar truncamientos con `finish_reason: "length"`. El detalle de datasets de entrenamiento, fases de RLHF/DPO y composicion de datos del modelo base no esta disponible en la informacion proporcionada.

## Capacidades
- Generacion de texto en modo conversacional con plantilla Jinja (`--jinja`).
- Razonamiento multi-paso con esfuerzo de razonamiento configurable (el autor cita `reasoning_effort="xhigh"` como valor por defecto); la model card no menciona etiquetas think, pero se infiere que el razonamiento explicito consume cientos de tokens.
- Generacion de codigo: la prueba del autor reporta 8/8 aciertos en una bateria de codigo (con `max_tokens=2048` y verificacion por `stop`).
- Tool calling / function calling: prueba marcada como PASS en la comparativa del autor.
- Capacidades de vision (image-text-to-text) mediante el proyector `mmproj-Q4_K_M.gguf`; 2/2 aciertos en pruebas de vision segun el autor.
- Contexto largo de hasta 32.768 tokens con cache KV cuantizada a `q8_0`.
- Decodificacion especulativa opcional en modo solo texto, emparejando un borrador `dflash` con `--spec-type draft-dflash2`.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada con imagenes: el modelo puede gestionar conversaciones multi-turno y responder sobre capturas, recibos o fotos de producto, aprovechando la ventana de 32K tokens y el soporte nativo de imagen-texto.
- Asistente de codigo en local: integrable en un stack de `llama.cpp` o `llama-server` para autocompletar, revisar y explicar codigo sin salir de la GPU de 16 GB; conviene fijar `max_tokens >= 2048` por el razonamiento extenso por defecto.
- Agentes con tool calling en un portatil o estacion de trabajo consumer: el modelo supera la bateria de tool calling del autor y soporta plantillas Jinja, lo que permite conectar herramientas (busqueda, calculadora, APIs internas) con `--jinja`.
- Analisis de documentos escaneados y formularios: combinar la entrada de imagen con el contexto de 32K permite procesar paginas de facturas, contratos o informes y responder preguntas sobre ellas en una unica pasada.
- Prototipado de asistentes multimodales en edge: con 15,489 GiB de pico de VRAM en vision y 32K de contexto sobre una RTX 5080, sirve para demos y validaciones de producto sin alquilar GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones: el repo incluye tabla con perplejidad, throughput y pruebas funcionales frente a builds Unsloth `UD-IQ3_XXS` y `UD-IQ3_M`, util para decidir que cuantizacion desplegar en una flota de 16 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye mediciones propias en RTX 5080 16 GB con `llama.cpp b13559`:

| Metrica | QTensor-12G (`v2_ffn_max`) | Unsloth `UD-IQ3_XXS` | Unsloth `UD-IQ3_M` |
|---|---|---|---|
| Tamano de fichero | 12,2046 GiB | 12,2231 GiB | 12,4369 GiB |
| VRAM pico texto a 32K | 13,579 GiB | 13,565 GiB | 13,645 GiB |
| VRAM pico vision a 32K | 15,489 GiB | 15,391 GiB | no disponible |
| Decode en vision | 55,62 tok/s | 55,92 tok/s | 55,30 tok/s (texto) |
| Codigo | 8/8 | 8/8 | no disponible |
| Tool calling | PASS | PASS | no disponible |
| Vision | 2/2 | 2/2 | no disponible |
| Perplejidad general (`-c 512`) | 6,5790 ± 0,1874 | 6,5363 ± 0,1859 | 6,5188 ± 0,1854 |
| Perplejidad de dominio (`-c 512`) | 5,2090 ± 0,1451 | 5,1834 ± 0,1454 | no disponible |

Las diferencias de perplejidad entre `QTensor-12G` y `UD-IQ3_XXS` quedan dentro de los errores estandar publicados (0,1874 y 0,1451) y un throughput de decodificacion practicamente identico (55,62 frente a 55,92 tok/s). Estas cifras corresponden a una unica GPU y a una bateria de pruebas propia del autor; no son benchmarks publicos independientes.

## Requisitos de hardware
- VRAM estimada en inferencia: 13,579 GiB en modo texto con 32K de contexto y cache KV `q8_0`; 15,489 GiB en modo vision con 32K y el proyector `mmproj-Q4_K_M.gguf` (1,55 GiB).
- GPU objetivo: cualquier tarjeta con 16 GB de VRAM, como la RTX 5080 usada en la comparativa. Para ese presupuesto, el margen libre es de unos 2,4 GiB en texto y unos 0,5 GiB en vision con 32K de contexto.
- Cabe en GPU consumer de 16 GB; en tarjetas de 12 GB no entra a 32K de contexto (el pico medido supera los 13 GiB incluso en solo texto) y requeriria reducir el contexto o la precision de la cache KV.
- Despliegue: `llama.cpp >= b13489` con `llama-server`; el autor propone `-ngl 99 -fa on -c 32768 -ctk q8_0 -ctv q8_0 --jinja`. Compatible con endpoints (`endpoints_compatible` en los tags). No se mencionan builds para vLLM, TGI ni Ollama en la informacion disponible.
- Throughput medido: 55,62 tok/s de decodificacion en modo vision sobre RTX 5080. La latencia de prefill no se reporta.
- En modo solo texto se puede usar decodificacion especulativa con un borrador `dflash` (`--spec-type draft-dflash2`) para aumentar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor Muse-Glimmer-1.5-30B-12G | 27,85B (27.854.794.240 pesos) | 32K | PPL general 6,5790; 55,62 tok/s; 8/8 codigo; tool calling PASS; 2/2 vision | Apache 2.0 | GGUF en Hugging Face, 882 descargas |
| Unsloth `UD-IQ3_XXS` (mismo base) | 27,85B | 32K | PPL general 6,5363; 55,92 tok/s; 8/8 codigo; tool calling PASS; 2/2 vision | Apache 2.0 | GGUF en Hugging Face |
| Unsloth `UD-IQ3_M` (mismo base) | 27,85B | 32K | PPL general 6,5188; 55,30 tok/s (texto) | Apache 2.0 | GGUF en Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 29,6B nominales | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de modelos comparables de otra familia en la informacion proporcionada; la comparativa se limita a las cuantizaciones del mismo modelo base.

## Limitaciones y advertencias
- Degradacion por cuantizacion: los pesos `ffn_gate_up` estan mayoritariamente en `IQ3_S` y `attn_gate_swa` en `IQ3_XXS`, precisiones agresivas que pueden afectar a tareas sensibles; la perplejidad publicada (6,5790) es ligeramente superior a la de `UD-IQ3_M` (6,5188), aunque dentro del error estandar.
- Razonamiento extenso por defecto: el modelo base genera 500-950 tokens de razonamiento por prompt; sin `max_tokens >= 2048` las respuestas de codigo, tool calling y vision se truncan con `finish_reason: "length"`.
- Ventana deslizante local de 2048 tokens: el modelo mezcla atencion SWA y global 3:1, por lo que no toda la informacion del contexto de 32K recibe el mismo tratamiento de atencion.
- Riesgo de alucinacion: como cualquier modelo de语言aje de ~30B, puede inventar hechos; las pruebas del autor solo cubren un conjunto reducido (8 items de codigo, 2 de vision, un caso de tool calling), insuficiente para extrapolar calidad en produccion.
- Evaluacion limitada a un unico hardware (RTX 5080 16 GB) y una unica version de `llama.cpp` (`b13559`): el soporte de `mmproj` requiere `llama.cpp >= b13489`, por lo que versiones anteriores no cargaran la vision.
- Idiomas soportados: no disponibles en la model card; no se puede garantizar un buen rendimiento en castellano.
- Licencia Apache 2.0, permisiva para uso comercial; el proyector de vision procede de `unsloth/Muse-Glimmer-1.5-30B-GGUF`, tambien Apache 2.0.
- La model card incluye promocion de un "QTensor Local-LLM Eval & WDDM Toolkit" de pago (79 AUD) y datos de contacto del autor; esta info es comercial y no afecta a las especificaciones tecnicas, pero conviene tratarla con cautela.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Qtensor/Muse-Glimmer-1.5-30B-qtensor-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones Unsloth del mismo base (origen del `mmproj`): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Web y precios de QTensor: https://qtensor.com.au/#pricing
- Toolkit de evaluacion QTensor (de pago): https://qtensor.com.au/toolkit/
- Verificacion de certificados QTensor: https://qtensor.com.au/#verify-qcert
- Contacto: consult@qtensor.com.au
