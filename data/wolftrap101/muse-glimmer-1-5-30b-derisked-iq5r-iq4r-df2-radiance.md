# wolftrap101/Muse-Glimmer-1.5-30B-DERISKED-IQ5R-IQ4R-DF2-Radiance

## Resumen

Muse-Glimmer-1.5-30B-DERISKED en formato IQ5R/IQ4R + DFlash-2 Radiance es una cuantizacion empaquetada en un unico contenedor `.rad` del modelo multimodal Muse-Glimmer-1.5-30B (un derivado DWM de `meta-models/Muse-Glimmer-1.5-30B`, publicado por Blackfrost-Research) preparada por el usuario wolftrap101. El paquete combina pesos cuantizados con GPTQ calibrado por Hessian y cuantizacion Trellis-Coded (TCQ) en el dominio Walsh-Hadamard de 128 vias (`fwht128`), junto con un borrador especulativo DFlash-2 de Meta en precision `i8` y decodificacion por bloques de difusion de 15 tokens.

El problema que resuelve es el de servir un modelo multimodal de 30B con contexto nativo de 1.048.576 tokens en hardware AMD RDNA4 (ROCm), algo no cubierto por los formatos habituales GGUF o safetensors con motores CUDA. La cuantizacion reduce el peso a unos 21,44 GiB (23.028.666.368 bytes) manteniendo divergencia KL media de 0,01053 frente a BF16 y 0 flips en posiciones de alta confianza (0 de 17.956), con capacidad de mantener 20 secuencias concurrentes de 262.144 tokens en VRAM sobre dos GPU de 32 GiB.

Es relevante ahora porque demuestra que una cuantizacion agresiva (u5/u4 en atencion y FFN, con proyecciones K/V en BF16) puede mantener la fidelidad del modelo base mientras habilita despliegues de contexto largo en aceleradores AMD, un nicho historicamente desatendido frente al ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y video) con atencion y FFN cuantizadas en dominio FWHT-128; borrador especulativo DFlash-2 de difusion por bloques |
| Parametros totales | 30B (segun nombre del checkpoint base; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; verificado en 262.144 tokens x 20 secuencias concurrentes en VRAM |
| Tipos de cuantizacion | `attn_q`/`attn_gate`: GPTQ+TCQ `u5` (fwht128, tcq_rows=256); `attn_output`: GPTQ+TCQ `u6` (grupo 128); `attn_k`/`attn_v`: BF16; `ffn_gate_up`/`ffn_down`: GPTQ+TCQ `u4` (fwht128, tcq_rows=256); `lm_head` y torre de vision: `i8` sin rotar (grupo 128, escala bf16); borrador DFlash-2: `i8` (grupo 128, fwht128) + `draft_head` `u2`; normas, embeddings, stems de vision, codificaciones posicionales y selectores: BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor unico `.rad` (motor Radiance; pesos, torre de vision, borrador DFlash-2, tokenizador y plantilla de chat integrados) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parametros para la tarea `image-text-to-text`, que atiende texto, imagenes y video y admite razonamiento con niveles `low`, `medium`, `high` y `xhigh`. Esta guia es la variante DERISKED publicada por Blackfrost-Research, descrita como derivado DWM de `meta-models/Muse-Glimmer-1.5-30B`.

La cuantizacion, realizada por wolftrap101 con la herramienta `rad-convert`, aplica GPTQ con calibracion por Hessian y cuantizacion Trellis-Coded en el dominio Walsh-Hadamard de 128 vias. Las proyecciones K y V se mantienen en BF16 (unos 0,33 GiB) para preservar la calidad de la cache KV, y los `fwht128` con `tcq_rows=256` en FFN facilitan el particionado limpio con `tp=1` y `tp=2`. La decodificacion especulativa se apoya en DFlash-2, un borrador de difusion por bloques con pasada de 15 tokens, cuantizado en `i8` (grupo 128, fwht128) con cabecera de borrador en `u2`. El contenedor exige el motor Radiance 2.14.0 o superior (usa los kernels fusionados `gate_had_quant_i8g` y `gemm_iqr_gated`, la variante de transporte `tp-wire: wht6` y `draft-short-from`). No hay informacion disponible en la ficha sobre el numero de tokens de preentrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal: entiende y describe imagenes y video, no solo texto.
- Razonamiento con esfuerzo configurable en cuatro niveles (`low`, `medium`, `high`, `xhigh`), con modo `thinking` activable por peticion.
- Soporte de tool calling / function calling, segun el listado de modalidades del contenedor.
- Uso en agentes y razonamiento en varios pasos, con contexto nativo de mas de un millon de tokens.
- Capacidad multilingue en diez idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Edicion de ficheros y generacion de JSON estructurado, categorias evaluadas en los benchmarks de rendimiento.
- Decodificacion especulativa acelerada mediante DFlash-2 (hasta 6,48 tokens por paso en matematicas y 5,95 en JSON en las pruebas publicadas).
- Cuantizacion con cabecera de vision, tokenizador y plantilla de chat integrados en el propio archivo.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de ventana nativa y 20 secuencias concurrentes de 262.144 tokens verificadas en VRAM, se pueden mantener historiales largos de conversacion con adjuntos de imagenes y documentos sin truncar.
- Analisis de documentos extensos e imagenes: el modelo acepta texto, imagen y video, y la prueba de recuperacion de aguja en 149K se resolvio 5 de 5, lo que permite consultar informes o expedientes largos con contenido visual.
- Asistente de codigo en produccion: la categoria `file_edit` alcanza un mediano de 237,9 tok/s con 4,96 tokens por paso, y soporta tool calling para integrarse en pipelines de edicion automatizada y revisio de parches.
- Generacion de JSON estructurado en servicios de backend: la categoria `json` mide 278,0 tok/s de mediano y 5,95 tokens por paso, adecuado para extraccion de campos y respuestas con esquema fijo.
- Razonamiento matematico y resumen: las categorias `math` (301,3 tok/s) y `summarization` (301,8 tok/s) muestran el mejor throughput de la ficha, utiles para resumen de actas, tickets y resolucion de problemas cuantitativos.
- Despliegues de inferencia sobre AMD: el contenedor incluye `radiance.yaml`, receta `rad-convert` y cache de kernels `.tune` para 2x Radeon AI PRO R9700, lo que permite reproducir la configuracion en servidores RDNA4 con ROCm sin paso adicional de conversion.
- Evaluacion de fidelidad en cuantizacion: investigadores en compresion pueden usar las metricas contra BF16 (KL, acuerdo top-1, flips) como caso de estudio de GPTQ+TCQ en el dominio Hadamard.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16, sobre un corpus de 50 documentos disjuntos con 36.162 posiciones puntuadas (diffs de codigo, llamadas a herramienta multironda, razonamiento y documentos de 17K a 20K), en servido real (`tp: 2`, `tp-wire: wht6`, `kv-cache-dtype: i8`):

| Metrica | Valor |
|---|---|
| Divergencia KL media | 0,01053 |
| KLD mediana / p90 / p95 / p99 | 0,00020 / 0,01032 / 0,01719 / 0,10379 |
| Acuerdo top-1 | 97,80% |
| Flips en posiciones seguras (p >= 0,99) | 0 / 17.956 (0,000%) |
| Perplejidad candidato vs BF16 | 3,598 vs 3,582 (1,0045x) |
| Recuperacion de aguja en 149K | 5 / 5 |
| Puerta de precision concurrente c=4 con `wht6` | 64 / 64 (100%) |

Rendimiento en 2x AMD Radeon AI PRO R9700 con Radiance 2.14.0, medido con BetterBench v26.12.2.2 (greedy, 20 ejecuciones por categoria, 0% de cache de prefijo):

| Categoria | Mediana tok/s | Media tok/s | TTFT mediano | Tokens por paso (DFlash-2) |
|---|---:|---:|---:|---:|
| `chat` | 141,4 | 136,3 | 135,3 ms | 3,10 |
| `prose` | 163,5 | 165,8 | 110,2 ms | 3,32 |
| `reasoning` | 172,6 | 178,4 | 110,5 ms | 3,50 |
| `code` | 187,7 | 189,4 | 110,9 ms | 3,82 |
| `file_edit` | 237,9 | 249,5 | 114,8 ms | 4,96 |
| `json` | 278,0 | 263,5 | 112,6 ms | 5,95 |
| `math` | 301,3 | 291,9 | 111,6 ms | 6,48 |
| `summarization` | 301,8 | 305,7 | 115,7 ms | 6,13 |

Prefill en frio (8 ejecuciones por profundidad):

| Profundidad | Tokens de prompt medianos | Prefill tok/s mediano | TTFT mediano |
|---:|---:|---:|---:|
| 2K | 1.662 | 3.928 | 422,5 ms |
| 8K | 6.088 | 4.084 | 1.490,8 ms |
| 16K | 11.854 | 4.042 | 2.934,0 ms |
| 32K | 23.740 | 3.952 | 6.021,8 ms |
| 64K | 47.221 | 3.757 | 12.590,8 ms |

Escalado en concurrencia: la informacion proporcionada solo incluye la fila inicial (`c=1`: 187,0 tok/s agregados), el resto de la tabla esta truncado en la fuente. La puerta de precision concurrente c=4 con `wht6` fue 64/64.

## Requisitos de hardware

- VRAM estimada para los pesos: unos 21,44 GiB (23.028.666.368 bytes) para el contenedor, mas cache KV. La model card indica `kv-cache-dtype: i8` en la verificacion de calidad.
- Hardware de referencia: 2x AMD Radeon AI PRO R9700 (32 GiB, gfx1201, RDNA4) con ROCm; la configuracion `radiance.yaml` y el `.tune` proporcionado corresponden exactamente a ese par.
- Capacidad verificada: 20 secuencias concurrentes de 262.144 tokens dentro de la VRAM del par de R9700; un solo contenedor ya supera los 21 GiB, por lo que no cabe en GPU de consumo con menos de 24 GiB.
- Encaje en GPU de consumo: no disponible como configuracion soportada por el autor; un solo modelo de 21,44 GiB solo cabria en tarjetas de 24 GiB o mas, sin margen practico para cache KV de contexto largo, y el motor esta orientado a AMD ROCm.
- Opciones de despliegue: unicamente el motor Radiance, en version minima 2.14.0; no hay ficheros GGUF, safetensors, Ollama ni vLLM en el repositorio.
- Latencia y throughput de referencia: TTFT mediano de 110,2 a 135,3 ms en decodificacion y de 422,5 ms a 12.590,8 ms en prefill frio segun profundidad (2K a 64K); decodificacion de 141,4 a 301,8 tok/s segun categoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolftrap101/Muse-Glimmer-1.5-30B-DERISKED-IQ5R-IQ4R-DF2-Radiance | 30B | 1.048.576 nativo (verificado 262.144 x 20 en VRAM) | GPTQ+TCQ fwht128 + DFlash-2 i8, unico `.rad` | Apache-2.0 | Hugging Face, 23,0 GB |
| Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED | 30B | no disponible en la informacion | checkpoint DERISKED sin cuantizar especificada | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible en la informacion | sin cuantizar | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | borrador DFlash-2, tamano no disponible | no disponible | no disponible | no disponible | Hugging Face |

No hay resultados publicados de comparacion frente a modelos de otros proveedores de 30B (por ejemplo de cuantizaciones GGUF Q4 / Q5 de modelos similares); la unica referencia de rendimiento de la ficha es frente al propio BF16 del modelo base.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgos, toxicidad ni alineacion del modelo base en la informacion disponible; son un riesgos por trasladar a los derivados cuantizados.
- El riesgo de alucinacion es el propio de un modelo de 30B multimodal; la cuantizacion `u4` en FFN y `u5`/`u6` en atencion introduce una divergencia KL media de 0,01053, pequena pero no nula.
- Las metricas de fidelidad se midieron sobre 36.162 posiciones con un corpus concreto (diffs, herramienta, razonamiento, 17K-20K); no cubren contextos cercanos al millon de tokens ni dominios fuera de esa distribucion.
- El modelo esta atado al motor Radiance 2.14.0 o superior en AMD RDNA4/ROCm; no funciona en llama.cpp, vLLM, TGI ni Ollama, y no hay conversion a GGUF.
- Con 21,44 GiB de pesos, el despliegue practico exige VRAM agregada superior a un solo consumidor; la configuracion de referencia es de dos GPU de 32 GiB.
- La licencia Apache-2.0 se aplica al contenedor, pero los pesos base derivan de `meta-models/Muse-Glimmer-1.5-30B`, cuya licencia y condiciones exactas no aparecen en la ficha; conviene verificar antes de uso comercial.
- El estado del repositorio (0 descargas, 0 likes, creado el 2026-12-30) indica que es un paquete reciente sin validacion de terceros.
- La cache de kernels `.tune` es especifica de gfx1201 (Radeon AI PRO R9700); en otras GPU RDNA4 habra que regenerarla y las cifras de rendimiento no seran extrapolables.
- La informacion de escalado de concurrencia esta truncada en la fuente salvo `c=1`; no se puede confirmar el rendimiento agregado con carga real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wolftrap101/Muse-Glimmer-1.5-30B-DERISKED-IQ5R-IQ4R-DF2-Radiance
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador especulativo DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen del motor: stilldeadcode/radiance:2.14.0 (minima requerida)
