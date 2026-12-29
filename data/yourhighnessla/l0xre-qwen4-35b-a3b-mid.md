# YourHighnessLA/L0xRE-Qwen4-35B-A3B-Mid

## Resumen

L0xRE-Qwen4-35B-A3B-Mid es una cuantización GGUF de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario YourHighnessLA en Hugging Face. El repositorio no contiene un modelo nuevo, sino artefactos de cuantización optimizados por el autor bajo la etiqueta "L0xRE", con el objetivo de reducir el peso de un MoE de 35B parámetros totales y 3B activos hasta un tamaño manejable en GPUs de consumo sin perder calidad respecto a la referencia BF16 (PPL 7,4095 frente a 7,3120 en WikiText-2 para la variante V4-Mid).

El paquete incluye dos perfiles: V4-Mid, recomendado para L0xRE-NEXT v0.3.1+, con un cuerpo de 12,3888 GiB en GPU y un codec de precisión mixta por experto ("track A 1D ragged per-expert mixed-bitrate MoE", K2.0..K4.0, media 2,861 bpw en gate/up y 2,837 bpw en down), más una cabeza GPTQ Q6_K, embeddings en BF16 descargados a CPU y una tabla n-gram PLE en Q8_0; y una versión heredada "Mid" para versiones anteriores y para el perfil de offload de 12 GB. El autor declara 1M de contexto (etiqueta `1m-context`), soporte multimodal mediante proyector de visión BF16, y decodificación especulativa con un draft model DFlash2 en Q6_K.

Su relevancia práctica está en el grupo de modelos MoE de ~35B totales / ~3B activos con licencia Apache 2.0, donde interesa cuantizar lo suficiente para ejecutar en 16-24 GB VRAM manteniendo throughput alto: el autor reporta 165,7 t/s en generación (tg128) y 457 t/s agregados en servidor con DFlash2 sobre RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen4-35B-A3B); cuantizado con codec "1D ragged per-expert mixed-bitrate MoE" (V4-Mid) |
| Parametros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | A3B: ~3B activos (según nombre del modelo base; recuento no verificado) |
| Longitud de contexto | 1M tokens declarados por el autor (etiqueta `1m-context`); verificado en ejecución hasta 32K en RTX 5090 (14,00 GiB) y 20K en pruebas del perfil heredado |
| Tipos de cuantizacion | V4-Mid: MoE por experto K2.0-K4.0 con PAIR1-W18 a 1/8-bpw, denso/compartido 100% K4, cabeza GPTQ Q6_K, `token_embd` BF16 (en CPU), tabla PLE n-gram Q8_0. Heredado Mid: cuerpo con más bits + tabla PLE n-gram Q5_1. Draft especulativo DFlash2 Q6_K |
| Idiomas soportados | No disponibles en la información proporcionada (el modelo base Qwen4 no detalla idiomas en este repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, 2 archivos por perfil) + `mmproj` BF16 para visión |

Tamaños de los artefactos V4-Mid:

| Archivo | Bytes | Contenido |
|---|---:|---|
| `L0xRE-Qwen4-35B-A3B-V4-Mid-00001-of-00002.gguf` | 14.330.559.520 | Cuerpo + cabeza en GPU, `token_embd.weight` en CPU |
| `L0xRE-Qwen4-35B-A3B-V4-Mid-00002-of-00002.gguf` | 21.760.487.616 | Tabla PLE n-gram Q8_0 |
| `qwen4-dflash2-q6_k.gguf` | 335.232.064 | Draft model especulativo DFlash2 Q6_K |
| `mmproj-Qwen4-35B-A3B-BF16.gguf` | 902.822.144 | Proyector de visión BF16 bajo demanda |

El repositorio completo ocupa 66,7 GB porque aloja ambos perfiles (V4-Mid y Mid heredado) y sus artefactos auxiliares.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con arquitectura MoE de 35B parámetros totales y 3B activos por token, con una ventana de contexto declarada de 1M tokens. Este repositorio no entrena un modelo nuevo: redistribuye los pesos del base en GGUF mediante una cuantización por experto e índices variables. En V4-Mid, cada experto MoE recibe un bitrate distinto entre K2.0 y K4.0, con el cuantizador PAIR1-W18 a 1/8 de bits por peso; las capas densas y compartidas mantienen K4 uniforme; la cabeza de salida usa GPTQ Q6_K; los embeddings de tokens (`token_embd`) se dejan en BF16 y se descargan a memoria de host; y la tabla de modelos de n-gramas PLE se cuantiza a Q8_0 en un segundo shard. La variante heredada Mid usa un esquema uniforme de mayor bitrate en el cuerpo y PLE n-gram en Q5_1.

El autor añade decodificación especulativa con un draft model DFlash2 en Q6_K (335 MB), lo que permite generar varios tokens por paso de verificación del modelo grande; según sus mediciones, en RTX 4090 con `n_max=3` alcanza 341,6 t/s en código y 236,1 t/s en prosa, y con `n_max=7` y `-np 4` llega a 457,0 t/s agregados frente a 22,32 ms por ronda. No se detallan en la información disponible los datos de entrenamiento del base (tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en formato instruct (etiqueta `conversational`).
- Razonamiento y escritura de código; los benchmarks publicados por el autor están orientados a tareas de programación ("Club 3090" pass@1/pass@3).
- Contexto largo: 1M tokens declarados; el autor valida ejecución estable a 32K en RTX 5090 y a 20K en el perfil heredado.
- Capacidades multimodales de visión mediante el proyector externo `mmproj-Qwen4-35B-A3B-BF16.gguf` (carga bajo demanda).
- Decodificación especulativa con draft DFlash2 para incrementar throughput en servidores.
- Ejecución compatible con endpoints (`endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes, modo de razonamiento con etiquetas think, ni audio.

## Casos de uso

- Asistencia de código en la estación de trabajo: cargar V4-Mid en una GPU de 16 GB o más con `-ngl 99` y usar el draft DFlash2 para generar código a 300+ t/s, lo que permite editar archivos grandes de forma interactiva sin salir del clúster local.
- Atención al cliente y chat conversacional de contexto amplio: aprovechar la ventana de 1M tokens declarada para mantener historiales de conversación muy largos y documentos de referencia sin recortes agresivos, dado que el modelo es de tipo instruct/conversacional.
- Procesamiento de documentación técnica de repositorios: ingerir README, issues y código fuente hasta decenas o cientos de miles de tokens para resúmenes, respuestas a preguntas o generación de notas de versión.
- Servidor de inferencia compartido en RTX 4090/5090: con `-np 4` y DFlash2 el autor reporta 457 t/s agregados, suficiente para atender a varios usuarios concurrentes en un único nodo de 24 GB.
- Análisis de imagen en pipeline multimodal: usar el proyector BF16 `mmproj` para tareas de descripción de capturas o extracción de datos de formularios cuando el contexto textual sea pequeño, sin cargar el proyector hasta necesario.
- Despliegue en máquinas con 12 GB de VRAM: si se permite offload parcial al host, la variante heredada Mid con perfil `qwen4-mid-12gb` está pensada para GPUs de gama media-baja (3060, 4070) y mantiene 105-150 t/s de decodificación según el autor.
- Evaluación comparativa interna de cuantizaciones: el paquete incluye `build_receipt_v4_mid.json`, `verify_v4_mid.json` y `SHA256SUMS_V4_MID`, de modo que un equipo puede reproducir la verificación de calidad (PPL, KL frente a teacher) antes de adoptar el modelo en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor (V4-Mid, L0xRE-NEXT v0.3.1, `e7808d1`, `CUBLAS=2 MOE_I8=1`):

| Metrica | Resultado |
|---|---|
| WikiText-2 PPL (32×2048) | 7,3120 (top1 56,65 %; ΔPPL 0,0030 frente a Stage-5 PyTorch 7,3090; referencia BF16 7,4095) |
| Held-out Teacher KL | 0,06006 (-20,26 % vs V3-Mid; -24,06 % en contexto largo) |
| Club 3090 pass@1 / pass@3 (high) | 132/150 y 139/150 |
| Club 3090 pass@1 / pass@3 (off) | 107/150 y 122/150 |
| Anti-loop gate | 36/36 sin bucles (0 loops) |
| llama-bench pp4 / pp8 / pp16 / pp32 | 563,6 / 920,1 / 1.223,7 / 1.859,4 t/s |
| llama-bench pp512 / pp2048 | 9.434,2 / 10.172,7 t/s |
| llama-bench tg128 | 165,7 t/s |
| DFlash2 `-np 1` (n_max=3), code / prose / json | 341,6 / 236,1 / 315,5 t/s |
| DFlash2 `-np 4` (n_max=7, serve) | 457,0 t/s agregados (18,98 vs 22,32 ms/ronda; +16,3 % vs 8fd6319) |

Perfil heredado Mid con L0xRE-NEXT v0.2.1:

| GPU | Perfil | Decode essay / code (t/s) | 10K prompt (t/s) | Pico MiB |
|---|---|---:|---:|---:|
| RTX 5090 | `qwen4-mid-1m` | 268 / 414 | 6.329 | 15.012 |
| RTX 4090 | `qwen4-mid-1m` | 228 / 312 | 6.731 | 14.680 |
| RTX 3060 | `qwen4-mid-12gb` | 105 / 150 | no disponible | 10.165 |

PPL WikiText-2 del perfil heredado: 7,3992. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval, GSM8K o MMLU-Pro en la información disponible.

## Requisitos de hardware

- VRAM en inferencia (V4-Mid): el cuerpo + cabeza en GPU ocupa 12,3888 GiB con techo declarado de 12,400 GiB; en ejecución real a 32K de contexto sobre RTX 5090 el autor reporta 14,00 GiB, por lo que requiere GPU de 16 GB o más.
- Restricción crítica de V4-Mid: por la cuantización 1D ragged por experto, todas las capas MoE deben residir en GPU (`-ngl 99`, sin `--n-cpu-moe` ni `--moe-cache-mib`).
- Para GPUs de 12 GB o inferiores con offload parcial de expertos a CPU, debe usarse el perfil heredado `qwen4-mid-12gb` (pico medido de 10.165 MiB en RTX 3060).
- GPUs probadas por el autor: RTX 4090 (sm_89, decodificación 165,7 t/s base y 341,6 t/s con DFlash2 en código), RTX 5090 (perfil heredado a 1M de contexto, 268/414 t/s, 15.012 MiB pico en 10K de prompt) y RTX 3060 (perfil 12 GB, 105-150 t/s).
- No cabe en consumer GPU de 8 GB sin recurrir al perfil heredado con offload agresivo; no hay datos de latencia para ese escenario.
- Motores de despliegue: llama.cpp / llama-bench y la pila propietaria "L0xRE-NEXT" (v0.3.1+ para V4-Mid; v0.2.x-v0.3.0 para Mid); el repositorio está marcado `endpoints_compatible`. No se documentan despliegues en vLLM, TGI ni Ollama.
- Throughput: tg128 de 165,7 t/s en RTX 4090; prefill de 9.434 t/s en 512 tokens y 10.172 t/s en 2.048; 457,0 t/s agregados con `-np 4` y DFlash2 `n_max=7`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| L0xRE-Qwen4-35B-A3B-Mid (V4-Mid) | 35B totales / ~3B activos | 1M declarados | PPL WT2 7,3120; 165,7 t/s tg128 (4090); 132/150 Club 3090 high | Apache 2.0 | GGUF multishard + draft DFlash2 |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B totales / ~3B activos | según el base Qwen4 | PPL WT2 referencia 7,4095 | Apache 2.0 | safetensors/BF16 |
| L0xRE Mid (heredado) | 35B totales / ~3B activos | 1M declarados | PPL WT2 7,3992; 228/312 t/s (4090, perfil 1M) | Apache 2.0 | GGUF multishard |
| V3-Mid (versión anterior del autor) | 35B totales / ~3B activos | no disponible | Teacher KL +20,26 % peor que V4-Mid; +24,06 % en contexto largo | Apache 2.0 | GGUF |

No se dispone de datos de otras alternativas MoE de 35B/3B activos en la información proporcionada; la comparativa se limita a las variantes del propio repositorio y al base BF16.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo base y no está verificado en esta ficha; no debe usarse para calcular VRAM.
- V4-Mid exige todas las capas MoE en GPU: en equipos con menos de 16 GB de VRAM no es viable sin el perfil heredado `qwen4-mid-12gb`, que tiene mayor tamaño de pesos y menor rendimiento.
- La ventana de 1M de contexto está declarada por el autor, pero las verificaciones publicadas llegan como máximo a 32K en V4-Mid y 20K en el perfil heredado; el comportamiento a contextos muy largos no está medido en la información disponible.
- Los benchmarks son propios del autor (WikiText-2 PPL, Club 3090, llama-bench, DFlash2) y no incluyen MMLU, HumanEval, GSM8K ni evaluaciones estándar externas; la comparación con modelos similares es limitada.
- La cuantización por experto con bitrates variables (K2.0-K4.0) puede degradar tareas que no sean las evaluadas (código en inglés); no se publica evaluación multilingüe.
- Riesgo de alucinación inherente a un modelo instruct sin datos de entrenamiento detallados; no hay publicados filtros de seguridad ni cartas de modelo de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de licencias de dependencias y del modelo base Qwen4 antes de desplegar.
- El repositorio incluye artefactos heredados y duplicados que elevan el tamaño a 66,7 GB; es necesario descargar solo los shards del perfil elegido y verificar con `SHA256SUMS_V4_MID` o `SHA256SUMS` según corresponda.
- El paquete depende de la herramienta L0xRE-NEXT para el máximo rendimiento; otros motores GGUF pueden requerir ajustes o perder las optimizaciones de DFlash2 y del codec de precisión mixta.
- La ficha se basa en la información pública del repositorio; no se ha verificado la calidad de los artefactos en un despliegue propio.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-Mid
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
