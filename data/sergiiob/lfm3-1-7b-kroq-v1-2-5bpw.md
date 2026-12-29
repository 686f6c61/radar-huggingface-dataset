# SergiioB/LFM3-1.7B-KroQ-v1-2.5bpw

## Resumen

LFM3-1.7B-KroQ-v1-2.5bpw es un checkpoint cuantizado del modelo LiquidAI/LFM3-1.7B, publicado por el usuario SergiioB bajo el formato propietario KroQ v1.0 (Kronecker-Fisher Quantization). Se trata de una cuantizacion de precision sub-3 bits (objetivo lineal de 2,5 bpw, efectivo de 2,51729 bpw sobre 153 proyecciones) que reduce el modelo base a poco menos de 1 GB en disco (`model.safetensors` de 986.544.644 bytes, es decir, 0,987 GB) manteniendo las embeddings y la LM head atadas en BF16.

El modelo deriva del LFM3-1.7B de LiquidAI, una arquitectura hibrida que combina ShortConv con atencion completa y deslizante (24 capas, vocabulario de 128.000 tokens, embeddings atadas). La relevancia de este checkpoint es su reduccion extrema de huella para despliegue en GPUs Intel Arc Battlemage (arquitectura Xe2, bmg_g31 / bmg_g21), donde el autor reporta que supera al formato EXL3-KFC a 2,5 bpw en los 6 dominios evaluados del conjunto `sealed6` (155,90 mnat frente a 208,41 mnat).

No obstante, el checkpoint depende de un runtime especifico (`xe-serve >= v0.20.0`) y no es cargable con `transformers` ni `llama.cpp`. Sus metadatos en el Hub indican 493.218.885 parametros de pesos, 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida ShortConv + atencion completa y deslizante (24 capas), modelo base LiquidAI/LFM3-1.7B |
| Parametros totales | 493.218.885 (metadatos del Hub); el modelo base se denomina LFM3-1.7B |
| Parametros activos | No es MoE (no disponible como dato de arquitectura densa) |
| Longitud de contexto | Hasta 32.768 tokens segun el comando de ejemplo de `xe-serve` (`--max-seq 32768`); los benchmarks se midieron con `--max-seq 8192` |
| Tipos de cuantizacion | KroQ v1.0 / KRQ1, precision lineal efectiva 2,51729 bpw (rango de escalones de 1/8 bpw entre 2,000 y 3,500 sobre 153 proyecciones); embeddings y LM head en BF16 atadas; normas y convoluciones en BF16 |
| Idiomas soportados | No disponible en los metadatos del Hub; la model card reporta evaluacion en dominio multilingue dentro del conjunto `sealed6` sin enumerar idiomas |
| Licencia | Otra: modelo base bajo LFM Open License v1.0 de LiquidAI; formato y herramientas KroQ bajo Apache-2.0 |
| Formato de pesos | safetensors con flujo KRQ1 / KRZ1 (`wire_ver_u32 = 1`), libreria `xe-serve` (`custom_code`) |
| Tamano del repositorio | 1,0 GB (safetensors: 986.544.644 bytes / 940,84 MiB) |
| Cuantizador | SergiioB |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza post-entrenamiento el modelo base LiquidAI/LFM3-1.7B. La arquitectura del base es hibrida, con 24 capas que combinan ShortConv y atencion (completa y deslizante), vocabulario de 128.000 entradas y embeddings atadas (`embed_tokens`/`lm_head`). El autor no detalla el dataset ni el proceso de entrenamiento original del modelo base; esa informacion corresponde a la model card de LiquidAI.

El proceso de cuantizacion usa KroQ v1.0 (Kronecker-Fisher Quantization) con asignacion Bresenham MCKP a escalones de 1/8 bpw sobre 153 proyecciones lineales, Fisher de Kronecker bilateral con shrinkage OAS adaptativo y `sv_p_cap = 0.50`. Se aplico refinamiento de signo (lever F) en 39 de las 153 capas lineales y un proceso de healing por forward-KL que redujo la divergencia de 171,44 a 155,90 mnat sin anadir bytes en disco (pliegue a `+0 B`, mejor paso 30). Las embeddings atadas, la LM head, las normas y las convoluciones se mantienen en BF16; los tensores lineales cuantizados ocupan 461.378.068 bytes y los tensores ligados a Zipf (`KRZ1`) 0 bytes. La distribucion de escalones entre las 153 proyecciones es: 25 capas a 2,000 bpw, 16 a 2,125, 7 a 2,250, 10 a 2,375, 12 a 2,500, 6 a 2,625, 6 a 2,750, 8 a 2,875, 8 a 3,000, 9 a 3,125, 4 a 3,250, 3 a 3,375 y 39 a 3,500 bpw.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion en dominios evaluados: wiki, codigo, matematicas/STEM, JSON estructurado, multilingue y chat/instruct (segun el conjunto `sealed6` del autor).
- Capacidad multilingue detectada en evaluacion de KL, aunque los idiomas concretos no estan enumerados.
- Salida en formato estructurado JSON (dominio evaluado con mejora del 20,2 % frente a la linea base EXL3-KFC).
- Modo de cuantizacion compatible con `xe-serve` con deteccion automatica de formato y transcodificacion de pesos `0x3600` sin SLM (`slm_bytes = 0`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en GPU Intel Arc Battlemage (Xe2, bmg_g31 / bmg_g21): el checkpoint esta disenado exclusivamente para el runtime `xe-serve >= v0.20.0` y aprovecha la transcodificacion zero-SLM de pesos. Con 1.372,2 MiB de VRAM pico en Arc Pro B70, permite cargar el modelo en tarjetas de 12 a 16 GB junto con otros servicios.
- Servidor de generacion compatible con API OpenAI: el comando `xe-serve serve --model ... --kv-quant bf16 --max-seq 32768 --port 8000` expone un endpoint HTTP compatible con OpenAI, apto para integrarse en aplicaciones de chat o pipelines internos.
- Generacion de codigo para autocompletado o asistencia en IDE en entornos con memoria restringida: el dominio Code obtiene 126,21 mnat de KL frente a 175,02 del rival EXL3, y el modelo cabe en 1 GB de disco, lo que simplifica el empaquetado en imagenes de contenedor.
- Procesamiento de documentos administrativos o tecnicos con salida JSON: la evaluacion en Structured JSON (123,57 mnat, -20,2 %) respalda su uso en extraccion estructurada cuando el runtime `xe-serve` esta disponible.
- Razonamiento matematico o explicaciones STEM en aplicaciones educativas con despliegue on-premise: el dominio Math/STEM obtiene 105,04 mnat, la menor KL entre los dominios evaluados.
- Evaluacion rapida de cuantizacion o experimentacion con formatos Kronecker-Fisher: el checkpoint sirve como referencia reproducible (verificacion de ida y vuelta bit-exacta de 0 ULP) para investigadores que validan metodos de cuantizacion sub-3 bits.
- Chat conversacional multi-turno con ventana de hasta 32.768 tokens en entornos de baja memoria: la combinacion de contexto configurable y huella de 1.372,2 MiB de VRAM permite mantener historiales largos sin exceder tarjetas consumer de gama media-alta.

## Benchmarks y rendimiento

Calidad en conjunto privado `sealed6` (49.104 tokens puntuados, ventanas de 2.048 tokens, KL forward en FP64 contra logits BF16, modo A16; menor es mejor):

| Modelo / metodo | BPW lineal efectivo | KL macro (mnat) | Delta vs EXL3-KFC | Dominios ganados |
|---|---:|---:|---:|---:|
| KroQ v1.0 (este checkpoint) | 2,51729 | 155,90 | -52,50 (-25,2 %) | 6/6 |
| EXL3-KFC @ 2,5 bpw (linea base post-healing) | 2,51555 | 208,41 | — | 0/6 |

Desglose por dominio (mnat, menor es mejor):

| Dominio | KroQ v1.0 | EXL3-KFC @ 2,5 | Delta | Relativo |
|---|---:|---:|---:|---:|
| Wiki | 189,07 | 231,56 | -42,49 | -18,3 % |
| Code | 126,21 | 175,02 | -48,81 | -27,9 % |
| Math / STEM | 105,04 | 130,54 | -25,50 | -19,5 % |
| Structured JSON | 123,57 | 154,85 | -31,28 | -20,2 % |
| Multilingue | 259,67 | 379,35 | -119,68 | -31,5 % |
| Chat / Instruct | 131,87 | 179,13 | -47,26 | -26,4 % |

Aceleracion medida en 1x Intel Arc Pro B70 (bmg_g31, 32 GB GDDR6, 608 GB/s; `xe-serve 0.19.0`, commit ba77bdb304d7, `--kv-quant bf16`, `--max-seq 8192`, `--no-prefix-cache`; medianas de 3 ejecuciones con muestreo no greedy T=1,0, top_p=0,95, top_k=20):

| Checkpoint | Pesos (GB) | pp512 (tok/s) | pp2048 (tok/s) | tg128 @ 512 (tok/s) | BW efectivo (GB/s) | VRAM pico (MiB) | RSS pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LFM3-1.7B-KroQ-v1-2.5bpw | 0,986 | 18.663,4 | 25.365,2 | 245,98 | 242,6 | 1.372,2 | 0,42 |
| LFM3-1.7B BF16 de referencia | 3,458 | 16.308,1 | 21.748,3 | 137,84 | 476,6 | 3.665,9 | 1,78 |

Pruebas de determinismo a T=0 greedy (separadas de las mediciones de rendimiento): paridad entre ejecuciones repetidas PASS (ndiff = 0/64) y comprobacion de coherencia PASS (`status = ok`). No se reportan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- GPU requerida: Intel Arc Battlemage (`Xe2`, bmg_g31 / bmg_g21). El autor exige `xe-serve >= v0.20.0`; no hay soporte para `transformers` ni `llama.cpp` sobre el formato KRQ1/KRZ1.
- VRAM estimada: 1.372,2 MiB en pico con `--max-seq 8192` y KV en BF16 sobre Arc Pro B70; el comando de ejemplo admite `--max-seq 32768`, lo que incrementaria el uso de KV.
- GPU recomendadas y compatibilidad consumer: Intel Arc Pro B70 (32 GB) es la plataforma medida. El autor sugiere `--vram-gb 12 --ram-gb 16` para la verificacion de metadatos, lo que indica que el checkpoint cabe en tarjetas Intel Arc Battlemage de 12 GB o superiores.
- Opciones de despliegue: `xe-serve` (unico runtime documentado) exponiendo API HTTP compatible con OpenAI; verificacion previa con `tools/xe_check_hf_quant.py`.
- Latencia y throughput estimados: 18.663,4 tok/s en `pp512`, 25.365,2 tok/s en `pp2048` y 245,98 tok/s en `tg128 @ 512` en Arc Pro B70.
- Host: 0,42 GiB de RSS pico; el modelo ocupa 0,986 GB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-KroQ-v1-2.5bpw (este) | 493.218.885 en metadatos | hasta 32.768 tokens | KL macro de 155,90 mnat en `sealed6`; 245,98 tok/s en tg128 sobre Arc Pro B70 | Modelo base LFM Open License v1.0; formato KroQ Apache-2.0 | Hugging Face, requiere `xe-serve` y GPU Intel Arc Battlemage |
| LFM3-1.7B BF16 (base) | LFM3-1.7B | no disponible en esta ficha | 137,84 tok/s en tg128 sobre Arc Pro B70; 3,458 GB en disco | LFM Open License v1.0 | Hugging Face (LiquidAI/LFM3-1.7B) |
| EXL3-KFC @ 2,5 bpw | no disponible | no disponible | 208,41 mnat en `sealed6` (peor que este checkpoint) | no disponible | no disponible |
| Otros modelos de ~1,7B en 2,5 bpw | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad estrictamente limitada: solo funciona con `xe-serve >= v0.20.0` en GPUs Intel Arc Battlemage (Xe2, bmg_g31 / bmg_g21); los cargadores estandar `transformers` y `llama.cpp` no leen los flujos KRQ1/KRZ1.
- Requiere `--kv-quant bf16` en `xe-serve` para LFM3-1.7B, segun la model card.
- Los benchmarks de calidad son de divergencia KL sobre un conjunto privado `sealed6` (49.104 tokens puntuados), no evaluaciones estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de usuario final; la mejora frente a EXL3-KFC procede del propio autor y no es verificable de forma independiente en la informacion disponible.
- El checkpoint se creo el 28 de diciembre de 2026 y tiene 0 descargas y 0 likes en el Hub; no hay comunidad ni mantenimiento demostrado.
- Licencia del modelo base: LFM Open License v1.0, con restricciones propias de LiquidAI; debe revisarse antes de uso comercial. El formato KroQ es Apache-2.0, pero no se detallan terminos adicionales del checkpoint.
- Los idiomas concretos soportados no estan documentados; se desconoce el comportamiento fuera del conjunto evaluado.
- Las cifras de rendimiento se midieron con un runtime concreto (`xe-serve 0.19.0`, commit ba77bdb304d7) y en una sola GPU; no hay datos de latencia ni throughput en otras configuraciones.
- La cuantizacion es agresiva (2,5 bpw efectivos, con 39 proyecciones en 3,5 bpw y 25 en 2,000 bpw); como en toda cuantizacion sub-3 bits, cabe esperar riesgo de degradacion en tareas sensibles a precision no evaluadas.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirselas en produccion.
- Las ruedas de `xe-serve` y el formato KroQ son proyectos del mismo autor que el checkpoint; el riesgo de dependencia de un proyecto unico y poco mantenido debe considerarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SergiioB/LFM3-1.7B-KroQ-v1-2.5bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio KroQ (Kronecker-Fisher Quantization): https://github.com/SergiioB/kroq
- Runtime xe-serve, version v0.20.0: https://github.com/SergiioB/xe-serve/releases/tag/v0.20.0
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
