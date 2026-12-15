# Xylolabs/gemma-4-31B-Tensix-BFP8

## Resumen

Xylolabs/gemma-4-31B-Tensix-BFP8 es una cuantización en bloque de punto flotante (block floating point) del modelo multimodal google/gemma-4-31B, empaquetada en tiles para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es ejecutar un modelo de 31.000 millones de parámetros sobre NPUs de Tenstorrent mediante el runtime tensix-runner, en lugar de GPUs convencionales.

La variante BFP8 mantiene atención y MLP en bfloat8_b con el resto de capas en bf16, lo que reduce el peso a 37,941 GB frente a los 58,7 GB del repositorio completo. Según la model card, la divergencia media KL respecto a BF16 es de 0,00154 sobre 8.184 posiciones de texto en inglés y coreano, un valor muy bajo que indica una degradación mínima de la distribución de salida.

Es relevante porque demuestra una vía de despliegue de modelos frontera de 31B en hardware no-GPU con formatos de cuantización nativos del silicio Tensix, y porque publica cifras de rendimiento reales (prefill, decode, latencia de primer token y consumo) sobre una placa TT-QuietBox 2 con Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 31B (segun el identificador del modelo base google/gemma-4-31B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card reporta evaluacion de decode a profundidad 4096) |
| Tipos de cuantizacion | BFP8 (atención y MLP en bfloat8_b, resto bf16) y BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto bf16); block floating point en tiles Tensix |
| Idiomas soportados | no disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (bfp8-packed/, bfp4-packed/); conversion a rejilla BF16 para Transformers mediante tensix_bfp.packed unpack |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B, un transformer multimodal de 31.000 millones de parámetros con pipeline image-text-to-text, documentado en el informe tecnico Gemma 4 Technical Report (arXiv:2607.02770). Xylolabs no entrena el modelo: aplica cuantizacion en bloque de punto flotante (block floating point) con escalas compartidas por bloque y empaqueta los pesos en el formato de tiles que consumen las NPUs Tensix de Tenstorrent a traves de tt-metal, tt-nn y tt-forge.

La cuantizacion BFP8 usa bfloat8_b en las matrices de atención y MLP y deja el resto de tensores en bf16, con un tamaño resultante de 37,941 GB. La variante BFP4 baja el MLP a bfloat4_b y ocupa 27,537 GB. La model card reporta la divergencia KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,00154 para BFP8 y 0,02813 para BFP4. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva (el modelo es de tipo pretrained, continua texto y no incluye plantilla de chat).
- Procesamiento multimodal image-text-to-text segun el pipeline declarado, aunque la model card advierte de que la torre de vision todavia no se ejecuta en dispositivo.
- Razonamiento y conocimiento general heredados de Gemma 4 31B (sin benchmarks publicados en esta ficha).
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles y coreano; el conjunto completo de idiomas no esta disponible.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner (commit e4361257 o posterior).
- Decodificacion trazada (traced decode) y soporte de paralelismo tensorial entre dos chips Blackhole en la build BFP8.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Inferencia de un modelo de 31B en hardware Tenstorrent: el caso principal es desplegar Gemma 4 31B sobre Wormhole o Blackhole sin GPU, usando tensix-runner con los pesos ya empaquetados en tiles y evitando conversion en tiempo de carga.
- Servicio de continuacion de texto y generacion de documentos: al ser un modelo pretrained sin plantilla de chat, encaja en tareas de completado de texto, resumen y redaccion por prefijo, con 37,9 GB de pesos BFP8 que caben en una placa p300c de dos chips.
- Evaluacion de cuantizacion en produccion: el par BFP8/BFP4 permite comparar calidad (KL 0,00154 frente a 0,02813) contra coste (37,9 GB frente a 27,5 GB) y rendimiento (12,2 frente a 9,8 tok/s en decode) para elegir el compromiso adecuado.
- Investigacion en formatos block floating point: los pesos tile-packed y el script de desempaquetado a rejilla BF16 permiten reproducir experimentos de cuantizacion y medir el impacto en Transformers.
- Prototipado de pipelines multimodales en el futuro: el modelo declara image-text-to-text y, cuando la torre de vision se ejecute en dispositivo, podra usarse para descripcion de imagenes y preguntas sobre imagenes en NPU.
- Benchmarking de infraestructura: las cifras publicadas (prefill 1.232 tok/s, primer token 415,5 ms con prompt de 512 tokens, decode 12,2 tok/s y 128,7 W en BFP8) sirven como referencia para validar placas Blackhole y comparar configuraciones de reloj y trazado.
- Despliegue en entornos con restriccion de consumo: la variante BFP4 reduce el consumo de decode a 71,7 W frente a 128,7 W de BFP8, util en nodos con presupuesto termico o electrico limitado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decode simple sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner:

| Cuantizacion | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Consumo en decode (W) | KL media a BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP4 | 1.079 | 474,5 | 9,8 | 9,4 | 71,7 | 0,02813 |
| Xylolabs BFP8 | 1.232 | 415,5 | 12,2 | 11,6 | 128,7 | 0,00154 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. La build BFP8 usa dos chips Blackhole en paralelismo tensorial; la BFP4 usa un chip. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPUs Tenstorrent, no en GPU. Tamano de pesos: 37,941 GB en bfp8-packed y 27,537 GB en bfp4-packed (repositorio completo: 58,7 GB).
- GPU recomendadas: no disponible; el formato de pesos es especifico de Tensix y no es directamente cargable en CUDA. Para GPU habria que desempaquetar a rejilla BF16 con tensix_bfp.packed unpack.
- Consumer GPU: no disponible en el formato publicado; tras desempaquetar a BF16, un modelo de 31B no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional.
- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole; las cifras publicadas corresponden a una placa p300c con Blackhole (un chip en BFP4, dos chips en BFP8).
- Opciones de despliegue: tensix-runner (commit e4361257 o posterior), sobre TT-NN 0.83.0 con KMD 2.12.0 y firmware 19.15.0; Transformers solo tras desempaquetar a BF16.
- Latencia y throughput: primer token 415,5 ms (BFP8) y 474,5 ms (BFP4) con prompt de 512 tokens; decode 12,2 tok/s (BFP8) y 9,8 tok/s (BFP4) a batch 1; prefill 1.232 tok/s (BFP8) y 1.079 tok/s (BFP4).
- Consumo: 128,7 W en decode para BFP8 y 71,7 W para BFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tensix-BFP8 | 31B | no disponible | KL 0,00154 a BF16; 12,2 tok/s decode en Blackhole | apache-2.0 | Hugging Face, pesos Tensix |
| Xylolabs BFP4 (misma familia) | 31B | no disponible | KL 0,02813 a BF16; 9,8 tok/s decode en Blackhole | apache-2.0 | Hugging Face, pesos Tensix |
| google/gemma-4-31B (modelo base) | 31B | no disponible | referencia BF16 | apache-2.0 | Hugging Face, safetensors |
| Otras cuantizaciones de Gemma 4 31B (GPTQ, AWQ, GGUF) | 31B | no disponible | no disponible | apache-2.0 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es pretrained: continua texto y no incluye plantilla de chat, por lo que no debe usarse como asistente conversacional sin ingenieria de prompt adicional.
- La torre de vision no se ejecuta en dispositivo todavia; las cifras de rendimiento son solo con prompts de texto.
- Los pesos estan empaquetados en tiles Tensix y no son cargables directamente en Transformers ni en runtimes CUDA; requieren tensix-runner o desempaquetado previo a BF16.
- La cuantizacion introduce divergencia respecto a BF16: KL media de 0,00154 en BFP8 y 0,02813 en BFP4, con evaluacion limitada a ingles y coreano.
- La evaluacion de calidad cubre solo 8.184 posiciones de dos corpus; no hay benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos para esta cuantizacion; se heredan los del modelo base Gemma 4 31B.
- Licencia Apache 2.0 heredada del modelo base, con cambios listados en NOTICE; no se indican restricciones adicionales para uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El comando de descarga de la model card referencia el repositorio Xylolabs/gemma-4-31B-Tenstorrent-Tensix, distinto del ID de esta ficha (Xylolabs/gemma-4-31B-Tensix-BFP8); conviene verificar la ruta antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
- Commit tensix-runner 5fd3503: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Commit tensix-runner 70287df: https://github.com/XylolabsInc/tensix-runner/tree/70287df384a7751b91e23a0582afa75c1d3f8ce1
