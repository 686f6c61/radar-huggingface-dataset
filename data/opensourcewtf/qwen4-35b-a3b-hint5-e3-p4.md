# OpensourceWTF/Qwen4-35B-A3B-HINT5-E3-P4

## Resumen

Qwen4-35B-A3B-HINT5-E3-P4 es una cuantización table-free del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen, con 35B de parámetros totales y 3B activos según el nombre del checkpoint), publicada por el usuario OpensourceWTF bajo licencia Apache 2.0. El pack emplea el esquema HINT (Hadamard-rotated INT8) con un ancho de tronco de 5 bits, expertos enrutados a 3 bits y tabla PLE de n-gramas a 4 bits, según la nomenclatura HINT\<trunk\>-E\<expertos\>-P\<ple\>.

El objetivo es reducir el consumo de memoria y de ancho de banda de pesos en Apple Silicon con Metal 4 (tensor cores INT8 nativos, NAX) y el runtime Quicksilver, decodificando pesos sub-8 bits directamente a int8 antes de la MMA. No es un modelo nuevo ni un fine-tune de capacidades: es un checkpoint cuantizado del modelo base, con 23 archivos safetensors que suman 19,07 GB (17,76 GiB) en disco, más una tabla PLE externa de 12,16 GB (11,33 GiB) transmitida desde SSD.

El pack está pensado para presupuestos de memoria ajustados: el autor indica explícitamente que es menos preciso que oQ4e y que, si se busca menor KLD, conviene elegir HINT6-E4-P4 o HINT8-E4-P4. La ficha se publica con datos muy recientes (29-30 de diciembre de 2026) y sin descargas ni likes registrados, por lo que conviene tratarlo como un artefacto experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE del modelo base Qwen4-35B-A3B (atención completa con indexer DSA, capas GDN, hiperconexiones, MTP y PLE con tabla de n-gramas); empaquetado HINT int8 con rotación Hadamard de 256 puntos |
| Parámetros totales | 35B según el nombre del checkpoint (no verificado en la model card; el recuento de parámetros no está verificado) |
| Parámetros activos | 3B según el nombre del checkpoint (no verificado) |
| Longitud de contexto | No disponible en la documentación del pack; las evaluaciones se hicieron con ventanas de 8.192 tokens |
| Tipos de cuantización | HINT5 en tronco (5,625 bpw), HINT3 en expertos enrutados (3,625 bpw), HINT8 en MTP, BF16/F32 sin cuantizar en normas, router, gates, conv1d y visión; PLE externo en HINT4 (4 bits). Efectivo: 3,73 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (23 archivos, 19,07 GB / 17,76 GiB), más tabla PLE externa NGRAM-HINT4 de 12,16 GB |

## Arquitectura y entrenamiento

El pack no entrena un modelo nuevo: cuantiza el checkpoint Qwen4-35B-A3B conservando su arquitectura MoE. Los 425 lineales 2D del tronco (atención q/k/v/o_proj, indexer DSA index_qk_proj, capas GDN in_proj_qkv/in_proj_z/out_proj, expertos compartidos gate/up/down_proj, pesos de hiperconexión input_mix_weight y lm_head) se almacenan en formato HINT5 con escalas por bloque de 256 pesos en f32, empaquetado b256-plane 4+1 y mscales en orden fila `[N, K/16]` y `[E, N, K/16]` sin transposición en carga. Los 80 bancos de expertos enrutados usan HINT3 (3,625 bpw) con la fórmula de medio bit Gaussiana sin LUT en memoria compartida y cuantización GPTQ + LDLQ + CD. Se mantienen en BF16/F32 las normas, el router MoE, los gates de expertos compartidos, conv1d y biases de GDN y PLE, los pesos de inyección de hiperconexión y todo el bloque visual; el MTP (18 lineales y sus expertos) queda en HINT8. La tabla PLE de n-gramas (P4) vive fuera del repo, en `OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4`, y se transmite desde SSD con 76 bytes por fila.

La innovación clave de HINT es usar int8 con rotación Hadamard de 256 puntos (I8-H256-B256F) como sustrato de cómputo único: los pesos de 2 a 6 bits se decodifican en línea a int8 para aprovechar las MMA int8 x int8 de Metal 4 (NAX), reduciendo a la mitad los bytes de staging de registros y threadgroup frente a fp16/bf16. La rotación Hadamard convierte los valores atípicos en bloques casi gaussianos que comparten una única escala f32 sin recortes apreciables, y los niveles de cuantización se generan por aritmética IEEE-754 de half (fma + rint) en lugar de tablas en memoria compartida. La decodificación es determinista (paridad de 0 ULP entre f64 y f32) y auditable bit a bit sobre los kernels de referencia HINT8. No se documenta en la model card información sobre datos de entrenamiento, RLHF/DPO ni número de tokens, porque el pack es exclusivamente de cuantización.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no reevaluados en esta tarjeta).
- Atención completa con indexer DSA y capas GDN, lo que el pack soporta explícitamente en su esquema de cuantización.
- Bloque visual del modelo base conservado en BF16 (`model.visual.*`), por lo que se preserva la ruta multimodal del checkpoint original.
- MTP (multi-token prediction) preservado en HINT8, útil para decodificación especulativa en el runtime Quicksilver.
- Tabla PLE de n-gramas externa (HINT4) para memoria episódica/recuperación de n-gramas.
- Ejecución en Apple Silicon con Metal 4 (NAX) y soporte de streaming desde SSD por experto (slices de 16 KiB / 4 KiB alineados a página).
- Tool calling y uso como agente: no disponible en la documentación del pack (depende del modelo base y del runtime).

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el pack ocupa 17,76 GiB en disco y decodifica a int8 para tensor cores NAX, permitiendo servir un MoE de 35B en equipos Apple Silicon donde un checkpoint BF16 o fp16 no cabría.
- Streaming de expertos desde SSD: cada experto enrutado se almacena con el eje E en dimensión 0 en páginas de 16/4 KiB, de modo que un runtime tipo Quicksilver con `qpk`/`qsrv` puede cargar solo los expertos activados por token sin transposición previa.
- Prototipado de modelos MoE con memoria episódica: la combinación de HINT5-E3 más la tabla NGRAM-HINT4 permite experimentar con recuperación de n-gramas por PLE en un espacio total de 29,09 GiB en disco.
- Evaluación de calidad de cuantización: los kernels de referencia HINT8 permiten auditar bit a bit la KLD y la concordancia top-1 de configuraciones más agresivas, útil para investigación en cuantización de MoE.
- Servicio de bajo presupuesto de ancho de banda en estaciones de trabajo con GPU: al decodificar a int8, la presión sobre memoria y la carga de tensores por token se reducen frente a fp16.
- Experimentos con decodificación especulativa: el MTP en HINT8 permite probar verificación especulativa con el mismo pipeline int8.

## Benchmarks y rendimiento

La model card publica comparativas de KLD de 3 textos (36 ventanas × 8.192 tokens = 294.876 posiciones puntuadas, método `yaqa`, con PLE HINT4) frente a logits de referencia f32/bf16 de oMLX 0.8.5:

| Pack | bpw tronco / expertos | sel-rp KLD (top-1) | sel-code KLD (top-1) | wikitext-2 KLD (top-1) |
|---|---:|---:|---:|---:|
| HINT8-E6-P4 | 8,125 / 6,625 | 0,019731 (94,21 %) | 0,026003 (96,54 %) | 0,025637 (93,57 %) |
| HINT8-E5-P4 | 8,125 / 5,625 | 0,021908 (94,00 %) | 0,029013 (96,35 %) | 0,027432 (93,41 %) |
| HINT8-E4-P4 | 8,125 / 4,625 | 0,029105 (93,09 %) | 0,040650 (95,73 %) | 0,035070 (92,60 %) |
| HINT6-E4-P4 | 6,625 / 4,625 | 0,029752 (93,01 %) | 0,041537 (95,67 %) | 0,035867 (92,53 %) |
| HINT5-E3-P4 (este pack) | 5,625 / 3,625 | 0,059360 (90,38 %) | 0,087456 (93,78 %) | 0,068421 (89,72 %) |
| HINT4-E2-P4 | 4,625 / 2,750 | 0,140332 (85,28 %) | 0,188073 (90,76 %) | 0,161626 (84,21 %) |
| HINT4L (LUT SMEM) | 8,125 / 4,375 | datos truncados en la tarjeta | datos truncados | datos truncados |

El autor cuantifica la degradación frente a oQ4e en +29,3 % de KLD en sel-rp, +38,7 % en sel-code y +30,4 % en wikitext-2. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades en la información disponible.

## Requisitos de hardware

- Disco: 17,76 GiB (19,07 GB) para el pack y 11,33 GiB (12,16 GB) para la tabla PLE externa NGRAM-HINT4; total combinado 29,09 GiB.
- Memoria para inferencia: no disponible de forma directa. El recuento de parámetros no está verificado y las estimaciones de VRAM no deben inferirse del tamaño de pesos; el diseño int8 (3,73 bpw efectivo) reduce la memoria de pesos frente a fp16/bf16 aproximadamente a una cuarta parte en la misma arquitectura.
- GPU recomendadas: Apple Silicon con Metal 4 / tensor cores NAX (el destino explícito del pack). No se documentan requisitos para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el empaquetado está orientado a Mac con memoria unificada.
- Despliegue: runtime Quicksilver (`qpk` / `qsrv` / archivos `qwen4`), con streaming desde SSD; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Pack | bpw tronco / expertos | sel-rp KLD | sel-code KLD | wikitext-2 KLD | Licencia |
|---|---:|---:|---:|---:|---|
| HINT5-E3-P4 (este) | 5,625 / 3,625 | 0,059360 | 0,087456 | 0,068421 | Apache 2.0 |
| HINT6-E4-P4 | 6,625 / 4,625 | 0,029752 | 0,041537 | 0,035867 | Apache 2.0 |
| HINT8-E4-P4 | 8,125 / 4,625 | 0,029105 | 0,040650 | 0,035070 | Apache 2.0 |
| oQ4e (referencia del autor) | ~4 bits | no publicado | no publicado | no publicado | no disponible |

Frente a oQ4e el pack tiene un KLD entre un 29 % y un 49 % mayor según el corpus, a cambio de un presupuesto de 3,73 bpw efectivos. HINT6-E4-P4 ofrece la misma tabla PLE y ~1 bit más por peso en tronco y expertos con KLD casi la mitad en sel-rp. Fuera de la familia HINT no se proporcionan comparativas con otros modelos o cuantizaciones.

## Limitaciones y advertencias

- Menor precisión que oQ4e: el propio autor recomienda HINT6-E4-P4 o HINT8-E4-P4 si se necesita menor KLD.
- Concordancia top-1 con la referencia de solo el 89,72 % en wikitext-2, con degradación notable en generación de código (93,78 % en sel-code) respecto a packs de mayor ancho.
- Dependencia de la tabla PLE externa NGRAM-HINT4: sin ese repositorio el modelo no reproduce las evaluaciones publicadas.
- Requiere Apple Silicon con Metal 4 / NAX y runtime Quicksilver para aprovechar el diseño; en otros backends no se documenta soporte ni rendimiento.
- Las evaluaciones de calidad son de KLD frente a logits de referencia a 8.192 tokens; no hay benchmarks de capacidades (razonamiento, código, matemáticas) que validen el uso en producción.
- El checkpoint se publicó sin descargas ni validación comunitaria; licencia Apache 2.0 permite uso comercial, pero no hay garantías de soporte del autor.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta tarjeta; el pack no modifica los pesos de forma que los mitigue y la cuantización agresiva puede amplificarlos.

## Enlaces

- Hugging Face del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT5-E3-P4
- Tabla PLE externa: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Pack HINT8-E6-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4
- Pack HINT8-E5-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
- Pack HINT8-E4-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Modelo base: Qwen/Qwen4-35B-A3B (no se proporciona URL directa en la información disponible)
- Papers, blogs, repositorios y demos: no disponible en la información proporcionada
