# SergiioB/LFM3-1.7B-KroQ-v1-2.0bpw-zipf

## Resumen

LFM3-1.7B-KroQ-v1-2.0bpw-zipf es una cuantización de 2,0 bits por peso del modelo LiquidAI/LFM3-1.7B, publicada en Hugging Face por el usuario SergiioB el 28 de diciembre de 2026. Se trata de un checkpoint derivado del modelo base de LiquidAI, con arquitectura híbrida ShortConv más atención deslizante y completa, 24 capas, vocabulario de 128 000 tokens con embeddings y LM head atados, y que conserva los 445 983 432 parámetros declarados en los metadatos del Hub. El modelo forma parte de la familia KroQ v1.0 (Kronecker-Fisher Quantization), una técnica de cuantización con ajuste de Fisher por bloques de Kronecker que el autor aplica mediante sus herramientas propias.

La característica diferencial de este tier es la redistribución de bytes: los embeddings atados se comprimen a 131,4 MB con el esquema KRZ1 Zipf-MCKP (asignando 3,5, 4,0 y 6,0 bpw según la frecuencia de cada fila) y los ~392,9 MB ahorrados se reinvierten en las 153 proyecciones lineales, que pasan de 2,0 a 4,14509 bpw efectivos. El resultado es un archivo de 892 022 522 bytes (850,70 MiB), 2,72 MB más pequeño que el tier lineal de 2,0 bpw con embeddings en BF16 (894,75 MB), con una KL macro de 20,68 mnat frente a 391,30 mnat del baseline EXL3-KFC de 2,0 bpw.

Es relevante ahora porque demuestra que la cuantización sub-2-bit puede preservar la calidad del modelo original redistribuyendo presupuesto de bits en lugar de escalar uniformemente, aunque con dos restricciones fuertes: el formato en disco solo lo carga xe-serve, la implementación de referencia en Rust, y el runtime requiere GPUs Intel Arc Battlemage (Xe2). A fecha de la ficha, el repositorio registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: ShortConv + atención deslizante/atención completa; 24 capas; 128 000 entradas de vocabulario con embeddings y LM head atados |
| Parametros totales | 445 983 432 (metadatos del Hub); el nombre del modelo indica 1,7 B |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | Hasta 32 768 tokens con `--max-seq` en el ejemplo de `xe-serve`; el modelo base declara 128K |
| Tipos de cuantizacion | KroQ v1.0: KRQ1 (lineal, `wire_ver_u32 = 1`) y KRZ1 (embeddings/LM head atados con Zipf-MCKP). Lineal efectivo: 4,14509 bpw en 153 proyecciones; atados: 3,5 / 4,0 / 6,0 bpw según frecuencia; pesos cuantizados en disco, norma y convoluciones en BF16; modo de evaluación A16 weight-only |
| Idiomas soportados | No disponible |
| Licencia | `other`: modelo base bajo LFM Open License v1.0 de LiquidAI; formato KroQ y herramientas bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 892 022 522 B) con flujos KRQ1/KRZ1; requiere `library_name: xe-serve`, `custom_code` y `xe-serve >= v0.20.0` |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM3-1.7B, es el que aporta la arquitectura: un transformer híbrido que combina convolución ShortConv con capas de atención completa y deslizante sobre 24 capas, vocabulario de 128 000 tokens y embeddings y LM head atados. El checkpoint de SergiioB no modifica esa arquitectura; únicamente recuantiza los pesos. En concreto, las 153 proyecciones lineales se comprimen con KRQ1 y las matrices atadas `embed_tokens`/`lm_head` con KRZ1, un esquema Zipf-MCKP que asignaría a las filas más frecuentes 6,0 bpw (8 192 filas), 4,0 bpw (87 040 filas) y 3,5 bpw (32 768 filas), con lo que la tabla completa ocupa 131 416 326 B y 4,0105 bpw efectivos.

El desglose exacto de bytes es: 759 726 612 B en tensores lineales KRQ1, 131 416 326 B en tensores atados KRZ1, 775 680 B en normas y convoluciones BF16, 0 B de paso directo BF16 y 103 904 B de cabecera JSON de safetensors, todo verificado con `0-ULP` y reconstrucción completa de `W_q` en disco. El histograma de 153 capas lineales por escalones de 1/8 bpw muestra una distribución heterogénea: 25 capas a 3,625 bpw, 39 capas a 5,125 bpw y el resto repartidas entre 3,750 y 5,000 bpw. La refinación de signo del factor de palanca (Lever F) se aplicó a las 153 capas, pero no se conservó el "forward-KL healing" (se mantiene el valor de 20,68 mnat previo, con el mejor paso igual a 0). No se ha publicado información sobre datos de entrenamiento, composición del dataset, número de tokens, RLHF/DPO ni sobre el proceso de destilado o cuantización posterior del autor. El runtime aplica transcodificación de pesos "zero-SLM" `0x3600`, redondeo de sesgo FP32 `A8` (`0x4B400000`, `use_div = true`) y detección automática de formato.

## Capacidades

- Generación de texto y modo conversacional: la etiqueta del pipeline es `text-generation` con modalidad `conversational`, si bien la model card no detalla capacidades concretas del modelo base.
- Razonamiento, código y matemáticas: la evaluación "sealed6" incluye dominios de código, matemáticas/STEM, JSON estructurado y chat/instruct, lo que indica que el modelo base está entrenado para esas áreas; no se aportan ejemplos de entrada/salida.
- Capacidades multilingües: existe un dominio multilingüe en la evaluación de KL, pero la lista de idiomas del modelo no está disponible.
- Tool calling y function calling: no disponible (no se menciona en la model card ni en los metadatos).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidad especial de "modo de pensamiento": no disponible.
- Visión y audio: no disponible; el pipeline es únicamente de texto.
- Ejecución: el checkpoint solo se sirve con `xe-serve >= v0.20.0` sobre Intel Arc Battlemage con cuantización KV en BF16 y hasta 32 768 tokens.

## Casos de uso

- Inferencia local en estaciones Arc: desplegar el modelo con `xe-serve serve --kv-quant bf16 --max-seq 32768 --port 8000` en una Arc Pro B70 de 32 GB o en una Arc Battlemage de 12 GB, aprovechando que el checkpoint completo cabe en memoria con un margen muy amplio (892 MB de pesos).
- API compatible con OpenAI para herramientas internas: `xe-serve` expone un servidor HTTP OpenAI-compatible; podría usarse como backend de un servicio de chat o de autocompletado en una red aislada, sin salir del hardware Intel disponible.
- Clasificación y cálculo de perplejidad de utilidad para evaluar modelos cuantizados: el checkpoint sirve de referencia para validar experimentos de cuantización, ya que el autor publica la metodología de KL de vocabulario completo frente a logits BF16 exactos.
- Evaluación de cuantización en investigación: comparar tasas de bits lineales y de embeddings con el modelo base usando la herramienta `python3 tools/xe_check_hf_quant.py` y su verificación `0-ULP`.
- Prototipado educativo o de pruebas de arquitectura híbrida ShortConv+atención: al ser una conversión del LFM3-1.7B, permite reproducir y comparar el comportamiento de la arquitectura híbrida en un entorno de laboratorio.
- Generación de texto de propósito general en entornos de baja memoria: con tan solo 892 MB de pesos, encaja en buena parte de los equipos y tarjetas Intel Arc actuales para generación de texto y chat conversacional, siempre que la licencia y el hardware lo permitan.

## Benchmarks y rendimiento

La model card proporciona exclusivamente evaluaciones de divergencia KL en el conjunto held-out "sealed6" (49 104 tokens puntuados, ventanas de 2 048 tokens, `pos >= 1`, KL de vocabulario completo en FP64 frente a logits BF16 exactos, modo A16 weight-only; menor es mejor). No hay datos de MMLU, HumanEval, GSM8K ni similar.

| Modelo / metodo | BPW lineal ef. | KL macro media (mnat) | Delta frente a EXL3-KFC | Dominios ganados |
|---|---:|---:|---:|---:|
| **KroQ v1.0 (este checkpoint)** | **4,14509** | **20,68** | **-370,62 (-94,7 %)** | **6 / 6** |
| EXL3-KFC @ 2,0 bpw (referencia) | 2,01469 | 391,30 | — | 0 / 6 |
| EXL3-KFC @ 4,0 bpw (contexto de precisión lineal) | 4,01813 | 26,75 | — | — |

| Dominio | KroQ v1.0 (mnat) | EXL3-KFC @ 2,0 (mnat) | Delta (mnat) | Relativo |
|---|---:|---:|---:|---:|
| Wiki | 25,88 | 416,84 | -390,96 | -93,8 % |
| Code | 17,14 | 331,59 | -314,45 | -94,8 % |
| Math / STEM | 12,92 | 252,83 | -239,90 | -94,9 % |
| Structured JSON | 15,86 | 289,24 | -273,38 | -94,5 % |
| Multilingual | 35,40 | 713,33 | -677,93 | -95,0 % |
| Chat / Instruct | 16,88 | 343,97 | -327,09 | -95,1 % |

Además se cita una medición en hardware real de 1× Intel Arc Pro B70 (`bmg_g31`, 32 GB GDDR6, 608 GB/s de ancho de banda de pines) con `xe-serve 0.19.0` (commit `ba77bdb304d7`, `--kv-quant bf16`, `--max-seq 8192`, `--no-prefix-cache`) y muestreo `T=1.0, top_p=0.95, top_k=20`. Las cifras concretas de generación no están disponibles en el extracto proporcionado: la model card se corta antes de la tabla de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 892 022 522 B (850,70 MiB). El ejemplo de comprobación de la model card valida un perfil de `--vram-gb 12 --ram-gb 16`. La caché KV va en BF16 según la model card. El modelo base declara 128K de contexto; el ejemplo de servicio usa `--max-seq 32768`, pero con 12 GB de VRAM el margen es limitado para secuencias muy largas.
- GPU recomendadas: Intel Arc Battlemage (Xe2), identificadas como `bmg_g31` / `bmg_g21`; la medición de referencia usa 1× Intel Arc Pro B70 (`bmg_g31`, 32 GB GDDR6, 608 GB/s).
- Cabe en GPU de consumidor: sí, en las Arc Battlemage de gama media que cuenten con 12 GB o más, según el perfil de comprobación del autor; no está soportado en GPUs NVIDIA o AMD a través de los cargadores estándar.
- Opciones de despliegue: `xe-serve >= v0.20.0` (servidor HTTP compatible con OpenAI), con `--kv-quant bf16`, `--max-seq 32768` y `--no-prefix-cache` en la configuración medida. `transformers` / `llama.cpp` no cargan los flujos KRQ1/KRZ1 de forma nativa, y la detección de formato es automática, sin flags de cuantización.
- Latencia y throughput estimados: medidos según la model card en Arc Pro B70, pero las cifras concretas no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-KroQ-v1-2.0bpw-zipf | 445,98 M (metadatos; nombre 1,7 B) | Hasta 32 768 tokens en `xe-serve` (base: 128K) | KL macro 20,68 mnat; 6/6 dominios frente a EXL3-KFC @ 2,0 bpw | `other` (base LFM Open License v1.0; formato Apache-2.0) | Hugging Face, solo runtime `xe-serve` >= v0.20.0 en Arc Battlemage |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | 128K | No disponible | LFM Open License v1.0 | Hugging Face, cargadores estándar |
| EXL3-KFC @ 2,0 bpw | No disponible | No disponible | KL macro 391,30 mnat | No disponible | No disponible (solo como referencia de la model card) |
| EXL3-KFC @ 4,0 bpw | No disponible | No disponible | KL macro 26,75 mnat; archivo de 1,26 GB con embeddings BF16 | No disponible | No disponible (solo como referencia de la model card) |

## Limitaciones y advertencias

- Dependencia de runtime: el checkpoint solo lo carga `xe-serve`, librería con código personalizado; no funciona con `transformers`, `llama.cpp`, vLLM, TGI ni Ollama. El formato KRQ1/KRZ1 no es estándar.
- Dependencia de hardware: requiere GPU Intel Arc Battlemage (Xe2) con `bmg_g31` o `bmg_g21`; queda excluido en GPUs NVIDIA, AMD o en Intel Arc Alchemist.
- Riesgo de alucinación: no se ha publicado ninguna evaluación de calidad generativa (MMLU, HumanEval, GSM8K, etc.) que cuantifique el comportamiento real; las métricas son solo de KL frente a logits BF16, y el modelo base tiene 1,7 B de parámetros, por lo que las respuestas largas o factuales son propensas a errores.
- Sesgos: no hay información sobre composición del entrenamiento ni evaluaciones de sesgo; el vocabulario multilingüe y los dominios multilingües muestran la mayor KL residual (35,40 mnat), lo que sugiere una degradación relativa mayor fuera del inglés.
- Licencia: `other`, con el modelo base bajo LFM Open License v1.0 de LiquidAI; hay que consultar y respetar las condiciones de esa licencia (no aquí disponibles en detalle) antes de cualquier uso comercial. El formato y las herramientas están bajo Apache-2.0.
- Vocabulario de 128 000 entradas: aunque la cuantización Zipf-MCKP reduce el tamaño a 131,4 MB, las filas menos frecuentes quedan a 3,5 bpw; los tokens raros y los idiomas con baja frecuencia pueden mostrar mayor degradación.
- Evaluación interna: la evaluación "sealed6" usa un conjunto propio del autor del formato KroQ; no constan resultados independientes que reproduzcan la KL de 20,68 mnat.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha, lo que implica que el checkpoint no ha sido validado por terceros.
- No se ha conservado el "forward-KL healing", por lo que se mantiene la KL previa a ese ajuste (paso 0); no es un checkpoint con mejor calidad publicada.
- No hay información sobre el número de idiomas soportados, la calidad conversacional real ni el consumo de memoria para contexto de 32 768 tokens con `--kv-quant bf16`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/LFM3-1.7B-KroQ-v1-2.0bpw-zipf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Formato KroQ (repositorio): https://github.com/SergiioB/kroq
- Runtime xe-serve, versión 0.20.0: https://github.com/SergiioB/xe-serve/releases/tag/v0.20.0
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
