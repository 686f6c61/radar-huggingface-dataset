# SurjoLabs/indic-translate-NVFP4

## Resumen

`SurjoLabs/indic-translate-NVFP4` es un checkpoint cuantizado en NVFP4 (W4A4, 4 bits en pesos y activaciones, bloque de 16) del modelo `bodhan-ai/indic-translate`, un Gemma 4 E4B de 7,94 mil millones de parametros orientado a traduccion bidireccional entre ingles y ocho idiomas indicos (bengali, hindi, asamés, tamil, télugu, maratí, guyaratí y urdu). Lo publica SurjoLabs y esta pensado para servirse en vLLM con el backend `modelopt_fp4`.

El checkpoint reduce el almacenamiento de pesos de unos 15,9 GB en bfloat16 a aproximadamente 10,0 GB, manteniendo en bfloat16 el `lm_head`, la torre de vision, las normas, la torre de audio y las proyecciones por capa de entrada de Gemma 4. Segun la evaluacion del autor sobre 152 prompts retenidos, el rendimiento en chrF es practicamente identico al bf16 (60,43 frente a 60,28) y mejora el rendimiento del servidor en torno a un 33 % en filas por segundo y un 34 % en tokens generados por segundo.

Su relevancia radica en que demuestra una receta de calibracion especifica para dominios de traduccion, en lugar de usar solo texto generico, y en que servidores de traduccion multilingue pueden beneficiarse del ahorro de memoria y de latencia sin degradacion medible de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (texto, vision y audio); el checkpoint conserva el pipeline image-text-to-text |
| Parametros totales | 7,94 mil millones (segun la model card del checkpoint) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de servicio `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A4 con bloque de 16, escalas de bloque en FP8 y escala de activacion estatica por tensor calibrada; pesos y activaciones de 4 bits; KV cache sin cuantizar |
| Idiomas soportados | Ingles (en), bengali (bn), hindi (hi), asames (as), tamil (ta), telugu (te), marati (mr), guyarati (gu), urdu (ur) |
| Licencia | Bodhan AI Open Model License segun la model card (el campo de licencia de la ficha de Hugging Face figura como no disponible); se conservan los ficheros de licencia del modelo base |
| Formato de pesos | Safetensors cuantizados con NVIDIA ModelOpt 0.49, etiqueta `nvfp4`, cargables en vLLM con `--quantization modelopt_fp4` |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 E4B multimodal con 7,94 mil millones de parametros y torres de vision y audio, cuyo contrato de prompt para traduccion es un unico turno de usuario con la plantilla `Translate the following text into {target}:\n\n{text}`, decodificacion greedy y token de parada `<turn|>`. El checkpoint NVFP4 aplica cuantizacion de pesos y activaciones a 4 bits con bloques de 16 mediante la configuracion `NVFP4_W4A4_WEIGHT_MSE_FP8_SWEEP_CFG` de ModelOpt: barrido de error cuadratico medio en las escalas de peso con escalas de bloque FP8, escalas de activacion dinamicas por bloque y una escala de activacion maxima estatica por tensor calibrada sobre el corpus. Quedan excluidos de la cuantizacion el `lm_head`, la torre de vision y sus embeddings embebidos, las normas, la torre de audio y las proyecciones de entrada por capa de Gemma 4 (`per_layer_input_gate`, `per_layer_projection` y `per_layer_model_projection`).

La calibracion se hizo sobre un corpus mixto de 769 prompts y 79.478 tokens, con lotes ordenados por longitud de hasta 8 secuencias y 8.192 tokens con relleno. El corpus incluye 700 pares de frases (FLORES-200+ y OPUS-100, principalmente en→bn y bn→en, con cantidades menores de en→hi, en→ta, en→te, en→mr, en→gu, en→ur y sus direcciones inversas), 39 documentos (parrafos de Wikipedia y de FLORES de 20 frases), 14 documentos de codigo y formato (Python, TypeScript, bash, SQL, JSON, HTML, markdown, YAML, CSV, regex, LaTeX y Go) y 16 filas de TinyStories. El autor descarta `NVFP4_AWQ_LITE_CFG` porque ModelOpt exporta `NVFP4_AWQ`, que vLLM 0.36 no carga, y senala que la calibracion con `nvfp4_act_headroom` queda dentro del ruido (60,03 chrF y 72,66 de ida y vuelta).

## Capacidades

- Traduccion automatica bidireccional entre ingles y ocho idiomas indicos, con enfasis especial en en→bn y bn→en.
- Generacion de texto conversacional con plantilla de chat, pensada para un unico turno de usuario en modo greedy.
- Traduccion de parrafos largos y documentos (se evaluaron parrafos FLORES de 20 frases y articulos de Wikipedia).
- Manejo de contenido tecnico y de codigo: se calibro y se evaluo con documentos Python, TypeScript, bash, SQL, JSON, HTML, markdown, YAML, CSV, regex, LaTeX y Go.
- Contexto de hasta 32.768 tokens y servicio de alto rendimiento con `vllm serve`.
- Soporte multimodal heredado del modelo base (pipeline image-text-to-text con torre de vision y torre de audio, no cuantizadas), aunque la evaluacion publicada solo cubre texto.
- No consta soporte verificado de tool calling, function calling ni flujos de agentes multi-paso en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica en→bn y bn→en: el checkpoint se calibro con documentos de codigo y markdown, y el contexto de 32.768 tokens permite traducir ficheros completos sin trocear en exceso.
- Localizacion de interfaces y cadenas de producto hacia hindi, tamil, telugu, marati, guyarati, urdu y asames: con vLLM y `--max-num-seqs 1024` se pueden lanzar lotes grandes de cadenas cortas en paralelo.
- Servicio de traduccion de contenidos periodisticos o enciclopedicos: la evaluacion cubre parrafos de 20 frases y articulos de Wikipedia, con un ratio mediano de longitud de 0,99 en en→bn y una proporcion de escritura bengali de 0,998.
- Traduccion inversa bn→en para curación de datos de entrenamiento: el round-trip chrF de 72,90 indica que el modelo es util para filtrar y normalizar corpus en bengali.
- Atencion al cliente multilingue en sector bancario o telecomunicaciones: el modelo admite conversaciones de un turno con plantilla de chat y latencia p50 medida de 3,11 s con 512 peticiones concurrentes sobre RTX PRO 6000.
- Despliegue en entornos con memoria de GPU limitada: al ocupar unos 10,0 GB en pesos, cabe en GPUs de 24 GB junto al KV cache, lo que facilita replicas densas en hardware de gama media.
- Traduccion de codigo y fragmentos de SQL, JSON o YAML: el corpus de calibracion incluyo 14 documentos tecnicos para reducir el riesgo de corromper tokens de codigo.
- Evaluacion de tecnicas de cuantizacion en produccion: el checkpoint y el harness `agni` permiten comparar NVFP4 frente a bf16 y FP8 W8A8 con el mismo conjunto retenido.

## Benchmarks y rendimiento

Evaluacion retenida de 152 prompts (60 FLORES en→bn, 40 FLORES bn→en, 15 FLORES en→hi, 15 documentos, 6 de codigo/markdown y 16 de TinyStories), decodificacion greedy con parada en `<turn|>`, metrica chrF frente a referencia:

| Build | chrF | Round-trip chrF | en→bn chrF | bn→en chrF | en→hi chrF | Truncados |
|---|---:|---:|---:|---:|---:|---:|
| bf16 | 60,28 | 73,20 | 55,66 | 64,43 | 67,70 | 3 |
| FP8 W8A8 | 60,60 | 73,89 | 56,26 | 65,41 | 65,07 | 2 |
| NVFP4 (este checkpoint) | 60,43 | 72,90 | 56,92 | 64,28 | 64,15 | 1 |
| NVFP4 con calibracion antigua de 16 × TinyStories | 58,60 | 71,72 | 53,60 | 64,26 | 63,48 | 1 |

Comparativa en subconjunto de frases en→bn con bootstrap emparejado: +3,30 chrF frente a la calibracion antigua (IC 95 % 1,63–5,35); +1,27 frente a bf16 (IC −0,17–2,90, dentro del ruido); bn→en frente a bf16 −0,16 (IC −1,66–1,39).

Rendimiento con 256 filas de TinyStories, 512 peticiones concurrentes, `max-num-seqs 1024` y `max-num-batched-tokens 16384` en RTX PRO 6000:

| Build | Filas/s | Tokens generados/s | Latencia p50 |
|---|---:|---:|---:|
| bf16 | 24,6 | 5.473 | 4,69 s |
| FP8 W8A8 | 27,8 | 6.286 | 3,68 s |
| NVFP4 (este checkpoint) | 32,8 | 7.355 | 3,11 s |

## Requisitos de hardware

- Checkpoint de unos 10,0 GB en disco y en memoria de pesos, frente a ~15,9 GB en bfloat16; el KV cache no esta cuantizado.
- Validado en RTX PRO 6000 Blackwell (sm_120, 96 GB) con 512 peticiones concurrentes y `--gpu-memory-utilization 0.92`.
- Cabe en GPU de consumo con 24 GB (por ejemplo RTX 4090 o RTX 3090) siempre que se reduzca `--max-model-len` y `--max-num-seqs` para dejar espacio al KV cache; los valores del benchmark (32.768 tokens de contexto, 1.024 secuencias) requieren bastante mas memoria que el peso del modelo.
- Requiere hardware Blackwell o soporte de kernels NVFP4 en vLLM; no es un formato portable a llama.cpp, Ollama ni TGI en la informacion disponible.
- Despliegue validado con vLLM 0.36.0, transformers 5.27.1 y nvidia-modelopt 0.49.0, usando obligatoriamente `--quantization modelopt_fp4` y `--dtype bfloat16`.
- Comando de servicio: `vllm serve SurjoLabs/indic-translate-NVFP4 --served-model-name c3po-mt --dtype bfloat16 --quantization modelopt_fp4 --max-model-len 32768 --max-num-seqs 1024 --max-num-batched-tokens 16384 --async-scheduling --gpu-memory-utilization 0.92 --trust-remote-code --host 127.0.0.1 --port 8010`.
- Latencia medida: p50 de 3,11 s con 512 peticiones concurrentes sobre 256 filas de TinyStories; throughput de 32,8 filas/s y 7.355 tokens generados/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF (evaluacion propia) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| SurjoLabs/indic-translate-NVFP4 | 7,94 mil millones (NVFP4 W4A4) | 32.768 | 60,43 (round-trip 72,90) | Bodhan AI Open Model License | Hugging Face, requiere vLLM con modelopt_fp4 |
| bodhan-ai/indic-translate (bf16) | 7,94 mil millones | 32.768 | 60,28 (round-trip 73,20) | Bodhan AI Open Model License | Hugging Face |
| bodhan-ai/indic-translate en FP8 W8A8 | 7,94 mil millones | 32.768 | 60,60 (round-trip 73,89) | Bodhan AI Open Model License | No disponible como publicacion independiente en la informacion disponible |
| NVFP4 con calibracion de 16 muestras de TinyStories | 7,94 mil millones | 32.768 | 58,60 (round-trip 71,72) | No disponible | No disponible |

No se dispone de datos publicados frente a otros sistemas de traduccion indic (como NLLB, IndicTrans2 o modelos generales cerrados) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se limita a 152 prompts retenidos; los subconjuntos de idiomas distintos de bn y hi son muy pequenos, por lo que no hay garantia de calidad para asames, tamil, telugu, marati, guyarati y urdu.
- La cuantizacion usa una escala de activacion maxima estatica por tensor; textos fuera de la distribucion de calibracion (por ejemplo, dominios muy distintos de Wikipedia, FLORES, TinyStories y el codigo incluido) pueden sufrir mayor degradacion.
- El checkpoint exige `--quantization modelopt_fp4` y `--trust-remote-code` en vLLM; no hay ruta de despliegue en llama.cpp, Ollama ni TGI documentada.
- El modelo base requiere un contrato de prompt muy concreto (un unico turno de usuario, idioma destino explicito, greedy y parada en `<turn|>`); salirse de el puede produzir respuestas en el idioma incorrecto o truncadas.
- Se observa truncamiento en 1 de 152 prompts; conviene vigilar la longitud maxima de salida en produccion.
- El round-trip chrF baja ligeramente frente a bf16 (72,90 frente a 73,20) y el chrF en bn→en y en→hi cae 0,15 y 3,55 puntos respectivamente, dentro de las variaciones reportadas pero relevantes en tareas sensibles.
- La licencia es Bodhan AI Open Model License: es necesario revisar sus restricciones de uso comercial antes de desplegar.
- El modelo hereda los sesgos del corpus de entrenamiento del modelo base, no documentados en la ficha.
- El modelo conserva torres de vision y audio en bfloat16, pero no se han publicado evaluaciones multimodales para este checkpoint.
- Número de descargas y likes cero en el momento de la ficha: no hay evidencia de adopcion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/SurjoLabs/indic-translate-NVFP4
- Modelo base: https://huggingface.co/bodhan-ai/indic-translate
- Harness de cuantizacion y evaluacion en Hugging Face: https://huggingface.co/SurjoLabs/agni
- Repositorio de codigo citado en la model card: `spit-fires/agni` (`agni/src/agni/translate/quant.py`, `agni/src/agni/translate/eval_quant.py`, `agni/docs/translation.md`); no se proporciona URL directa en la informacion disponible.
