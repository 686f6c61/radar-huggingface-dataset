# OpensourceWTF/Qwen4-35B-A3B-HINT4-E2-P4

## Resumen
Qwen4-35B-A3B-HINT4-E2-P4 es una cuantizacion HINT densa en tablas del modelo MoE Qwen4-35B-A3B, publicada por el usuario OpensourceWTF el 29 de diciembre de 2026. El objetivo es minimizar la huella de memoria en Apple Silicon Metal 4 (NAX) y en el motor Quicksilver (`qpk` / `qsrv` / `qwen4`), decodificando pesos de 2 a 6 bits directamente a `int8` para aprovechar las unidades MMA nativas de `int8 × int8` y reducir a la mitad los bytes de staging frente a `fp16`/`bf16`.

La cuantizacion asigna 4 bits (`HINT4`, 4,625 bpw) al tronco de 425 capas lineales 2D y 2 bits (`HINT2`, 2,750 bpw) a los 80 bancos de expertos enrutados. MTP se mantiene en `HINT8` y embeddings, routers, gates, convoluciones, normas y `model.visual.*` permanecen sin cuantizar en `BF16`/`F32`. La tabla PLE de n-gramas se externaliza en `OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4` (11,33 GiB) y este paquete ocupa 14,21 GiB (15,26 GB) en 23 ficheros `.safetensors`.

Es relevante ahora porque ofrece el empaquetado efectivo de 2,85 bpw mas pequeno de la familia HINT, con slices alineados a pagina para streaming desde SSD y `mscales` en disposicion row-major sin transposicion en carga. Con solo 74 descargas y 1 like, y con avisos explicitos del autor de peor KLD que `oQ4e`, es una opcion tecnica muy especifica para hardware Apple, no un sustituto de cuantizaciones estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con atencion completa, DSA indexer, GDN, expertos compartidos, MTP, PLE, hyper-connections y modulo visual |
| Parametros totales | 35B segun nombre del modelo base (recuento sin verificar; no se infiere tamano de pesos a partir de el) |
| Parametros activos | 3B segun nombre del modelo base (sin verificar) |
| Longitud de contexto | no disponible (la evaluacion se realizo a 8.192 tokens y con limite de salida de 65.536 tokens) |
| Tipos de cuantizacion | HINT4 (tronco, 4,625 bpw), HINT2 (expertos enrutados, 2,750 bpw), HINT8 en MTP, BF16/F32 sin cuantizar en embeddings, routers, gates, conv1d, A_log, dt_bias, hyper-connection block_inject_weight, vision y normas; PLE en HINT4 offloaded |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (23 ficheros, 14,21 GiB / 15,26 GB) + tabla NGRAM-HINT4 externa (11,33 GiB / 12,16 GB); combinado 25,54 GiB |

## Arquitectura y entrenamiento
HINT no es un modelo entrenado desde cero, sino una cuantizacion del Qwen4-35B-A3B base. La innovacion central es tratar `int8` con una rotacion de Hadamard de 256 puntos por bloque (`I8-H256-B256F`) como sustrato de computo universal: las matrices se calculan de forma nativa en `int8 × int8` y los pesos sub-8-bit se decodifican inline a `int8` antes de la multiplicacion. La rotacion de Hadamard reparte los canales con valores atipicos de cada bloque de 256 pesos, de modo que los 256 pesos comparten un unico `f32` block scale con poco recorte.

El empaquetado usa niveles cuasi-gaussianos derivados de aritmetica de bits IEEE-754 `half` (`fma` + `rint`), con LUT de 0 bytes en memoria compartida para evitar conflictos de bancos. Segun la model card, la decodificacion es determinista con paridad `f64`-vs-`f32` FMA (0 ULP), lo que permite auditar calidad bit a bit en los kernels de referencia `HINT8`. Los expertos enrutados (`E2`, 80 bancos) aplican `HINT2` con formula `G8 4s × 8d` y `mscales` empaquetados en 5 bits, sobre GPTQ + LDLQ + CD. El tronco (425 lineales 2D: q/k/v/o_proj, index_qk_proj, in_proj_qkv, in_proj_z, out_proj, expertos compartidos, input_mix_weight_down/up, key/value_proj de PLE y `lm_head`) usa `HINT4` con `mscales` row-major `[N, K/16]`. El eje del experto queda en dimension 0 con slices alineados a pagina (256/80/16 KiB para down_proj, 512/160/32 KiB para gate_up_proj) para streaming directo desde SSD.

No se detallan datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades
- Generacion de texto y razonamiento del modelo base Qwen4-35B-A3B, sujetos a la degradacion propia de 2,85 bpw efectivos.
- MoE con expertos enrutados a 2 bits y expertos compartidos a 4 bits; MTP conservado en `HINT8` para prediccion multi-token.
- Atencion completa con DSA indexer, capas GDN (Gated DeltaNet) con `in_proj_qkv`, `in_proj_z` y `out_proj` cuantizados, y hyper-connections.
- Soporte de PLE (n-gramas) mediante tabla externa `NGRAM-HINT4` servida con streaming desde SSD.
- Modulo visual (`model.visual.*`) sin cuantizar, por lo que la rama de vision conserva precision `BF16`/`F32`.
- Tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Multilingue: no disponible; los idiomas soportados no constan.
- Capacidad especial: decodificacion determinista a `int8` compatible con Metal 4 (NAX) y Quicksilver (`qpk` / `qsrv` / `qwen4`).

## Casos de uso
- Inferencia local en Apple Silicon con memoria unificada limitada: el paquete de 15,26 GB mas 12,16 GB de tabla PLE entra en Mac Studio / M5 Ultra con 48-64 GB, y el streaming por slices alineados a pagina permite operar con presupuesto de RAM ajustado.
- Evaluacion de tecnicas de cuantizacion: las propiedades de determinismo bit a bit (`0` ULP) permiten reproducir logits y comparar KLD entre miembros de la familia HINT (`HINT2` a `HINT8`).
- Prototipos de razonamiento y generacion de codigo en GPU integrada: el modelo base es un MoE 35B-A3B con capacidad de codigo; en este paquete sirve para pruebas de calidad percibida antes de migrar a `HINT6-E4-P4` u `oQ4e`.
- Investigacion de n-gramas offloaded (PLE): el diseno permite medir el impacto de servir la tabla `NGRAM-HINT4` desde SSD paginado frente a mantenerla en memoria.
- Demos de vision con rama visual a precision completa: el modulo `model.visual.*` no se cuantiza, por lo que tareas de descripcion de imagenes conservan los pesos originales.
- Servidores de inferencia en hardware heterogeneo: el formato `qpk`/`qsrv` permite servir el modelo en el stack Quicksilver, con la lambda expuesta por `mscales` row-major sin transposicion en carga.
- Despliegue embebido con presupuesto de disco critico: 25,54 GiB combinados es el menor empaquetado de la familia HINT.

## Benchmarks y rendimiento
La model card publica metricas parciales de calidad. No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

| Metrica | HINT4-E2-P4 | Referencia `oQ4e` / BF16 |
|---|---|---|
| KLD en `sel-rp` | +205,6% frente a `oQ4e` | `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` |
| KLD en `sel-code` | +198,4% frente a `oQ4e` | `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` |
| KLD en `wikitext-2` | +208,2% frente a `oQ4e` | `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` |
| Acuerdo top-1 (`sel-rp` / `sel-code` / `wikitext-2`) | 85,28% / 90,76% / 84,21% | BF16 `Qwen4-35B-A3B` |
| Perplejidad base BF16 de referencia | 6,7305 | Contexto 8.192, 36 ventanas × 8.191 tokens = 294.876 posiciones |
| GPQA Diamond | no se reporta valor numerico para este pack | 198 preguntas, `n_repeats = 1`, temperatura 1.0, top_p 0.95, top_k 20 |

Las mediciones se hicieron en Apple M5 Ultra, comparando los seis packs HINT en su forma expandida a `int8` sobre los kernels `HINT8`, y se comprobo que los logits del empaquetado coinciden (verificado explicitamente para `HINT8-E4-P4` y `HINT4-E2-P4`).

## Requisitos de hardware
- Almacenamiento: 15,26 GB (14,21 GiB) para los 23 `.safetensors` de este pack mas 12,16 GB (11,33 GiB) para la tabla `NGRAM-HINT4`; 25,54 GiB combinados en disco.
- VRAM/RAM estimada: no disponible como cifra oficial. El autor indica que el eje experto `E` esta en dimension 0 con streaming por slices alineados a pagina, de modo que no es necesario cargar todos los expertos simultaneamente; el espacio de trabajo depende del runtime (Quicksilver `qpk`/`qsrv`/`qwen4`) y de si la tabla PLE se sirve desde SSD.
- GPU recomendadas: Apple Silicon con Metal 4 (NAX), medido por el autor en Apple M5 Ultra. No hay datos para NVIDIA (`A100`, `H100`, `RTX 4090`) porque el formato esta orientado a Metal.
- Compatibilidad con GPU de consumo: las GPUs NVIDIA y AMD no estan soportadas por esta cuantizacion; en Apple Silicon, el limite practico es la memoria unificada del equipo (no se da minimo oficial).
- Opciones de despliegue: Quicksilver (`qpk`, `qsrv`, `qwen4`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpensourceWTF/Qwen4-35B-A3B-HINT4-E2-P4 | 35B (3B activos, sin verificar) | HINT4 tronco + HINT2 expertos + PLE HINT4 (2,85 bpw efectivos) | no disponible | Apache 2.0 | Hugging Face, 74 descargas, 1 like |
| `HINT6-E4-P4` (misma familia) | 35B (3B activos) | HINT6 tronco + HINT4 expertos + PLE HINT4 | no disponible | Apache 2.0 | Misma organizacion, segun la model card |
| `HINT8-E4-P4` (misma familia) | 35B (3B activos) | HINT8 tronco + HINT4 expertos + PLE HINT4 | no disponible | Apache 2.0 | Misma organizacion, segun la model card |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | 35B (3B activos) | oQ4e con MTP | no disponible | no disponible en la informacion | Hugging Face, referencia usada en la evaluacion |

## Limitaciones y advertencias
- Precisión reducida: el autor advierte explicitamente de que este pack es menos preciso que `oQ4e`, con entre 198% y 208% mas KLD en tres corpus y acuerdo top-1 de 84,21% a 90,76% frente a BF16. No es recomendable para tareas sensibles a alucinacion o a fidelidad de codigo.
- El recuento de 35B/3B no esta verificado y no debe usarse para estimar tamano de pesos ni VRAM.
- No se documenta el conjunto de idiomas soportados ni el contexto maximo real del modelo cuantizado.
- Disponibilidad en backend: solo Metal 4 (NAX) y Quicksilver; no hay kernels publicados para CUDA, ROCm, vLLM, llama.cpp u Ollama.
- Dependencia de disco: la tabla PLE `NGRAM-HINT4` es un artefacto externo de 12,16 GB; sin ella el modelo no funciona correctamente y los tiempos de carga con streaming desde SSD no estan medidos.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y las herramientas de runtime (Quicksilver, Metal 4) tienen sus propias condiciones.
- Nivel de adopcion muy bajo (74 descargas, 1 like, creado el 29-12-2026); el soporte y la validacion comunitaria son minimos.
- Los resultados publicados corresponden a una unica ejecucion por pack en GPQA (`n_repeats = 1`) y a un unico hardware (Apple M5 Ultra); no hay validacion independiente.
- Sesgos: no disponible; no se ha publicado analisis de sesgos para esta cuantizacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4-E2-P4
- Tabla PLE externa: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de comparacion citada en la model card: `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (no se proporciona URL en la informacion)
