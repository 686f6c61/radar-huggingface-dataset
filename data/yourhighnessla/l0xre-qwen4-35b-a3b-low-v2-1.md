# YourHighnessLA/L0xRE-Qwen4-35B-A3B-Low-v2.1

## Resumen

L0xRE-Qwen4-35B-A3B-Low-v2.1 es una cuantizacion GGUF mixta de Qwen/Qwen4-35B-A3B publicada por el usuario YourHighnessLA bajo el proyecto L0xRE, orientada al runtime propio L0xRE-NEXT. El repositorio distribuye dos variantes: V4-Low, recomendada para L0xRE-NEXT v0.3.3, y Low-v2.1 heredada, mantenida para v0.2.x–v0.3.0. El modelo base es un MoE de Qwen con 35B de parametros totales y A3B (3B activos), con ventana declarada de 1M de contexto mediante la etiqueta `1m-context`.

El problema que resuelve es el despliegue de un MoE de 35B en GPUs consumer: la variante V4-Low ocupa 8,9888 GiB en GPU (cuerpo y cabeza), con el `token_embd` en BF16 descargado a CPU y una tabla PLE n-gram en `Q8_0` de 21,76 GB como shard separado. El codec es propiedad del autor: 1D ragged per-expert mixed-bitrate MoE con bitrate variable entre K1.5 y K4.0, con `PAIR1-W18`/`W16` a 1/8 bpw, un head GPTQ `Q5_K` y `Engram split-2`.

Su relevancia actual viene de unas cifras de evaluacion verificables y reproducibles: 128/150 en el suite Club 3090 N/150 con `q8_0` KV en una RTX 4090, 7,4469 de perplejidad en WikiText-2 frente a 7,4095 en BF16 de referencia, y un consumo de 12.246 MiB de VRAM en esa configuracion. El repositorio pesa 59,7 GB y acumula 5.732 descargas desde su creacion el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE cuantizado en GGUF; codec propio L0xRE 1D ragged per-expert mixed-bitrate (K1.5..K4.0) |
| Parametros totales | 35B (segun nombre del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B, segun nombre del modelo base) |
| Longitud de contexto | 1M segun etiqueta `1m-context`; en las pruebas se uso `-c 131072` (128K) |
| Tipos de cuantizacion | Mezcla por experto: gate/up PAIR1-W18/W16 a 1/8 bpw (media 2,018 bits), down a 1,965 bits, bloque denso `0-K3`, head GPTQ `Q5_K`, `token_embd` BF16 en CPU, shard Engram en `Q8_0`, draft DFlash2 en `Q6_K`, proyector vision BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards `00001-of-00002` y `00002-of-00002`, mas draft y `mmproj`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts con 35B de parametros totales y 3B activos por token. Sobre ese base, el autor ha aplicado un codec de cuantizacion propio orientado a bitrate extremo: cuantizacion 1D ragged por experto con bitrates mezclados entre K1.5 y K4.0, pesos gate/up codificados con `PAIR1-W18` y `PAIR1-W16` a 1/8 bits por peso (medias de 2,018 y 1,965 bits), un bloque denso o compartido a `0-K3`, una cabeza GPTQ en `Q5_K`, el `token_embd` conservado en BF16 y descargado a CPU, y la tabla PLE n-gram en `Q8_0` enviada a un segundo shard de 21,76 GB.

La arquitectura de inferencia se apoya en el proyecto L0xRE-NEXT, con perfiles hibridos CPU/GPU (`qwen4-8gb` y `qwen4-reduced-12gb`), cache MoE por niveles (`--moe-cache-mib 1504/1792/2048 MiB`) y un modo `--fanout 4`. Incorpora decodificacion especulativa con un draft DFlash2 en `Q6_K` (`n_max=3`), que alcanzo una tasa de aceptacion del 53,14% en la variante V4-Low y del 53,70% en V4-Mid. No se ha publicado informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO del modelo base; el repositorio solo contiene pesos cuantizados, no un proceso de entrenamiento propio. La model card si menciona un "held-out Teacher KL" de 0,13098 (reduccion del 38,51% frente a V3-Low) y una puerta antiloop de 36/36 limpios, que son metricas del proceso de destilacion del propio autor sobre el modelo base, no del entrenamiento de Qwen4.

## Capacidades

- Generacion de texto conversacional en modo chat de multiples turnos (tag `conversational`).
- Razonamiento de varios pasos activado mediante "thinking mode" con presupuesto de razonamiento (`--reasoning-budget -1` en las evaluaciones), con etiquetas think en la salida.
- Generacion de codigo y salida JSON estructurada: las pruebas reportan 337,9 t/s en codigo y 313,4 t/s en JSON con DFlash2 referidos a tokens generados por segundo bajo decodificacion especulativa.
- Tool calling y tareas tipo CLI: el suite N/150 incluye una categoria CLI donde V4-Low obtuvo 29/40 y un bloque Non-CLI donde fue el primero de su grupo con 99/110.
- Capacidades de vision: el repositorio incluye el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (902.822.144 bytes), habilitando entrada multimodal de imagenes si el runtime lo carga.
- Ventana de contexto extendida: etiqueta `1m-context` en el repo y pruebas con KV en `q8_0` a 131.072 tokens.
- Compatibilidad con endpoints: tag `endpoints_compatible`, lo que indica formato de chat/plantilla alineado para servidores de inferencia compatibles.
- Capacidades multilingues: no disponible, no hay lista de idiomas publicada.

## Casos de uso

- Razonamiento conversacional en local con GPU de 12 GB: V4-Low ocupa 8,9888 GiB en GPU y cabe completo en una RTX 3060 de 12 GB, permitiendo desplegar un MoE de 35B sin depender de servicios en la nube.
- Programacion asistida en IDE con CLI y tool calling: la puntuacion CLI de 29/40 y la generacion de codigo a 337,9 t/s con el draft DFlash2 lo hacen adecuado como backend de un asistente de codigo que invoque herramientas del sistema.
- Procesamiento de documentos largos con contexto 128K: la ventana de 1M declarada y las pruebas con 131.072 tokens permiten analisis de informes extensos o transcripciones completas en una sola pasada, usando KV `q8_0` comprimida.
- Evaluacion comparativa de cuantizaciones: el repositorio aporta sumas SHA-256, ficheros `SHA256SUMS_V4_LOW` y un informe publico de metodologia, lo que permite a un equipo reproducir los resultados y auditar la cuantizacion frente a otras (Unsloth, ISTA-DASLab).
- Agentes de varios pasos con presupuesto de razonamiento controlado: el modo anti-loop (36/36 casos limpios) y el control de `--reasoning-budget` reducen el riesgo de bucles en agentes autonomos con decenas de iteraciones.
- Inferencia multimodal en local: el proyector BF16 incluido permite alternar entre tareas de texto y consultas sobre imagenes sin salir del mismo despliegue.
- Despliegue hibrido CPU/GPU en servidores con poca VRAM: el perfil `qwen4-8gb` ejecuta el modelo en 7,35 GiB con una tasa de 98,5 t/s en tareas de redaccion, util para equipos con estaciones de trabajo modestas.

## Benchmarks y rendimiento

Evaluacion del suite Club 3090 / BenchLocal 0.11.0, 150 escenarios, modo `high` thinking, KV `q8_0` en GPU con `-c 131072`, temperatura 1,0, draft DFlash2 identico (`n_max=3`), una RTX 4090 de 24 GB con CUDA 13.3. Los siete brazos comparten el mismo shard Engram `Q8_0` de 21,76 GB para aislar la cuantizacion del tronco.

| Modelo | Peso en GB | GB en GPU | MiB en 4090 | Pass@1 | Pass@3 | Core6 /90 | CLI | Non-CLI /110 | Tokens totales | Tok/P@1 | Tok/s medio | Acept. DFlash2 | Tiempo pared |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ISTA IQ2_S | 13,39 | 11,88 | 14.362 | 129/150 (86,0%) | 139/150 | 79 | 37 | 92 | 172.050 | 1.333,7 | 255,6 | 50,96% | 1188 s |
| Unsloth UD-IQ2_M | 15,09 | 14,31 | 16.684 | 128/150 (85,3%) | 137/150 | 83 | 33 | 95 | 189.448 | 1.480,1 | 243,6 | 50,58% | 1249 s |
| L0xRE V4-Low (este) | 10,68 | 9,65 | 12.246 | 128/150 (85,3%) | 136/150 | 85 | 29 | 99 | 170.551 | 1.332,4 | 256,1 | 53,14% | 1150 s |
| Unsloth UD-IQ1_M | 11,46 | 10,68 | 13.224 | 126/150 (84,0%) | 137/150 | 85 | 30 | 96 | 236.795 | 1.879,3 | 260,6 | 50,14% | 1418 s |
| L0xRE V4-Mid | 14,33 | 13,30 | 15.728 | 122/150 (81,3%) | 135/150 | 79 | 30 | 92 | 207.216 | 1.698,5 | 250,3 | 53,70% | 1289 s |
| ISTA Q2_K_XL | 14,46 | 12,96 | 15.390 | 121/150 (80,7%) | 138/150 | 79 | 30 | 91 | 192.833 | 1.593,7 | 252,5 | 53,27% | 1321 s |
| ISTA IQ3_XXS | 15,54 | 14,03 | 16.414 | 119/150 (79,3%) | 131/150 | 79 | 27 | 92 | 250.089 | 2.101,6 | 249,5 | 52,25% | 1492 s |

Metricas adicionales del repo para V4-Low:

| Metrica | Valor | Referencia |
|---|---|---|
| WikiText-2 PPL (32x2048) | 7,4469 (top1 56,33%) | Stage-5 PyTorch 7,4480; BF16 7,4095 |
| Held-out Teacher KL | 0,13098 | -38,51% frente a V3-Low |
| Anti-loop | 36/36 limpio | 0 bucles |
| Coherencia de ejecucion | 0 NaN, 0 realloc de grafo | - |
| Receipt v0.3.1 con KV `q4_0` | 127/150 p@1, 135 p@3 `high`; 102/150 y 126 en `off` | - |

Rendimiento del runtime L0xRE-NEXT v0.3.1–v0.3.3 en RTX 4090 (`sm_89`):

| Prueba | Valor |
|---|---:|
| llama-bench pp4 | 595,4 t/s |
| pp8 | 964,2 t/s |
| pp16 | 1.292,0 t/s |
| pp32 | 1.908,8 t/s |
| pp512 | 9.271,7 t/s |
| pp2048 | 10.059,0 t/s |
| tg128 | 172,6 t/s |
| DFlash2 `-np 1`, codigo | 337,9 t/s |
| DFlash2 `-np 1`, prosa | 235,1 t/s |
| DFlash2 `-np 1`, JSON | 313,4 t/s |
| Hibrido RTX 3060 (`qwen4-8gb`), ensayo | 98,5 t/s (+32,9% frente a Low-v2.1) |
| Hibrido RTX 3060 (`qwen4-reduced-12gb`), codigo | 158,7 t/s; ola 2 con `--fanout 4` 147,3 t/s agregados |

## Requisitos de hardware

- VRAM en GPU para V4-Low: 8,9888 GiB segun la model card (cuerpo y cabeza); 12.246 MiB de pico en una RTX 4090 con KV `q8_0` a 131.072 tokens y el shard Engram compartido.
- El shard `Q8_0` Engram de 21,76 GB (`00002-of-00002`) se gestiona como tabla PLE n-gram cargada bajo demanda y descargada a CPU; no se contabiliza en los 9 GiB de GPU del cuerpo.
- Caben los 35B activos en GPUs consumer: RTX 3060 de 12 GB completa en modo `qwen4-reduced-12gb` o hibrido `qwen4-8gb` con 7,35 GiB en GPU; RTX 4090 de 24 GB con margen amplio; RTX 5090 con 10,61 GiB de VRAM viva a 32K.
- Perfiles hibridos con cache MoE por niveles: `--moe-cache-mib 1504`, `1792` o `2048 MiB`, ajustables a la VRAM disponible.
- Opciones de despliegue reportadas: L0xRE-NEXT v0.3.3 (recomendado), `llama-bench` de llama.cpp con la variante V4-Low, y compatibilidad con endpoints segun el tag del repo. No se han documentado pruebas con vLLM ni TGI.
- Latencia y rendimiento: 1.150 s de tiempo pared para el suite completo N/150 en RTX 4090; 172,6 t/s de generacion sin especulacion y hasta 337,9 t/s con DFlash2 en codigo.
- El draft especulativo DFlash2 (`qwen4-dflash2-q6_k.gguf`, 335,2 MB) anade un coste de VRAM pequeno para obtener 50–53,7% de tasa de aceptacion.
- El proyector de vision (`mmproj`, 902,8 MB) se carga opcionalmente y suma aproximadamente 0,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 N/150 | Prioridad Non-CLI | MiB en 4090 | Tamano en GPU | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---:|---|---|
| L0xRE Qwen4-35B-A3B V4-Low | 35B (3B activos) | 1M declarados; 128K probados | 128/150 | 99/110 | 12.246 | 9,65 GB | Apache-2.0 | Hugging Face, runtime L0xRE |
| Unsloth Qwen4 UD-IQ1_M | 35B (3B activos) | Base | 126/150 | 96/110 | 13.224 | 10,68 GB | Apache-2.0 (modelo base) | GitHub Unsloth, HF |
| Unsloth Qwen4 UD-IQ2_M | 35B (3B activos) | Base | 128/150 | 95/110 | 16.684 | 14,31 GB | Apache-2.0 (modelo base) | GitHub Unsloth, HF |
| ISTA-DASLab Q2_K_XL | 35B (3B activos) | Base | 121/150 | 92/110 | 15.390 | 12,96 GB | Apache-2.0 (modelo base) | Hugging Face |

Frente a sus competidores de la misma clase y la misma tarea (cuantizacion GGUF del Qwen4-35B-A3B), V4-Low empata en Pass@1 con UD-IQ2_M pero usa 4,66 GB menos en GPU, obtiene la mejor puntuacion Non-CLI del grupo (99/110 frente a 95 del siguiente) y consume un 28% menos de tokens que UD-IQ1_M. Su desventaja es en la categoria CLI (29/40 frente a 37/40 de ISTA IQ2_S) y en que las cuantizaciones de ISTA-DASLab y Unsloth son agnosticas de runtime, mientras que L0xRE exige L0xRE-NEXT o llama.cpp modificado para explotar las optimizaciones del codec.

## Limitaciones y advertencias

- El codec es propietario del proyecto L0xRE: fuera de L0xRE-NEXT, las ventajas de tamano y velocidad dependen de que llama.cpp soporte el formato "1D ragged per-expert mixed-bitrate". El autor solo evidencia pruebas en su propio runtime.
- Las variantes V4-Low y V4-Mid requieren un shard Engram `Q8_0` de 21,76 GB adicional en disco; sin el, el modelo no llega a los resultados publicados. El total del repo ronda 59,7 GB.
- Las metricas de bench se midieron con temperatura 1,0 y una sola pasada: el propio autor advierte de varianza. V4-Mid registro 122/150 en una tirada frente a 132/150 en una ejecucion previa con KV `q4_0`, lo que indica una banda de +/-10 puntos en pass@1 segun configuracion y suerte.
- La cantidad de parametros aparece sin verificar en la ficha de Hugging Face ("Alcance del recuento de parametros sin verificar"). No debe inferirse VRAM a partir de ese dato: la cifra fiable es el tamano de los ficheros (10,68 GB para el cuerpo y 21,76 GB para el shard Engram).
- El contexto 1M solo aparece como etiqueta (`1m-context`); las pruebas reales se hicieron a 131.072 tokens con KV `q8_0`. No hay datos de calidad por encima de 128K.
- No hay lista de idiomas publicada y todas las pruebas de calidad son en ingles y orientadas a tareas CLI y codigo. El soporte real en castellano no esta documentado.
- No se publican datos de sesgos ni de alineacion (RLHF/DPO): el comportamiento de seguridad debe validarse por cuenta propia antes de llevar el modelo a un producto de cara al publico.
- La cuantizacion agresiva (2,018 bits en gate/up, 1,965 en down) puede degradar tareas no representadas en el suite N/150, como matematica formal, redaccion larga o idiomas distintos del ingles. La perplejidad WikiText-2 (7,4469 frente a 7,4095 BF16) es proxima pero no igual.
- El modelo se distribuye bajo Apache-2.0, por lo que el uso comercial es libre, pero hereda las condiciones del modelo base Qwen/Qwen4-35B-A3B: conviene comprobar si la licencia del modelo base coincide con la declarada en este repo.
- La generacion con presupuesto de razonamiento amplio multiplica el consumo de tokens; los 170.551 tokens del bench no siempre se ajustan a una aplicacion interactiva.
- La ficha de Hugging Face no dispone de pipeline declarado ni de liking (0 likes), y la descarga de los shards requiere verificar SHA-256 con `SHA256SUMS_V4_LOW`; cualquier alteracion de los ficheros invalida las metricas citadas.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-Low-v2.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime L0xRE (Github): https://github.com/seanyourhighness/L0xRE-Runtime
- Metodologia y tablas completas del bench N/150: https://github.com/seanyourhighness/L0xRE-Runtime/blob/main/docs/BENCHMARKS-N150.md
- Artefactos y sumas SHA-256 citados en la model card: `SHA256SUMS_V4_LOW`, `L0xRE-Qwen4-35B-A3B-V4-Low-00001-of-00002.gguf`, `L0xRE-Qwen4-35B-A3B-V4-Low-00002-of-00002.gguf`, `qwen4-dflash2-q6_k.gguf`, `mmproj-Qwen4-35B-A3B-BF16.gguf`
