# Qtensor/Muse-Glimmer-1.5-30B-qtensor-GGUF

## Resumen

Muse-Glimmer-1.5-30B-qtensor-GGUF es una cuantizacion GGUF de solo post-entrenamiento (PTQ) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por Qtensor (Trent Ian Parsons). El modelo original es un transformer denso de 29.6B parametros con 52 capas, atencion GQA 16:1, atencion hibrida 3:1 entre ventana deslizante de 2048 tokens y atencion global, gated_attention y un vocabulario de 202.048 tokens. El repositorio contiene pesos de 27.854.794.240 parametros en formato GGUF con un total de 14.8 GB.

La relevancia de esta ficha reside en el objetivo declarado de la cuantizacion: encajar pesos, proyector de vision (1.55 GiB) y cache KV de 32K en q8_0 dentro de una GPU de 16 GB de VRAM, sin reentrenamiento ni forks de runtime. El modelo base es multimodal (pipeline image-text-to-text) y el build se ejecuta en llama.cpp upstream a partir de la build b13489, con soporte de vision mmproj.

La licencia es Apache 2.0 tanto para el modelo base como para el proyector de vision reempaquetado de Unsloth. El autor declara paridad estadistica de perplejidad con la cuantizacion UD-IQ3_XXS de Unsloth, con un tamano de fichero practicamente identico (12.2046 GiB frente a 12.2231 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA 16:1 y atencion hibrida 3:1 (SWA-2048 / global), gated_attention |
| Parametros totales | 29.6B (27.854.794.240 parametros en metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia del build) |
| Tipos de cuantizacion | Mezcla por capa: Q4_K, Q5_K, Q6_K, IQ3_S, IQ3_XXS, IQ4_XS; cache KV q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj en GGUF Q4_K_M |

Distribucion de cuantizacion declarada (variante v2_ffn_max, 12.2046 GiB): attn_kv_global Q6_K; attn_kv_swa Q4_K (4) y Q5_K (74); attn_gate_global IQ3_S; attn_gate_swa IQ3_XXS; attn_qo_global Q4_K (25) y Q5_K (1); attn_qo_swa IQ3_S (39) e IQ4_XS (39); ffn_down IQ3_S (12), IQ4_XS (33) y Q4_K (7); ffn_gate_up IQ3_S (102) e IQ4_XS (2); output Q4_K; token_embd IQ4_XS.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atencion por grupos de consulta en proporcion 16:1, atencion hibrida que alterna ventana deslizante de 2048 tokens con atencion global en proporcion 3:1, y gated_attention. El vocabulario es de 202.048 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta publicacion concreta no implica entrenamiento ni fine-tuning: es una cuantizacion PTQ generada con el metodo declarado por QTensor, denominado Role-Constrained Corridor-Preserving MILP, que asigna precisiones distintas por rol de tensor (KV global, KV SWA, gates, proyecciones Q/O, FFN down, FFN gate/up, output y embeddings) para minimizar el impacto en perplejidad bajo una restriccion de presupuesto de VRAM. El autor menciona tambien el uso de imatrix. El proyector de vision se reempaqueta desde el repositorio de Unsloth y se distribuye como mmproj-Q4_K_M.gguf.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno.
- Razonamiento extendido: el modelo base usa por defecto reasoning_effort="xhigh", con entre 500 y 950 tokens de razonamiento por prompt segun el autor.
- Generacion de codigo: el autor reporta 8/8 en pruebas de codigo con max_tokens=2048.
- Tool calling / function calling: el autor reporta PASS en la prueba de llamada a herramientas.
- Capacidad multimodal de vision: pipeline image-text-to-text con proyector mmproj; el autor reporta 2/2 en pruebas de vision.
- Soporte de agentes y razonamiento multi-paso: inferido del soporte de tool calling y del modo de razonamiento extendido.
- Decodificacion especulativa opcional en modo solo texto mediante un drafter dflash compatible (--spec-type draft-dflash2).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal en local para equipos con GPU de 16 GB: el build cabe con pesos, proyector de vision y cache KV de 32K en q8_0, lo que permite desplegar un modelo de 29.6B con vision en una RTX 5080 o similar sin depender de la nube.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de capturas, diagramas o paginas escaneadas combinando el proyector de vision con la ventana de 32K tokens para documentos largos.
- Generacion de codigo asistida en entornos con requisitos de privacidad: el modelo soporta tool calling y pruebas de codigo con resultado 8/8 en la evaluacion del autor, por lo que puede integrarse en flujos locales de edicion de codigo sin salida de datos.
- Agentes automatizados con llamada a herramientas: el soporte PASS de tool calling y el razonamiento multi-paso permiten construir agentes que consulten APIs o ejecuten acciones encadenadas, siempre con max_tokens >= 2048 para no truncar el razonamiento.
- Atencion al cliente con contexto largo: la ventana de 32K tokens y el modo conversacional permiten mantener historiales extensos de conversacion, aunque el coste de razonamiento extendido debe tenerse en cuenta en latencia.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia para medir perplejidad y rendimiento funcional frente a otras cuantizaciones del mismo modelo base (por ejemplo, las de Unsloth) en un presupuesto fijo de VRAM.
- Despliegue en edge AI con llama.cpp: el formato GGUF y la compatibilidad con llama-server permiten servir el modelo en estaciones de trabajo o equipos con GPU consumer, con decodificacion especulativa opcional en modo texto.

## Benchmarks y rendimiento

Datos publicados por el autor en RTX 5080 de 16 GB con llama.cpp b13559:

| Metrica | QTensor-12G (v2_ffn_max) | Unsloth UD-IQ3_XXS | Unsloth UD-IQ3_M |
|---|---|---|---|
| Tamano de fichero | 12.2046 GiB | 12.2231 GiB | 12.4369 GiB |
| VRAM pico texto 32K | 13.579 GiB | 13.565 GiB | 13.645 GiB |
| VRAM pico vision 32K | 15.489 GiB | 15.391 GiB | No disponible |
| Decode (vision) | 55.62 tok/s | 55.92 tok/s | 55.30 tok/s (texto) |
| Codigo | 8/8 (stop) | 8/8 (stop) | No disponible |
| Tool calling | PASS | PASS | No disponible |
| Vision | 2/2 (stop) | 2/2 (stop) | No disponible |
| Perplejidad general (-c 512) | 6.5790 ± 0.1874 | 6.5363 ± 0.1859 | 6.5188 ± 0.1854 |
| Perplejidad de dominio (-c 512) | 5.2090 ± 0.1451 | 5.1834 ± 0.1454 | No disponible |

El autor senala que las diferencias de perplejidad caen dentro del error estandar declarado (±0.187 y ±0.145), por lo que no hay diferencia estadisticamente significativa frente a UD-IQ3_XXS. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13.579 GiB en texto con contexto de 32K y cache KV q8_0; 15.489 GiB con vision y contexto de 32K; el autor declara que pesos, proyector de 1.55 GiB y cache KV caben en 16 GB.
- GPU recomendadas: RTX 5080 de 16 GB es la plataforma de referencia del autor; cualquier GPU con al menos 16 GB de VRAM (por ejemplo, RTX 4080, RTX 4090, A100 40 GB, H100) puede ejecutarlo con mayor margen.
- GPU consumer: si cabe en GPU consumer de 16 GB; en GPUs de 12 GB o menos no cabe con vision y contexto de 32K segun los datos del autor.
- Opciones de despliegue: llama.cpp (build b13489 o superior, con PR #35153 para el mmproj de muse-glimmer-1.5), llama-server, endpoints compatibles; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 55.62 tok/s en decodificacion con vision en RTX 5080; 55.30 tok/s en texto para UD-IQ3_M como referencia. El razonamiento extendido del modelo (500-950 tokens por prompt) aumenta la latencia percibida y exige max_tokens >= 2048.
- Opcion de aceleracion: decodificacion especulativa con drafter dflash en modo solo texto (--spec-type draft-dflash2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QTensor Muse-Glimmer-1.5-30B (este) | 29.6B densos | 32K (configuracion de referencia) | GGUF mixto | Apache 2.0 | Vision + 32K KV en 16 GB; PPL 6.5790 |
| Unsloth UD-IQ3_XXS (Muse-Glimmer-1.5-30B) | 29.6B densos | 32K | GGUF | Apache 2.0 | PPL 6.5363; 12.2231 GiB |
| Unsloth UD-IQ3_M (Muse-Glimmer-1.5-30B) | 29.6B densos | No disponible | GGUF | Apache 2.0 | PPL 6.5188; 12.4369 GiB; sin datos de vision |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que no se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo base de terceros, los sesgos del modelo original se heredan sin cambios.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad; el razonamiento extendido (500-950 tokens por prompt) puede aumentar la longitud de las respuestas y el coste de verificacion.
- Limitaciones de contexto o idioma: el contexto de referencia es de 32K tokens; no hay datos sobre idiomas soportados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribucion; el proyector de vision proviene de Unsloth bajo la misma licencia.
- Caveat de produccion: el autor advierte que con max_tokens inferior a 2048 las respuestas de codigo, tool calls y vision pueden truncarse con finish_reason "length" debido al razonamiento por defecto en modo xhigh.
- Compatibilidad: requiere llama.cpp build b13489 o superior y la PR #35153 para el soporte mmproj de muse-glimmer-1.5; en versiones anteriores la vision no funcionara.
- Presupuesto de VRAM ajustado: con vision y 32K de contexto el uso pico es de 15.489 GiB, por lo que en GPUs de 16 GB el margen es minimo y otras aplicaciones que compartan GPU pueden provocar OOM.
- La cuantizacion mixta agresiva (IQ3_XXS, IQ3_S en gates y FFN) puede degradar tareas sensibles a precision numerica no cubiertas por las pruebas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/Muse-Glimmer-1.5-30B-qtensor-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones de Unsloth del mismo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Web y precios de QTensor: https://qtensor.com.au/#pricing
- Contacto de QTensor: consult@qtensor.com.au
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
