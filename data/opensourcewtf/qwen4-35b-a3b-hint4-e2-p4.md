# OpensourceWTF/Qwen4-35B-A3B-HINT4-E2-P4

## Resumen

Qwen4-35B-A3B-HINT4-E2-P4 es un empaquetado de cuantizacion de muy bajo bitwidth de Qwen4-35B-A3B, un modelo MoE de ~35.000 millones de parametros totales con ~3.000 millones activos, publicado por OpensourceWTF el 29 de diciembre de 2026. No es un modelo nuevo: es una receta de compresion (HINT) que reescritura los pesos del modelo base en formatos de 4 y 2 bits manteniendo un sustrato de computo en `int8`.

El objetivo es minima huella de memoria en Apple Silicon con Metal 4 (NAX) y el runtime Quicksilver. El pack ocupa 14,21 GiB (15,26 GB) en 23 ficheros safetensors y anade una tabla PLE de n-gramas de 11,33 GiB (12,16 GB) transmitida desde SSD, lo que da 25,54 GiB combinados. El resultado es un empaquetado de 2,85 bits por peso efectivos: 4,625 bpw en el tronco y 2,750 bpw en los expertos enrutados.

Es relevante porque demuestra una via de ejecucion de modelos MoE grandes en equipos con memoria unificada limitada, sacrificando precision de forma controlada y medible: el autor reporta divergencia KL frente a referencias `oMLX 0.8.5` en tres corpus y la compara con el resto de la familia HINT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion completa, indexer DSA, capas GDN (linear attention), expertos compartidos, MTP y modulos PLE; base `qwen4_moe` |
| Parametros totales | ~35.000 millones segun el nombre del modelo base (`Qwen4-35B-A3B`); recuento exacto no disponible |
| Parametros activos | ~3.000 millones segun el nombre del modelo base (`-A3B`); recuento exacto no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (las evaluaciones usaron ventanas de 8.192 tokens) |
| Tipos de cuantizacion | HINT4 en tronco (4,625 bpw), HINT2 en expertos enrutados (2,750 bpw), HINT8 en MTP, BF16/F32 en embeddings, routers, gates, normativas y vision; ~2,85 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (23 ficheros, 15,26 GB); pesos empaquetados en `b256-plane` y `mscales` row-major, sin transposicion en carga |

## Arquitectura y entrenamiento

El modelo base es un MoE con 80 bancos de expertos enrutados (`E2` indica que se cuantizan a 2 bits), atencion completa con proyecciones `q/k/v/o`, un indexer de atencion dispersa (DSA), capas GDN con `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a/b`, `conv1d`, `A_log` y `dt_bias`, expertos compartidos con gates propios, weights de hyper-connection y un modulo MTP. Este pack no entrena el modelo: aplica cuantizacion GPTQ + LDLQ + CD sobre 80 bancos de expertos y reempaqueta 425 lineales 2D del tronco, incluidas `lm_head`, `input_mix_weight_{down,up}` y el indexer.

El mecanismo HINT trata `int8` con rotacion Hadamard de 256 puntos (`I8-H256-B256F`) como sustrato de computo y decodifica inline pesos sub-8-bit a `int8`. Esto permite usar las MMA nativas `int8 x int8` de los tensor cores de Metal 4 (NAX) y reduce a la mitad los bytes de staging de registros y threadgroups en el bucle K. La rotacion reparte los canales atipicos de forma casi gaussiana para que un unico `f32` de bloque sirva con clipping minimo. Los niveles de cuantizacion se sintetizan con aritmetica IEEE-754 `half` en lugar de tablas LUT en memoria compartida, lo que evita conflictos de bancos. La decodificacion es determinista (paridad `f64`-frente a-`f32` de 0 ULP), lo que permite auditar la calidad bit a bit frente a los kernels HINT8. Los expertos enrutados mantienen el eje `E` en la dimension 0 con rodajas alineadas a pagina (`16 KiB`/`4 KiB`) para streaming directo desde SSD.

## Capacidades

- Generacion de texto y razonamiento multi-turno mediante el modelo base Qwen4-35B-A3B.
- Generacion de codigo segun las evaluaciones reportadas sobre el corpus `sel-code`.
- Capacidades multimodales del base (`model.visual.*` se mantiene sin cuantizar en BF16/F32), aunque la informacion proporcionada no detalla tareas concretas.
- Razonamiento de multiples pasos y uso de herramientas: no disponible de forma explicita en la model card.
- Capacidades multilingues: no disponible.
- Memoria externa de n-gramas (PLE) mediante tabla HINT4 transmitida desde SSD, separada del pack principal.
- Soporte de decodificacion especulativa mediante cabezas MTP, mantenidas en HINT8.

## Casos de uso

- Inferencia local en portatiles Apple Silicon con memoria unificada de 32 GB o 48 GB: el pack completo con PLE cabe en ~25,5 GiB, lo que permite ejecutar un MoE de ~35B en equipos donde un BF16 de ese tamano no cabria.
- Despliegue con streaming desde SSD: las rodajas alineadas a pagina y el eje `E` en dimension 0 permiten cargar expertos bajo demanda con Quicksilver, idoneo para discos NVMe rapidos y modelos con expertos dispersos.
- Evaluacion de calidad de cuantizacion: util para investigar la relacion entre bitwidth efectivo y divergencia KL usando las metricas reportadas y las referencias HINT8 como techo.
- Prototipado de aplicaciones de codigo asistido en desarrollo: adecuado para entornos de pruebas y generacion de completado con latencia reducida por el menor ancho de banda de memoria.
- Investigacion educativa sobre rotacion Hadamard y cuantizacion post-entrenamiento: la model card documenta formulas de bitwidth y niveles de cuantizacion reutilizables.
- Benchmarks reproducibles en Apple Silicon: las metricas KLD con ventanas de 8.192 tokens y la evaluacion bit a bit frente a `oMLX 0.8.5` sirven como banco de pruebas para pipelinas de cuantizacion.

## Benchmarks y rendimiento

Divergencia KL de 3 corpus (`36` ventanas x `8.192` tokens = 294.876 posiciones puntuadas, metodo `yaqa`, con PLE HINT4) frente a referencias `oMLX 0.8.5`:

| Pack | Tronco / Expertos bpw | sel-rp KLD (top-1) | sel-code KLD (top-1) | wikitext-2 KLD (top-1) |
|---|---:|---:|---:|---:|
| HINT8-E6-P4 | 8,125 / 6,625 | 0,019731 (94,21 %) | 0,026003 (96,54 %) | 0,025637 (93,57 %) |
| HINT8-E5-P4 | 8,125 / 5,625 | 0,021908 (94,00 %) | 0,029013 (96,35 %) | 0,027432 (93,41 %) |
| HINT8-E4-P4 | 8,125 / 4,625 | 0,029105 (93,09 %) | 0,040650 (95,73 %) | 0,035070 (92,60 %) |
| HINT6-E4-P4 | 6,625 / 4,625 | 0,029752 (93,01 %) | 0,041537 (95,67 %) | 0,035867 (92,53 %) |
| HINT5-E3-P4 | 5,625 / 3,625 | 0,059360 (90,38 %) | 0,087456 (93,78 %) | 0,068421 (89,72 %) |
| HINT4-E2-P4 (este pack) | 4,625 / 2,750 | 0,140332 (85,28 %) | no disponible en el texto extraido (90,76 % segun el resumen) | no disponible en el texto extraido (84,21 % segun el resumen) |

Segun el propio autor, este pack es entre un 205,6 % y un 208,2 % peor en KLD que `oQ4e` en `sel-rp`, `sel-code` y `wikitext-2`. No hay resultados MMLU, HumanEval, GSM8K ni evaluación de tarea final publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano: 14,21 GiB (15,26 GB) para el pack principal y 11,33 GiB (12,16 GB) para la tabla PLE; 25,54 GiB en disco combinados. La RAM activa sera inferior si el runtime realiza streaming de expertos y de n-gramas, pero no se proporciona el numero exacto.
- GPU recomendadas: Apple Silicon con soporte Metal 4 (NAX) es el destino declarado por el autor. No se indica compatibilidad ni rendimiento en GPU NVIDIA o AMD.
- ¿Cabe en GPU consumer? Si, en Apple Silicon con memoria unificada >=32 GB (o >= 48 GB para margen de contexto y activaciones).
- Opciones de despliegue: Quicksilver (`qpk` / `qsrv` / `qwen4`) es el runtime citado. Otros runtimes (llama.cpp, MLX, vLLM, Ollama, TGI) no estan documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | KLD (sel-rp) | Bitwidth efectivo | Licencia | Formato/Plataforma |
|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-HINT4-E2-P4 (este pack) | ~35B totales / ~3B activos | 0,140332 | ~2,85 bpw | Apache 2.0 | safetensors HINT, Apple Silicon |
| Qwen4-35B-A3B-HINT6-E4-P4 | ~35B totales / ~3B activos | 0,029752 | ~4,8 bpw | Apache 2.0 | safetensors HINT, Apple Silicon |
| Qwen4-35B-A3B-HINT8-E4-P4 | ~35B totales / ~3B activos | 0,029105 | ~5,3 bpw | Apache 2.0 | safetensors HINT, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base BF16) | ~35B totales / ~3B activos | referencia | 16 bpw | Apache 2.0 | safetensors BF16, multiplataforma |
| `oQ4e` (referencia citada) | no disponible | ~0,046 (implicito, -205,6 % frente al pack) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precision reducida: el propio autor advierte de que `HINT4-E2-P4` es sustancialmente menos preciso que `oQ4e` (mas del 200 % de KLD adicional en los tres corpus evaluados) y aconseja `HINT6-E4-P4` o `HINT8-E4-P4` si se busca menor KLD.
- Alucinacion: no hay datos sobre tasa de alucinacion; con 2 bits por peso en expertos, la generacion puede degradarse en tareas sensibles.
- Sesgos: no disponible. No se publica analisis de sesgo.
- Idiomas: no disponible; no se especifica que idiomas mantiene el modelo tras la cuantizacion.
- Licencia: Apache 2.0, uso comercial permitido, con obligacion de atribucion y conservacion del aviso de licencia.
- Dependencia de plataforma: solo documentado para Apple Silicon Metal 4 (NAX) y Quicksilver; en otras plataformas los kernels HINT no estan disponibles y no se puede garantizar ejecucion correcta.
- La tabla PLE de n-gramas se distribuye como repositorio separado (`OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4`) y es necesaria para replicar las metricas.
- Peso de la evaluacion: las metricas KLD se comparan frente a `f32`/`bf16` de `oMLX 0.8.5`, no frente a evaluaciones de tareas downstream; no hay MMLU, HumanEval ni GSM8K.
- Repo recien creado (29 de diciembre de 2026), con 0 descargas y 0 likes; no existe validacion community de la ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4-E2-P4
- Tabla PLE n-gramas: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Packs de la familia HINT citados:
  - https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4
  - https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
  - https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Graficas y recursos referenciales en el repo del pack (`charts/hint_kld_bars_x16x9.png`, `charts/hint_kld_pareto_x16x9.png`)
- Runtime Quicksilver (`qpk` / `qsrv` / `qwen4`) y kernels HINT/NAX: no se proporciona URL en la informacion disponible
