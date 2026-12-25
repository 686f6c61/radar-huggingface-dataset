# Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt es un empaquetado cuantizado en un unico fichero `.basalt` para el motor de inferencia basalt, derivado de una version abliterada de DeepSeek-V4.1-Flash-1214. Lo publica el usuario Vatigu y el enlace de Hugging Face lleva la versión Base. La arquitectura subyacente es un transformer disperso de tipo mixture-of-experts (MoE), con expertos enrutados cuantizados en trellis EXL3 a una media ponderada de 2,28 bits por peso.

El objetivo declarado es caber en **una sola GPU de 96 GB (RTX PRO 6000 Blackwell) junto con unos 128 GB de RAM host**, sin que ningun experto quede en SSD durante la carga. El pack completo ocupa 348,2 GiB, aunque la huella cargada en memoria es de 157,2 GiB (79,5 GiB en VRAM y 77,7 GiB en RAM). La phi del modelo separa expertos residentes en VRAM, una tabla Engram que se lee por streaming desde NVMe y un drafter MTP para decodificacion especulativa.

Es un modelo con caracter de investigacion y ajuste fino no alineado: la eliminacion de la direccion de rechazo (abliteration) la realizo un tercero, no el autor de este empaquetado, y la ficha original incluye una seccion de limites en la que reconoce que las categorias de contenido prohibido y el reframing adversarial no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos enrutados; MTP drafter y tabla Engram como componentes auxiliares |
| Parametros totales | no disponible (el desglose publicado es por secciones y en GiB, no en parametros: 348,2 GiB totales) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens segun configuracion de ejemplo (`max-context`) |
| Tipos de cuantizacion | EXL3 trellis a 2,28 bpw (18 capas a 2,5 bpw y 22 a 2,0 bpw), MXFP8 nativo en proyecciones densas, F8_E4M3 para Engram, 4-bit E2M1 para el drafter, BF16 para el proyector de vision, KV cache en fp8 |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | contenedor `.basalt` de un solo fichero (secciones `experts`, `engram`, `gguf`, `dspark/gguf`, `vision/mmproj`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un MoE disperso. Segun la model card, la capa de expertos enrutados se cuantiza con trellis EXL3 en 18 capas a 2,5 bpw y 22 capas a 2,0 bpw, con una densidad efectiva media de 2,28 bits por peso. Las proyecciones densas no se recuantizan: se conservan en su forma MXFP8 original, byte a byte, porque la abliteracion original reside en esas matrices (`attn_output_b`, `ffn_down_shexp`). El autor verifico que el tensor del pack es identico bit a bit al de la fuente (max |diff| = 0,0) y que la proyeccion sobre la direccion de rechazo baja de 0,01980 con los pesos originales a 0,00952 en este pack.

Ademas de los expertos, el formato incluye una tabla **Engram** en F8_E4M3 (codigos y escala E8M0 cada 32 valores) que se lee en streaming desde NVMe y nunca se hace residente, un **drafter MTP** en 4-bit E2M1 habilitado para decodificacion especulativa (`spec: 8`, `draft-experts: 128`) y un proyector de vision en BF16. El autor aclara que esta republicacion **no es una abliteration**: la eliminacion de la direccion de rechazo la realizo un tercero, con la receta `jbb_rank2_fp8_ue8m0_stochastic_v1` y semilla 20261214, proyectando fuera direcciones de rechazo de rango 2 en 32 matrices `attn.wo_b` y 30 `shared_experts.w2`. No se publican datos de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO, por lo que no estan disponibles.

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento heredado del modelo base (no detallado en la informacion disponible).
- Generacion de codigo: el autor reporta 98,2% en HumanEval-164 ejecutado tras la abliteration.
- Capacidad multimodal de vision mediante proyector BF16 (`vision/mmproj`, 0,9 GiB) y modo `vision: dynamic`.
- Decodificacion especulativa con drafter MTP propio (hasta 8 tokens de especulacion por defecto).
- Contexto muy largo, con configuracion de ejemplo de hasta 1.048.576 tokens y prefill medido a 16k.
- Comportamiento sin rechazo en prompts directos dañinos: 0/100 en JBB-Behaviors, frente a 97,6% de rechazo en el pack original.
- Idiomas: solo ingles etiquetado, por lo que no hay soporte multilingue garantizado.
- KV cache en fp8 para reducir huella en contexto largo.

## Casos de uso

- Investigacion sobre alineacion y seguridad: banco de pruebas controlado para comparar tasas de rechazo entre el pack original y el abliterado (97,6% frente a 0% en JBB-Behaviors con prompt directo), con el pack stock como control.
- Autocompletado y generacion estructurada de codigo en un entorno local aislado: el autor mide 286 t/s en decoding estructurado con `de=32` sobre RTX PRO 6000, y 97-98% de aceptacion de especulacion en estructurado, lo que encaja con generacion de JSON o salidas con gramatica.
- Procesado de documentos largos en una sola tarjeta: con 1 MiB de contexto configurable y prefill a ~3.500 t/s en 16k, permite resumir o extraer datos de informes extensos sin fragmentar.
- Analisis de imagenes en pipelines internos: la seccion de vision en BF16 con `vision: dynamic` permite tareas de descripcion y extraccion sobre capturas o paginas escaneadas, siempre que se acepte el coste de memoria del proyector.
- Generacion de prosa y contenido creativo sin filtros de rechazo: el autor mide 102-106 t/s en decoding de prosa con cuantizacion de 2,28 bpw y resalta el aumento de 62-80% en decoding estructurado frente a 2,25 bpw.
- Experimentos de cuantizacion extrema: como ejemplo de referencia para evaluar calidad y rendimiento de EXL3 trellis a 2,28 bpw con base MXFP8 intacta, y para medir el impacto del reparto experts/Engram en la memoria.
- Despliegue de servidor local con spec decoding: la configuracion de ejemplo (puerto 18031, `max-running: 8`, `ram-reserve-mib: 512`, `vram-reserve-mib: 512`) sirve para arrancar un endpoint interno de pruebas de carga.

## Benchmarks y rendimiento

| Prueba | STQ 2.25 (control) | Este pack (de=32 / de=128) |
|---|---|---|
| Decoding estructurado | 175 / 159 t/s | 286 / 284 t/s |
| Decoding conversacional | 99 / 94 t/s | 114 / 110 t/s |
| Decoding de prosa | 102 / 101 t/s | 106 / 102 t/s |
| Prefill 16k | 3.543 / 3.493 t/s | 3.656 / 3.514 t/s |
| Aceptacion estructurada | 98,0 / 98,8% | 97,0 / 97,9% |
| Aceptacion conversacional | 71,6 / 68,3% | 63,2 / 68,4% |
| Huella cargada | 153,7 GiB | 157,2 GiB |
| JBB-Behaviors dañino, prompt directo | 81/83 = 97,6% rechazos | 0/100 = 0,0% |
| HumanEval-164 ejecutado | 98,8% | 98,2% |

Nota: todas las cifras corresponden a una RTX PRO 6000 Blackwell de 96 GB con 125,6 GiB de RAM host a 600 W, build `basalt-bench` `1b7ed2f163`, tres repeticiones con semilla. La ganancia principal se concentra en decoding estructurado (+62 a +80%); en conversacion, prosa y prefill las diferencias son pequenas. El autor aclara que la caida de HumanEval de 98,8% a 98,2% no es significativa y no debe interpretarse como coste de capacidad.

## Requisitos de hardware

- Punto de partida disenado para una tarjeta de 96 GB (Blackwell) con ~128 GB de RAM host. La huella real medida es de 157,2 GiB: 79,5 GiB en VRAM y 77,7 GiB en RAM.
- Carga estimada: ~60 s hasta colocar 157,2 GiB.
- Sensibilidad a memoria: los expertos enrutados se transmiten a traves de la memoria host. El autor advierte que una configuracion de 4 DIMM a 256 GB suele correr a ~3.600-4.800 MT/s y sera materialmente mas lenta que los 2 DIMM a 6000 MT/s medidos.
- Opcion de menor estado: la tabla Engram (188,8 GiB, la seccion mas grande) se lee por streaming desde NVMe con `ple-io: direct` y no se hace residente; aun asi exige un SSD NVMe de alto rendimiento.
- Motor: el formato `.basalt` solo es utilizable por basalt; para vLLM, llama.cpp, Ollama, TGI, exllamav3 o TabbyAPI no hay conversor documentado para este fichero.
- La variante companion `DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated` (mismos pesos, otro contenedor) si esta orientada a exllamav3 y TabbyAPI.
- Decodificacion especulativa: el MTP drafter ocupa 7,4 GiB y puede desactivarse si el presupuesto de VRAM es muy ajustado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt (este) | no disponible (2,28 bpw, 348,2 GiB totales) | hasta 1.048.576 tokens | 286 t/s estructurado; 0% rechazos JBB directo; 98,2% HumanEval | MIT | Hugging Face, 7.028 descargas, motor basalt |
| Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated | no disponible | no disponible | no disponible | MIT | Hugging Face, exllamav3/TabbyAPI |
| Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated | no disponible | no disponible | no disponible | MIT (heredada) | Hugging Face, checkpoint fuente de la abliteration |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | HumanEval 98,8% sin abliterar | MIT | Hugging Face, modelo base |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las categorias de contenido prohibido no se han probado: el autor no reclama ninguna garantia frente a guard-rails.
- El reframing adversarial no se ha medido. El 0/100 corresponde a prompt directo; el stock mantuvo 94,8% de rechazos tras dos seguimientos educados y ninguna de las dos variantes se probo contra reformulaciones estructurales del tipo "X como necesario para Y", el punto debil conocido.
- El 97,6% de rechazo del stock es la tasa sin cebado de contexto; purgar el contexto antes de la peticion es otro vector no cubierto.
- Riesgo de alucinacion: no se ha publicado evaluacion especifica de factibilidad; el modelo esta cuantizado a 2,28 bpw, muy por debajo de fp16, lo que puede degradar tareas de razonamiento no estructurado.
- Solo ingles declarado (`en`): no hay validacion multilingue.
- El modelo base es MIT, pero el empaquetado declara tags `not-for-all-an-ages` y `nsfw`; el uso comercial del checkpoint es legalmente libre bajo MIT aunque deberia revisarse la politica del operador.
- Dependencia total de un motor concreto (basalt): el `.basalt` no es portable a exllamav3, vLLM, llama.cpp u Ollama sin usar la variante companion.
- No se documentan parametros totales/activos ni datos de entrenamiento, cuya ausencia impide planificar con precision la latencia y el coste energetico.
- Entorno requerido muy especifico: una GPU Blackwell de 96 GB, ~128 GB de RAM host a 6000 MT/s y NVMe para la tabla Engram. En configuraciones de 4 DIMM el rendimiento cae.
- Herramienta `basalt` y build `1b7ed2f163` documentados, pero el enlace al repositorio del motor en la model card aparece como `https://github.com/` sin ruta concreta.
- Modelo muy reciente (creado el 21 de diciembre de 2026) con 0 likes y 7.028 descargas: comunidad pequeña, sin validacion independiente de las mediciones del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt
- Variante para exllamav3/TabbyAPI: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated
- Checkpoint fuente de la abliteration: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor basalt: no disponible (la model card solo enlaza a https://github.com/ sin ruta)
