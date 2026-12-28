# V3sr/Hy4.1-flash-chonk-GGUF

## Resumen

Hy4.1-flash-chonk-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal `tencent/Hy4.1-flash`, publicada por el usuario V3sr el 24 de diciembre de 2026. El modelo base es un transformer de tipo mixture-of-experts (MoE) con soporte de entrada imagen-texto, y esta redistribucion lo empaqueta en formatos de baja precision (IQ2_M, IQ3_XS, IQ4_XS y Q4_K_M) con un tronco comun en Q6p de 6,04 GiB.

La particularidad del empaquetado es que cada cuantizacion se divide en dos ficheros: la Parte 1 contiene el modelo objetivo y la Parte 2 contiene una tabla Engram de 33,19 GiB en formato IQ4_NL, mapeada bajo demanda para no ocupar VRAM ni RAM fijada. Ademas se incluyen un drafter DFly2.1 de 0,85B parametros para decodificacion especulativa y proyectores de vision opcionales.

El modelo resulta relevante porque permite ejecutar un MoE multimodal de gran tamano en GPUs de consumo de 24 GB mediante el runtime chonk.cpp, con cuantizaciones que van de 86,44 GiB a 122,84 GiB totales en disco pero con un tronco activo de solo 6,04 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion multi-cabeza latente (MLA) y LatentMoE; variante multimodal imagen-texto |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se debe inferir de los pesos) |
| Parametros activos | No disponible (el repositorio incluye un drafter DFly2.1 de 0,85B, pero no es el modelo objetivo) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | IQ2_M, IQ3_XS, IQ4_XS, Q4_K_M (con tronco Q6p); drafter en Q4_K_M, Q8_0 y BF16; proyector de vision en Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (categoria "other") |
| Formato de pesos | GGUF (dos partes por cuantizacion mas drafter y mmproj separados) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un transformer de tipo mixture-of-experts segun las etiquetas del repositorio (`moe`), con atencion de tipo MLA y proyecciones LatentMoE. El empaquetado de V3sr descompone los tensores en tres categorias: 261 tensores Q6_K para matrices grandes de atencion y expertos compartidos, 271 tensores Q8_0 para embeddings, LM head, cuellos de botella MLA y proyecciones LatentMoE, y 724 tensores F32 para normas, routers, iHC e indexadores. Todas las normas, routers e indexadores permanecen en F32, y los packs incluyen el tensor `blk.%d.exp_probs_b.bias`.

El tronco Q6p de la Parte 1 ocupa 6,04 GiB, mientras que la tabla Engram de la Parte 2 ocupa 33,19 GiB y se mapea bajo demanda. La cuantizacion se construyo con pesos de importancia analitica solo sobre pesos, sin corpus de calibracion de texto ni WikiText. Se ofrecen ademas proyectores de vision (`mmproj-Hy4.1-flash-Q8_0.gguf` de 0,73 GiB y `mmproj-Hy4.1-flash-BF16.gguf` de 0,97 GiB) y un drafter DFly2.1 de 0,85B con esquema de 60 KV, destinado a decodificacion especulativa mediante `--spec-type draft-dfly21`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo RLHF o DPO, ya que la model card del modelo base no esta incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` y `endpoints_compatible`).
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con soporte de proyector de vision separado.
- Razonamiento multi-paso y modo agente implicitos en el modelo base: no disponibles en detalle.
- Tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta presente).
- Decodificacion especulativa mediante el drafter DFly2.1 incluido.
- Gestion de memoria por capas mediante cache MoE (`--moe-cache-mib`) y offload de expertos.

## Casos de uso

- Inferencia local de un MoE multimodal en GPU de 24 GB: usando la cuantizacion IQ2_M-Q6p con `--moe-cache-mib 15360` el tronco de 6,04 GiB cabe con holgura y la tabla Engram se mapea bajo demanda, permitiendo ejecutar un modelo que en BF16 no cabria en una sola GPU consumer.
- Analisis de imagenes en entornos sin nube: el proyector `mmproj-Hy4.1-flash-BF16.gguf` (0,97 GiB) habilita la entrada visual, util para clasificacion documental o descripcion de imagenes en local.
- Servicio conversacional autohospedado con `llama-server`: el modelo expone una API compatible con endpoints y soporta 32768 tokens de contexto, adecuado para atencion al cliente multi-turno con historial largo.
- Generacion aumentada por recuperacion (RAG) sobre documentos extensos: la ventana de 32768 tokens permite introducir varios fragmentos de contexto sin truncar, y la carga en dos ficheros GGUF simplifica el despliegue.
- Evaluacion comparativa de cuantizaciones: los packs IQ2_M, IQ3_XS, IQ4_XS y Q4_K_M permiten medir el compromiso entre calidad (KLD frente a BF16) y huella en disco/VRAM para elegir el punto optimo de cada despliegue.
- Aceleracion de prototipos con decodificacion especulativa: el drafter DFly2.1-Q4_K_M de 0,49 GiB y `--spec-type draft-dfly21` permiten pruebas rapidas de latencia en entornos de investigacion.
- Pipelines offline en hosts con RAM abundante y GPU modesta: el offload de expertos a CPU (`-ot ffn_.*_exps\.weight=CPU`) permite ejecutar el modelo completo en un servidor bloqueado de memoria sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si aporta datos de divergencia KL (KLD) frente a la referencia BF16 (`Serveurperso/Hy4.1-flash-GGUF`) sobre WikiText-2 raw con `-c 512 -b 512 -ub 512`, 14 chunks y 3.570 tokens puntuados, ejecutado con chonk.cpp v2.4.2 CUDA en una NVIDIA RTX PRO 5000:

| Cuantizacion | KLD media | KLD mediana | Same Top-1 |
|---|---:|---:|---:|
| IQ2_M-Q6p | 0,630 +/- 0,026 | 0,115 | 76,3% |
| IQ3_XS-Q6p | 0,446 +/- 0,021 | 0,077 | 79,7% |
| IQ4_XS-Q6p | 0,230 +/- 0,013 | 0,029 | 86,6% |
| Q4_K_M-Q6p | 0,218 +/- 0,013 | 0,025 | 86,1% |

Notas del autor: el ruido de batch-size (BF16 contra BF16 a `b4096` frente a `b512`) mide 0,070 +/- 0,007 de KLD media y 92,5% de top-1, y no se ha restado de la tabla anterior. La perplejidad bruta de los cuatro packs (29,88 a 33,26) salio por debajo de la referencia BF16 (34,12), algo que el autor atribuye a la construccion sin corpus de calibracion y que esta en revision. Los resultados no son comparables con KLD medidos sobre otros corpus o longitudes de contexto.

## Requisitos de hardware

- VRAM: el tronco Q6p ocupa 6,04 GiB; con `--moe-cache-mib 15360` el autor opera en una GPU de 24 GB. Las cuantizaciones IQ2_M a Q4_K_M se diferencian sobre todo en el tamano de la Parte 1 (de 53,25 a 89,65 GiB), no en el tronco.
- La Parte 2 (tabla Engram, 33,19 GiB) se mapea bajo demanda y no consume VRAM ni RAM fijada.
- GPU recomendadas: NVIDIA RTX PRO 5000 (usada por el autor para medir KLD); en el comando de ejemplo se indica una GPU de 24 GB. No se especifican modelos concretos de consumer GPU mas alla de esa referencia.
- Drafter y proyector de vision: suman menos de 1 GiB si se usan Q4_K_M / Q8_0; hasta 2,56 GiB si se usan las versiones BF16.
- Despliegue: `llama.cpp` (stock) o `chonk.cpp` (releases en GitHub). Se usa `llama-server` con `-cmoe`, `--moe-cache-mib`, `-ngl 99` y `-c 32768`.
- Latencia y throughput: no disponibles.
- Offload de expertos a CPU soportado (`-ot ffn_.*_exps\.weight=CPU`).

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo referencia el modelo base `tencent/Hy4.1-flash` y la cuantizacion BF16 alternativa `Serveurperso/Hy4.1-flash-GGUF` (usada como referencia de KLD), sin tablas comparativas frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia `tencent-hy-license` (categoria "other") puede imponer restricciones de uso comercial; es necesario revisar el fichero `LICENSE` antes de desplegar.
- La cuantizacion se realizo sin corpus de calibracion (solo pesos de importancia analitica), y las perplejidades brutas de los packs salieron por debajo de BF16, un resultado que el autor deja en revision. La calidad real de las cuantizaciones bajas (IQ2_M e IQ3_XS) no esta completamente validada.
- Los datos de KLD provienen de una unica ejecucion de 14 chunks a contexto 512; no hay validacion a contextos largos ni sobre otros dominios.
- Los parametros totales y activos del modelo base no estan verificados en el repositorio; no se debe inferir el tamano ni la VRAM a partir del recuento de parametros.
- El tamano del repositorio es de 924,1 GB; es necesario descargar solo la cuantizacion deseada (Parte 1 y Parte 2 emparejadas).
- Riesgo de alucinacion, sesgos y comportamiento multilingue: no documentados en la model card proporcionada.
- El empaquetado requiere alinear los parametros del servidor (`-cmoe`, `-lm none`, `--moe-cache-mib`) con el VRAM disponible; omision puede impedir la carga o provocar errores de memoria.
- Es necesario descargar el drafter DFly2.1 correcto para cada esquema de KV (60-KV) y el proyector mmproj para vision; la ausencia de estos componentes limita la funcionalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/Hy4.1-flash-chonk-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Runtime alternativo: https://github.com/V3sr/chonk.cpp
- Releases de chonk.cpp: https://github.com/V3sr/chonk.cpp/releases
- Coleccion de packs verificados para una sola GPU: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
- Cuantizacion BF16 de referencia: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF
