# SergiioB/LFM3-1.7B-KroQ-v1-4.0bpw

## Resumen

LFM3-1.7B-KroQ-v1-4.0bpw es una cuantizacion de 4 bits por peso (4.0 bpw) del modelo LiquidAI/LFM3-1.7B, publicada por SergiioB el 28 de diciembre de 2026. Utiliza el formato propietario KroQ v1.0 (Kronecker-Fisher Quantization), un esquema de cuantizacion lineal de solo-pesos disenado para reducir el error de reconstruccion ponderado por la importancia de Fisher, con asignacion de bits por capa mediante un problema de mochila multiple (MCKP) con redondeo Bresenham a saltos de 1/8 bpw.

El modelo base es un transformador hibrido de LiquidAI con capas ShortConv combinadas con atencion completa y deslizante, 24 capas, vocabulario de 128.000 tokens y embeddings ligados. El checkpoint ocupa 1,262 GB en disco (1203,48 MiB), un 63,5 % menos que la referencia BF16 (3,458 GB). Su relevancia actual es doble: demuestra que la cuantizacion a 4 bpw puede igualar o mejorar la calidad de cuantizaciones state-of-the-art como EXL3-KFC en los seis dominios evaluados, y aporta un runtime especifico (xe-serve) orientado a GPUs Intel Arc.

Este es el tier "de alta calidad" por defecto para el modelo LFM3-1.7B dentro del ecosistema KroQ, con un KL medio macro de 21,04 mnat frente a los 26,75 mnat de la linea base EXL3-KFC @ 4.0 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador hibrido ShortConv + atencion completa/deslizante, 24 capas, embeddings ligados |
| Parametros totales | 630.918.213 (pesos en disco/metadatos Hub); modelo base etiquetado como 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base); el ejemplo de servicio usa `--max-seq 32768`, benchmark con 8192 |
| Tipos de cuantizacion | KroQ v1.0 (`KRQ1` lineal, `KRZ1` Zipf); 4.0 bpw objetivo (efectivo 4.01987 bpw en 153 proyecciones), embeddings y LM head en BF16 |
| Idiomas soportados | no disponible (dominio Multilingual evaluado con KL 33,97 mnat, sin enumeracion de idiomas) |
| Licencia | other (modelo base bajo LFM Open License v1.0; especificacion y tooling KroQ bajo Apache-2.0) |
| Formato de pesos | safetensors (1,261,943,940 bytes; runtime xe-serve >= v0.20.0) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de LiquidAI emplea una arquitectura hibrida que combina capas de convolucion de estado corto (ShortConv) con atencion completa y deslizante en 24 capas, vocabulario de 128.000 tokens y embeddings ligados entre `embed_tokens` y `lm_head`. El checkpoint cuantizado conserva los 524.288.000 bytes de embeddings/LM head en BF16 como passthrough, y cuantiza las 153 proyecciones lineales restantes con KroQ v1.0.

Sobre el proceso de cuantizacion: se usa cuantizacion de Fisher de dos lados con contraccion adaptativa OAS y `sv_p_cap = 0.50`. La asignacion de bits por proyeccion resortе el MCKP de Bresenham con 37 peldaños de 1/8 bpw entre 1.500 y 6.000 bpw (histograma con 39 proyecciones a 5.000 bpw y 25 a 3.500 bpw). Se aplico refinamiento de signo en las 153/153 capas lineales. La cura por KL forward (forward-KL healing) se evaluo en modo A16 pero no se retuvo: se conservo el KL pre-cura de 21,04 mnat con mejor paso 0. El roundtrip es bit-exacto (0-ULP, reconstruccion completa de `W_q`). No se indica numero de tokens de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`, pipeline de text-generation).
- Generacion de codigo, matematicas/STEM y JSON estructurado: el modelo base evalua explicitamente esos dominios en la suite sealed6.
- Capacidad multilingue: existe un dominio Multilingual evaluado con KL de 33,97 mnat, aunque no se enumeran idiomas.
- Contexto largo: hasta 128.000 tokens en el modelo base; 32.768 en el ejemplo de servicio con xe-serve.
- Compatibilidad con API HTTP compatible OpenAI via `xe-serve serve`.
- No se ha declarado soporte de tool calling, agentes, modo pensamiento (etiquetas think), vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de codigo en entornos con hardware Intel Arc: el checkpoint puede desplegarse en Arc Pro B70 con `xe-serve` para asistencia de programacion, con el dominio Code como principal ventaja (16,80 mnat, -28,9 % frente a EXL3-KFC).
- Serving conversacional de baja latencia: con 222,51 tok/s de generacion a ventana 512 y prefill de 18.114 tok/s (pp512), es adecuado para chat interactivo en produccion sobre una sola GPU consumer/pro.
- Extraccion y generacion de JSON estructurado en pipelines de datos: el dominio Structured JSON obtiene 16,07 mnat, con la ventaja relativa mas alta de la tabla de dominios.
- Inferencia multilingue en edge: aunque el domino Multilingual es el de mayor KL absoluto (33,97 mnat), la mejora relativa frente a EXL3-KFC es la maxima (-29,0 %), lo que favorece aplicaciones multilingues sobre hardware limitado.
- Evaluacion comparativa de cuantizaciones en investigacion: el checkpoint incluye verificacion bit-exacta (0-ULP) y metricas KL detalladas por dominio, util para reproducir estudios de cuantizacion.
- Despliegue en memoria reducida: 1.262 GB de pesos y 1.638,4 MiB de VRAM pico permiten servir el modelo en configuraciones con 12 GB de VRAM y 16 GB de RAM (el propio autor incluye una comprobacion `xe_check_hf_quant.py --vram-gb 12 --ram-gb 16`).
- Razonamiento matematico/STEM offline: el dominio Math/STEM evalua 14,28 mnat, el segundo mejor dominio del checkpoint, apropiado para asistencia tecnica local.

## Benchmarks y rendimiento

Calidad (sealed6, KL forward FP64, 49.104 tokens, ventanas de 2.048 tokens, menor es mejor):

| Modelo / metodo | BPW lineal efectivo | KL macro medio (mnat) | Delta vs EXL3-KFC | Dominios ganados |
|---|---:|---:|---:|---:|
| KroQ v1.0 (este checkpoint) | 4,01987 | 21,04 | -5,71 (-21,3 %) | 6/6 |
| EXL3-KFC @ 4.0 bpw | 4,01813 | 26,75 | — | 0/6 |

Desglose por dominio (mnat, menor es mejor):

| Dominio | KroQ v1.0 | EXL3-KFC @ 4.0 | Delta | Relativo |
|---|---:|---:|---:|---:|
| Wiki | 27,99 | 31,06 | -3,07 | -9,9 % |
| Code | 16,80 | 23,64 | -6,84 | -28,9 % |
| Math / STEM | 14,28 | 16,60 | -2,32 | -14,0 % |
| Structured JSON | 16,07 | 21,18 | -5,11 | -24,1 % |
| Multilingual | 33,97 | 47,84 | -13,87 | -29,0 % |
| Chat / Instruct | 17,14 | 20,17 | -3,03 | -15,0 % |

Rendimiento en 1x Intel Arc Pro B70 (32 GB GDDR6, 608 GB/s), `xe-serve 0.19.0`, `--kv-quant bf16`, `--max-seq 8192`, muestreo no greedy (T=1.0, top_p=0.95, top_k=20, mediana de 3 ejecuciones):

| Checkpoint | Pesos (GB) | pp512 (tok/s) | pp2048 (tok/s) | tg128 @ 512 (tok/s) | BW efectivo (GB/s) | VRAM pico (MiB) | RSS host (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| KroQ v1-4.0bpw | 1,262 | 18.114,1 | 25.008,4 | 222,51 | 280,8 | 1.638,4 | 0,32 |
| LFM3-1.7B BF16 | 3,458 | 16.308,1 | 21.748,3 | 137,84 | 476,6 | 3.665,9 | 1,78 |

Verificacion de determinismo en T=0 greedy: paridad entre ejecuciones repeated-run PASS (ndiff = 0/64) y coherencia PASS (status = ok). No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- GPU objetivo obligada: Intel Arc Battlemage (`Xe2`, `bmg_g31` / `bmg_g21`). Los loaders estandar de `transformers` y `llama.cpp` no cargan los flujos `KRQ1`/`KRZ1` nativamente.
- VRAM estimada: 1.638,4 MiB pico medidos con `--max-seq 8192`; el autor propone comprobacion con 12 GB de VRAM y 16 GB de RAM.
- GPU de referencia: 1x Intel Arc Pro B70 (32 GB GDDR6, 608 GB/s).
- Cabe en GPU consumer Intel Arc si el modelo de la generacion (Battlemage) expone `bmg_g31` o `bmg_g21`; no hay datos para GPUs NVIDIA o AMD con este formato.
- Despliegue: exclusivamente `xe-serve >= v0.20.0` (API HTTP compatible OpenAI), con `--kv-quant bf16`. No compatible con vLLM, TGI, Ollama ni llama.cpp en el formato actual.
- Latencia/throughput medidos (Arc Pro B70): 18.114,1 tok/s en pp512, 25.008,4 tok/s en pp2048, 222,51 tok/s en tg128 a contexto 512, 280,8 GB/s de ancho de banda efectivo.
- RSS de host: 0,32 GiB, muy reducido frente a los 1,78 GiB de la referencia BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL mnat, menor mejor) | Licencia | Disponibilidad / runtime |
|---|---:|---:|---:|---|---|
| LFM3-1.7B-KroQ-v1-4.0bpw | 630.918.213 (metadatos) | 128.000 (base) / 32.768 (ejemplo) | 21,04 | other (LFM Open License v1.0 + KroQ Apache-2.0) | Solo xe-serve >= v0.20.0 en Intel Arc Battlemage |
| LFM3-1.7B BF16 (base) | ~1.7B | 128.000 | no disponible como KL, referencia de exactitud | LFM Open License v1.0 | `transformers`, `llama.cpp` y otros |
| EXL3-KFC @ 4.0 bpw | no disponible | no disponible | 26,75 | no disponible | no disponible |
| Otras cuantizaciones 4 bpw (GGUF Q4, AWQ/GPTQ) | no disponible | no disponible | no disponible | no disponible | no disponibles en la informacion |

## Limitaciones y advertencias

- Dependencia total de `xe-serve >= v0.20.0` y de GPU Intel Arc Battlemage (`Xe2`, `bmg_g31`/`bmg_g21`): no es portable a `transformers`, `llama.cpp`, vLLM ni Ollama.
- El autor indica que LFM3-1.7B requiere actualmente `--kv-quant bf16` en `xe-serve`, lo que incrementa el uso de memoria frente a alternativas cuantizadas en KV cache.
- No se aplico forward-KL healing (se conservo el KL pre-cura de 21,04 mnat); existe margen de mejora documentado pero no implementado en este checkpoint.
- La calidad se mide solo con KL forward frente a BF16; no hay metricas de tareas downstream (MMLU, HumanEval, GSM8K) publicadas.
- La licencia es "other": el uso comercial del modelo base esta sujeto a LFM Open License v1.0 de LiquidAI, cuyos terminos concretos no se detallan en la informacion proporcionada.
- El dominio Multilingual tiene el KL absoluto mas alto (33,97 mnat), lo que sugiere degradacion relativa en idiomas frente a ingles; no se enumeran idiomas soportados.
- El repositorio tiene 0 descargas y 0 likes y se creo el 28 de diciembre de 2026: es un checkpoint muy reciente, sin validacion independiente de la comunidad.
- El ejemplo de la model card fija `--max-seq 32768`, inferior al contexto maximo de 128.000 tokens del modelo base; no hay verificacion de calidad con contextos mayores.
- Los benchmarks de rendimiento se midieron con `xe-serve 0.19.0`, mientras que el checkpoint exige `>= v0.20.0`; las cifras podrian variar en la version requerida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/LFM3-1.7B-KroQ-v1-4.0bpw
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio KroQ: https://github.com/SergiioB/kroq
- Release xe-serve v0.20.0: https://github.com/SergiioB/xe-serve/releases/tag/v0.20.0
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
