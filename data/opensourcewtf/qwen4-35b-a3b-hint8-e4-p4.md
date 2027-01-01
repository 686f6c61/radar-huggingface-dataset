# OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4

## Resumen
Qwen4-35B-A3B-HINT8-E4-P4 es un pack de pesos cuantizados en 8 y 4 bits del modelo MoE Qwen4-35B-A3B (Qwen, 35B parametros totales y 3B activos segun el nombre) desarrollado por OpensourceWTF. No es un modelo nuevo, sino una redistribucion cuantizada con el esquema propietario HINT, disenado especificamente para acelerar la inferencia en Apple Silicon con Metal 4 (NAX) y el runtime Quicksilver (formatos `qpk`, `qsrv` y `qwen4`).

La propuesta tecnica de HINT es computar siempre en `int8` con una rotacion Hadamard de 256 puntos por bloque (`I8-H256-B256F`) y decodificar pesos de 4 bits inline a `int8`, evitando tablas de busqueda en memoria compartida. El pack separa el trunk en 8 bits (8.125 bpw), los expertos enrutados en 4 bits (4.625 bpw) y una tabla PLE de n-gramas en 4 bits que se transmite desde SSD. Ocupa 22.17 GiB en disco y declara reducciones de KLD del 33-37% frente a oQ4e.

Es relevante ahora porque demuestra una via de despliegue de un MoE de ~35B en equipos Apple con memoria unificada, priorizando el ancho de banda de memoria y el uso nativo de tensor cores `int8` frente a la precision nominal de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen4_moe`), con atencion, GDN, expertos compartidos y `lm_head` en el trunk; expertos enrutados cuantizados por separado |
| Parametros totales | 35B (segun el nombre del modelo base; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada (el benchmark usa 8,192 tokens) |
| Tipos de cuantizacion | HINT8 (`I8-H256-B256F`, 8.125 bpw) en el trunk; HINT4 (`L4G16M8-H256-B256F-V2`, 4.625 bpw) en expertos enrutados; HINT4 en la tabla PLE de n-gramas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (23 archivos), 22.17 GiB / 23.81 GB en disco; requiere la tabla PLE `OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4` (11.33 GiB / 12.16 GB) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE con atencion, capas GDN (`gated delta network` segun la nomenclatura del pack), expertos compartidos y expertos enrutados; el `lm_head` se cuantiza junto con el trunk. HINT no reentrena los pesos: aplica GPTQ, LDLQ y CD (coordinate descent) sobre los tensores y una rotacion Hadamard de 256 puntos por bloque (`B256F`) para repartir valores atipicos de forma casi gaussiana, permitiendo una unica escala `f32` por bloque con poco recorte.

La innovacion principal es decodificar niveles cuasi-gaussianos de 16 valores (`int8`) mediante aritmetica de bits IEEE-754 `half` (`fma` + `rint`), con 0 B de LUT en memoria compartida, lo que evita conflictos de bancos y libera ocupacion de threadgroups. La decodificacion es determinista (paridad `0` ULP entre `f64` y `f32`), lo que permite auditar la calidad bit a bit sobre los kernels de referencia `HINT8`. Ademas, cada experto enrutado mantiene el eje `E` en la dimension 0 con slices alineados a pagina (16 KiB / 4 KiB; 512/64/16 KiB para `down_proj` y 1,024/128/32 KiB para `gate_up_proj`), de modo que se pueden transmitir desde SSD sin transposicion en carga. No se indica que hubiera RLHF, DPO ni datos de entrenamiento adicionales para este pack.

## Capacidades
- Generacion de texto autoregresiva en ingles y otros idiomas (los idiomas concretos no estan disponibles en la informacion proporcionada).
- Razonamiento de multiples pasos: el modelo base se evalua con GPQA Diamond (198 preguntas de ciencia), y el pack reporta puntuaciones de hasta ~87% en su variante E6.
- Codigo y tareas tecnicas: se evalua con la corporacion `sel-code` mediante KLD.
- Capacidades del modelo base (tool calling, agentes, vision, audio, modo thinking): no disponibles en la informacion proporcionada; el pack heredaria las del Qwen4-35B-A3B original, pero no se documentan aqui.
- Ejecucion optimizada para Apple Silicon Metal 4 (NAX) con el runtime Quicksilver (`qpk` / `qsrv` / `qwen4`).
- Transmision de expertos y de la tabla PLE desde SSD en slices alineados a pagina.

## Casos de uso
- **Inferencia local en Mac con Apple Silicon.** El pack esta disenado para tensor cores `int8` de Metal 4 (NAX) y Quicksilver; permite servir un MoE de ~35B en memoria unificada con 22.17 GiB de pesos mas 11.33 GiB de tabla PLE en SSD, reduciendo el ancho de banda de memoria frente a pesos de 16 bits.
- **Servidor de generacion asistida en portatiles y estaciones de trabajo.** El tamaño de 4.625 bpw en expertos y la transmision desde SSD facilitan ejecutar el modelo en equipos de 64-96 GB de memoria unificada, liberando RAM para contexto y KV cache.
- **Evaluacion de calidad de cuantizacion en pipelines de investigacion.** La decodificacion determinista (0 ULP) permite comparar logits contra el modelo en BF16 y auditar KLD, same top-1 y PPL ratio por corpus (`wikitext-2`, `sel-rp`, `sel-code`).
- **Prototipado de aplicaciones de razonamiento cientifico.** Con GPQA Diamond (~85% en E5 y ~87% en E6, pendiente de este pack E4) y una ventana de evaluacion de 8,192 tokens, puede usarse para responder preguntas de opcion multiple o asistencia tecnica con control de calidad medible.
- **Despliegue en entornos con presupuesto de memoria ajustado.** La separacion trunk/expertos/ple permite cargar el trunk en RAM y los expertos y la tabla de n-gramas bajo demanda desde SSD, algo util en contenedores o equipos de memoria limitada.
- **Benchmarking de kernels de cuantizacion `int8`.** Sirve como referencia para validar implementaciones de Hadamard block rotation, decodificacion sin LUT y alineamiento de slices frente a cuantizadores que dequantizan a `fp16`/`bf16`.

## Benchmarks y rendimiento
Datos publicados por el autor para la familia HINT en Apple M5 Ultra, cuantizados en forma `int8` expandida sin perdida y comparados contra el Qwen4-35B-A3B en BF16 (`oMLX 0.8.5`, perplejidad base 6.7305 en WikiText-2) y contra `oQ4e`. No se proporcionan cifras especificas del pack `HINT8-E4-P4` en la informacion disponible, solo de los packs E6 y E5.

| Pack | Tamaño total (GB) | KLD medio (± SE) | Same Top-1 (± SE) | PPL ratio (± SE) | GPQA Diamond |
|---|---:|---:|---:|---:|---|
| HINT8-E6-P4 | 44.02 (31.86 + 12.16 PLE) | 0.025637 (± 0.000618) | 93.571% (± 0.109%) | 0.999207 (± 0.000562) | 173/198 (87.37%, IC95% 82.74%-92.01%) |
| HINT8-E5-P4 | 39.99 (27.83 + 12.16 PLE) | 0.027432 (± 0.000648) | 93.407% (± 0.115%) | 0.999860 (± 0.000547) | 170/198 (85.86%, IC95% 80.99%-90.72%) |
| HINT8-E4-P4 (este pack) | No disponible en la informacion proporcionada (disco 22.17 GiB) | No disponible | No disponible | No disponible | No disponible |

Datos comparativos declarados por el autor: 33-37% menos KLD que `oQ4e` y 13-15% menos que `HINT4L` en los tres corpus evaluados (`-36.6%` en `sel-rp`, `-35.5%` en `sel-code`, `-33.1%` en `wikitext-2`). No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware
- **VRAM/RAM:** no hay dato oficial de VRAM en la informacion proporcionada. El pack ocupa 22.17 GiB en disco mas 11.33 GiB de la tabla PLE `NGRAM-HINT4`, es decir, ~33.5 GiB combinados; la ejecucion necesita alojar el trunk y los expertos cargados, y la PLE puede transmitirse desde SSD.
- **GPU recomendadas:** Apple Silicon con Metal 4 / NAX (el benchmark se midio en Apple M5 Ultra); no se documentan requisitos para NVIDIA u otras plataformas.
- **Consumer GPU:** no disponible. El pack esta orientado a Apple Silicon, no a GPUs NVIDIA; no se indica compatibilidad con RTX 4090 ni similares.
- **Opciones de despliegue:** Quicksilver (`qpk` / `qsrv` / `qwen4`) sobre Apple Silicon; `oMLX 0.8.5` como referencia de servidor; vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion proporcionada.
- **Latencia y throughput:** no disponibles. Solo se reporta el tamano en disco y el uso de slices alineados a pagina para streaming desde SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT8-E4-P4 | 35B / 3B activos (nominal) | No disponible | HINT8 trunk + HINT4 expertos + PLE HINT4 | Apache-2.0 | No disponible; familia con KLD 33-37% menor que oQ4e |
| Qwen4-35B-A3B-HINT8-E6-P4 (mismo autor) | 35B / 3B activos | No disponible | HINT8 + HINT6 expertos | Apache-2.0 | KLD 0.025637; GPQA 87.37% |
| Qwen4-35B-A3B-HINT8-E5-P4 (mismo autor) | 35B / 3B activos | No disponible | HINT8 + HINT5 expertos | Apache-2.0 | KLD 0.027432; GPQA 85.86% |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B / 3B activos | No disponible | oQ4e (4 bits) | No disponible | Referencia de comparacion del autor; KLD 33-37% peor que la familia HINT |

## Limitaciones y advertencias
- No esta verificado el recuento de parametros del modelo base; el nombre indica 35B totales y 3B activos.
- No hay datos de KLD ni GPQA para este pack concreto (`E4`); las cifras de la familia corresponden a `E6` y `E5`, por lo que el rendimiento exacto de este paquete debe medirse.
- El esquema HINT depende de kernels `int8` especificos y de Metal 4; fuera de Apple Silicon o Quicksilver no hay garantia de compatibilidad, y los pesos requieren la tabla PLE externa (`11.33 GiB`) para funcionar.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como modelo de proposito general, debe asumirse el riesgo habitual de los LLM.
- La calidad se evaluo a 8,192 tokens de contexto; no se documenta el comportamiento en ventanas mas largas.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento en castellano sin pruebas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y la tabla PLE `NGRAM-HINT4` tienen sus propias condiciones que conviene revisar.
- No se documentan sesgos concretos ni limitaciones de seguridad del modelo base en esta ficha.

## Enlaces
- Hugging Face del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Tabla PLE compartida: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Variante HINT8-E6-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4
- Variante HINT8-E5-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de comparacion oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Otros enlaces (paper, repos, demos): no disponibles en la informacion proporcionada.
