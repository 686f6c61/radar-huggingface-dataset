# yujiepan/ling-3.3-flash-tiny-random

## Resumen

`yujiepan/ling-3.3-flash-tiny-random` es un checkpoint aleatorio de tamano minimo derivado de `inclusionAI/Ling-3.3-flash`, publicado por el usuario `yujiepan` el 30 de diciembre de 2026. No es un modelo entrenado: su proposito explicito es servir como banco de pruebas para depurar la pila de inferencia (vLLM, parsers `ling3`, cuantizacion FP8 por bloques y torre de vision), no para generar texto con sentido.

El checkpoint reproduce a escala reducida la arquitectura completa del modelo base: un transformer hibrido MoE con atencion KDA y CSA, 16 capas de decodificador (14 KDA y 2 CSA), 4 capas FFN densas y 12 MoE, con 96.553.616 parametros totales en el Hub (140,6 MB en un unico `model.safetensors`). Mantiene la misma tabla de vocabulario de 157.184 filas y el mismo esquema de precision FP8 en bloques de 128x128 con excepciones en BF16/F32.

Su relevancia es practica para ingenieros de infraestructura: permite validar rutas de codigo concretas (particionado TP=4, umbral de prefijo denso CSA de 2.052 tokens, contabilidad de tokens multimedia, parser de razonamiento y de tool calling) sobre cuatro GPU H20 sin necesidad de cargar los 566,68 GB (53 ficheros) del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion KDA + CSA y torre de vision (`bailing_moe_v3_vl`) |
| Parametros totales | 96.553.616 (43,80 M BF16 + 17,86 K F32 + 52,74 M F8_E4M3) |
| Parametros activos | No disponible (16 expertos enrutados, top-k 8, 1 compartido) |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa `--max-model-len 4096` |
| Tipos de cuantizacion | FP8 en bloques 128x128 con excepciones BF16/F32; ejecucion en `--dtype bfloat16` |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`model.safetensors`, 140,6 MB) con codigo remoto (`custom_code`) |

## Arquitectura y entrenamiento

El modelo replica la topologia de Ling-3.3-flash en version reducida: 16 capas de decodificador, de las cuales 14 usan atencion KDA y 2 usan CSA; 4 capas densas y 12 capas MoE con 16 expertos enrutados, top-k 8 y 1 experto compartido. La anchura residual es de 128, la FFN densa de 512 y la intermedia de los expertos de 512. Las cabezas de atencion son 8, con Q LoRA de 128 y KV LoRA de 512; las dimensiones QK nope+RoPE son 128+64 y la de V es 128. El indexador CSA conserva 32 cabezas de 128 dimensiones, top-k 2.048, ratio 4 y pooling ponderado. La torre de vision se reduce a profundidad 4, anchura 32 y 4 cabezas. No hay capa MTP ni embeddings atados (vocabulario de 157.184 filas en dos tablas independientes).

La eleccion de anchura 128 responde a una restriccion del runtime: `per_token_group_quant_fp8` de vLLM exige que la anchura de entrada de `qkv_proj` sea divisible por el grupo de activacion de 128, y las anchuras 8, 16, 32 y 64 fallan la asercion. Las intermedias de 512 permiten particiones de 128 con TP=4. El checkpoint no ha sido entrenado: los pesos son inicializaciones aleatorias, por lo que no produce texto con sentido.

## Capacidades

- Generacion de texto y conversacion en formato chat (plantilla conversacional, `pipeline_tag: image-text-to-text`).
- Entrada multimodal: imagen y video, con `decord` requerido para video; los ejemplos de validacion cubren texto, imagen, video e imagen+video.
- Contabilidad de tokens multimedia verificada por el validador del repositorio.
- Parser de razonamiento y parser de tool calling nativos (`--reasoning-parser ling3`, `--tool-call-parser ling3`) con auto tool choice habilitado.
- Ejercicio de rutas de contexto largo con umbral de prefijo denso CSA de 2.052 tokens.
- Salida de logprobs finitos (validados a 10 tokens).
- No disponible: capacidades efectivas de razonamiento, codigo o matematicas, dado que los pesos son aleatorios.

## Casos de uso

- Validacion de despliegue en vLLM: probar la combinacion commit `32a5b8bc8b30fc18d3874560309a08ce29b8eaa0` + `transformers 5.24.0` + `torch 2.14.1+cu130` antes de invertir en el modelo completo de 566,68 GB.
- Verificacion de particionado TP=4: la anchura residual 128 y las intermedias de 512 permiten comprobar el reparto de tensores sin desplegar el modelo real.
- Integracion continua de parsers: ejercitar `ling3` de razonamiento y de tool calling con respuestas deterministicas (`temperature: 0`) para detectar regresiones en los parsers.
- Pruebas de cuantizacion FP8 por bloques: validar la carga de proyecciones FP8 128x128 con excepciones BF16/F32 en el camino de `per_token_group_quant_fp8`.
- Pruebas del pipeline de entrada multimedia: ejercitar el procesador de imagen y video (incluido `decord`) y la contabilidad de tokens multimedia en el servidor.
- Pruebas de memoria y configuracion de servidor: el repositorio documenta una ejecucion verificada con `--gpu-memory-utilization 0.25`, `--max-num-seqs 4` y `--max-num-batched-tokens 4096`, util para ajustar parametros antes de escalar.
- Pruebas de umbral de atencion CSA: enviar prompts por encima de 2.052 tokens para cubrir la ruta de prefijo denso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los pesos son aleatorios y la propia model card advierte de que no producen texto con sentido.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 140,6 MB en disco (0,1 GB de repositorio); la ejecucion verificada usos cuatro NVIDIA H20 (SM90) con TP=4 y `--gpu-memory-utilization 0.25`.
- GPU recomendadas: cuatro NVIDIA H20 (SM90) es la configuracion verificada; no se documentan otras GPU, ni siquiera consumer.
- Cabida en consumer GPU: no verificado. Por tamano bruto el archivo es pequeno, pero el runtime verificado exige TP=4 y kernels FP8 SM90.
- Opciones de despliegue: vLLM en el commit `32a5b8bc8b30fc18d3874560309a08ce29b8eaa0` o el wheel nightly correspondiente de `wheels.vllm.ai`; codigo remoto activado con `--trust-remote-code`; `decord` para entrada de video. Los flags de attention backend y CUDA graph deben dejarse en los valores por defecto.
- Latencia y throughput: no disponibles. La configuracion del ejemplo limita a 4 secuencias concurrentes y 4.096 tokens en lote.
- No se documenta soporte mediante llama.cpp, Ollama, TensorRT-LLM ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yujiepan/ling-3.3-flash-tiny-random` | 96,55 M (16 capas: 14 KDA + 2 CSA) | 16 | No disponible (ejemplo con 4.096) | No disponible | Hugging Face, 0 descargas |
| `inclusionAI/Ling-3.3-flash` | No disponible (566,68 GB en FP8, 53 ficheros) | 72 (63 KDA + 9 CSA; 512 expertos) | No disponible | No disponible | Hugging Face |
| Otros modelos | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion significativa es con su modelo base: el tiny reduce 72 capas a 16, 512 expertos a 16 (manteniendo top-k 8 y 1 compartido) y la anchura residual de 4.096 a 128, apagando el checkpoint de 566,68 GB a 140,6 MB.

## Limitaciones y advertencias

- Los pesos son aleatorios: no produce texto con sentido en ningun caso de uso real.
- La model card indica que el repositorio se ha generado con DeepSeek-V4.1-Flash; debe auditoriarse el codigo remoto antes de ejecutarlo con `--trust-remote-code`.
- Licencia no disponible explicitamente: no puede asumirse ningun permiso de uso comercial.
- El proyecto base son los tags `base_model:quantized` sobre Ling-3.3-flash; no se declara cuantizacion adicional por parte de `yujiepan`.
- Requiere una version muy concreta de vLLM (commit `32a5b8bc8b30fc18d3874560309a08ce29b8eaa0`) con implementacion nativa CSA `bailing_v3` y parsers `ling3`; versiones anteriores pueden fallar.
- Advertencia de uUso en produccion: no debe usarse como modelo entrenado; no hay datos de sesgo, alucinacion ni rendimiento multilingue porque el checkpoint no fue entrenado.
- Datos ausentes en la ficha: licencia, idiomas, contexto maximo oficial, benchmarks y latencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/yujiepan/ling-3.3-flash-tiny-random
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Wheel de vLLM del commit verificado: https://wheels.vllm.ai/32a5b8bc8b30fc18d3874560309a08ce29b8eaa0/
- Script de generacion del repositorio: `.meta/create_model.py`
- Estructura y log del modelo: `.meta/model.log`
- Entorno: `.meta/env.json`
- Enlace de la busqueda web: https://www.webopedia.com/crypto/learn/erc-4337-explained/ (ERC-4337, cuenta sin relacion con el modelo)
