# YourHighnessLA/L0xRE-Qwen4-35B-A3B-Mid

## Resumen
L0xRE-Qwen4-35B-A3B-Mid es una cuantización GGUF mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario YourHighnessLA. La ficha reúne la variante legacy Mid y la variante V4-Mid, esta última recomendada para el runtime L0xRE-NEXT v0.3.3 y para el perfil híbrido de 12 GB `qwen4-mid-12gb`. El modelo base tiene 35B de parámetros totales con una arquitectura de mezcla de expertos (MoE) de 3B activos y ventana de contexto nominal de 1M, según las etiquetas publicadas.

El problema que resuelve es la ejecución local de un MoE grande dentro de límites estrictos de VRAM: V4-Mid ocupa 12,3888 GiB de cuerpo y cabeza en GPU (14,33 GB de fichero GGUF y 15,728 MiB en el benchmark de 32K) gracias a cuantización mixta por experto, expertos compartidos en K4, embedding de tokens en BF16 con offload a CPU y una tabla de n-gramas PLE en Q8_0 separada en shard. El repositorio tiene 6.529 descargas y 0 likes en el momento de la consulta.

El interés actual reside en la eficiencia por byte cuantizado: en la comparativa publicada sobre una RTX 4090, V4-Mid consigue 122/150 pass@1 (135/150 pass@3) con 53,70 % de aceptación de decodificación especulativa DFlash2, la más alta de los siete modelos comparados, y un tamaño en GPU de 13,30 GB en el benchmark, por debajo de los cuantizados IQ2_S e IQ3_XXS de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B (transformer MoE); cuantización mixta 1D ragged por experto, con expertos densos y compartidos en K4 |
| Parametros totales | 35B (etiqueta del modelo base Qwen/Qwen4-35B-A3B; no verificados) |
| Parametros activos | 3B (etiqueta del modelo base; no verificados) |
| Longitud de contexto | 1M (etiqueta `1m-context`; en el benchmark se ejecutó con `-c 131072`, 128K, y KV en Q8_0) |
| Tipos de cuantizacion | Mezcla por bitrate: K2.0..K4.0 con 1/8-bpw PAIR1-W18/W16 (media 2,861 en gate/up y 2,837 en down); 100 % K4 en densos y compartidos; cabeza GPTQ Q6_K; `token_embd` BF16 con offload a CPU; tabla Engram PLE n-grama en Q8_0 (shard 00002); borrador especulativo DFlash2 en Q6_K |
| Idiomas soportados | No disponible (la model card no lista idiomas; el modelo base no se detalla en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos ficheros: `L0xRE-Qwen4-35B-A3B-V4-Mid-00001-of-00002.gguf` (14.330.559.520 bytes) y `-00002-of-00002.gguf` (21.760.487.616 bytes); borrador `qwen4-dflash2-q6_k.gguf` (335.232.064 bytes); proyector `mmproj-Qwen4-35B-A3B-BF16` |

Datos adicionales del repositorio: tamaño total de 66,7 GB, creado el 2026-12-12 y actualizado el 2026-12-30. Incluye el fichero `SHA256SUMS_V4_MID` para verificación de integridad.

## Arquitectura y entrenamiento
El modelo es una cuantización posterior al entrenamiento (PTQ) de un transformer con mezcla de expertos del linaje Qwen4-35B-A3B, no un entrenamiento nuevo. La cuantización de V4-Mid emplea un códec propio denominado Track A: cuantización 1D ragged por experto con bitrates mixtos entre K2.0 y K4.0, granularidad de 1/8 bits por parámetro mediante los formatos PAIR1-W18 y W16, con medias de 2,861 bits por parámetro en las matrices gate/up y 2,837 en las de down. Los módulos densos y los expertos compartidos se mantienen en K4, la cabeza de salida usa GPTQ Q6_K, el embedding de tokens se guarda en BF16 y se descarga a CPU, y la tabla de n-gramas Engram PLE se almacena por separado en Q8_0 con 21,76 GB de tamaño.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni el proceso de alineación (RLHF, DPO) del modelo base; esos datos no están disponibles. La innovación destacable del artefacto es el sistema de decodificación especulativa DFlash2 con un borrador Q6_K, que permite aceptaciones del 53,70 % con `n_max=3` en la variante V4-Mid, y un perfil híbrido de offload que reparte pesos entre GPU y CPU con caché de expertos (`--moe-cache-mib`) y fanout de expertos.

El autor reporta una perplejidad de WikiText-2 (`32x2048`) de 7,3120 para V4-Mid, con un delta de 0,0030 respecto a la referencia PyTorch de etapa 5 (7,3090) y una referencia BF16 de 7,4095; la divergencia KL frente al profesor en held-out es de 0,06006, un 20,26 % menor que V3-Mid y un 24,06 % menor en secuencias largas.

## Capacidades
- Generación de texto conversacional (tag `conversational`) y razonamiento en modo alto (`high thinking` con presupuesto de razonamiento ilimitado vía `--reasoning-budget -1` en los benchmarks).
- Etiquetas think para modo de pensamiento explícito, según el runtime L0xRE.
- Contexto nominal de 1M tokens según la etiqueta del repositorio; validado en 131.072 tokens en las pruebas publicadas.
- Decodificación especulativa DFlash2 mediante un modelo borrador Q6_K independiente, con tasas de aceptación del 53,70 % en V4-Mid y 53,14 % en V4-Low.
- Capacidad multimodal indicada por la presencia del fichero proyector `mmproj-Qwen4-35B-A3B-BF16`.
- Soporte de tool calling y agentes: los benchmarks separan agregados `HA` (herramientas/agentes), `CLI` y no-CLI, lo que indica evaluación en escenarios de uso de herramientas.
- Soporte de ejecución híbrida GPU/CPU con caché por niveles de expertos (`--moe-cache-mib` hasta 2880 MiB en sm_86 y 3024 MiB en sm_89/sm_120).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Multilingüismo: no disponible explícitamente en la model card.

## Casos de uso
- Asistente conversacional de largo alcance en local: con ventana nominal de 1M tokens y 128K validados con KV Q8_0, puede mantener conversaciones y documents extensos sin truncar el historial, algo útil para soporte técnico o análisis de documentación corporal.
- Agente de línea de comandos en GPU de consumo: los benchmarks CLI (30/150 en V4-Mid, 37/150 en ISTA IQ2_S) indican uso en flujos de terminal y tareas de varios pasos; con 12,3888 GiB de cuerpo y cabeza cabe en una RTX 4090 y en GPUs de 16 GB o más.
- Inferencia en equipos de 12 GB mediante perfil híbrido `qwen4-mid-12gb`: en una RTX 3060 con `sm_86` el autor reporta 102,5 t/s en texto de ensayo y 1.498,7 t/s en tareas de completado de código, con reparto de expertos a CPU.
- Servicio de alta concurrencia en una sola GPU: con DFlash2 y `-np 4` (`n_max=7`) el autor mide 457,0 t/s agregados, un 16,3 % más que sin esa configuración, adecuado para servir varios usuarios en una RTX 4090.
- Integración en pipelines de código asistido: el fichero `mmproj-Qwen4-35B-A3B-BF16` permite incluir imágenes (capturas de pantalla, diagramas) junto con el texto en tareas de revisión de código o lectura de documentación técnica.
- Prototipado con endpoints compatibles: la etiqueta `endpoints_compatible` y el formato GGUF lo hacen susceptible de despliegue con servidores compatibles con la API de OpenAI, reduciendo el trabajo de integración en aplicaciones existentes.
- Evaluación comparativa de cuantizaciones: los recibos de benchmark publicados, con metodología y hashes SHA-256, permiten reproducir la comparación entre cuantizaciones de Qwen4-35B-A3B en una máquina de 24 GB.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la suite Club 3090 / BenchLocal 0.11.0, 150 escenarios por ejecución, modo `high` thinking, KV en Q8_0 a 131.072 tokens, temperatura 1,0 y borrador DFlash2 Q6_K compartido (`n_max=3`), sobre una RTX 4090 de 24 GB con CUDA 13.3. Los siete brazos comparten el mismo shard Q8_0 de Engram (21,76 GB) para aislar la cuantización del tronco.

| Modelo | Fichero GB | En GPU GB | 4090 MiB | Pass@1 | Pass@3 | Core6 /90 | Non-CLI /110 | Tokens totales | Tok/P@1 | tok/s medio | Aceptación DFlash2 | Tiempo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ISTA IQ2_S | 13,39 | 11,88 | 14.362 | 129/150 (86,0 %) | 139/150 | 79 | 92 | 172.050 | 1.333,7 | 255,6 | 50,96 % | 1188 s |
| Unsloth UD-IQ2_M | 15,09 | 14,31 | 16.684 | 128/150 (85,3 %) | 137/150 | 83 | 95 | 189.448 | 1.480,1 | 243,6 | 50,58 % | 1249 s |
| L0xRE V4-Low | 10,68 | 9,65 | 12.246 | 128/150 (85,3 %) | 136/150 | 85 | 99 | 170.551 | 1.332,4 | 256,1 | 53,14 % | 1150 s |
| Unsloth UD-IQ1_M | 11,46 | 10,68 | 13.224 | 126/150 (84,0 %) | 137/150 | 85 | 96 | 236.795 | 1.879,3 | 260,6 | 50,14 % | 1418 s |
| L0xRE V4-Mid | 14,33 | 13,30 | 15.728 | 122/150 (81,3 %) | 135/150 | 79 | 92 | 207.216 | 1.698,5 | 250,3 | 53,70 % | 1289 s |
| ISTA Q2_K_XL | 14,46 | 12,96 | 15.390 | 121/150 (80,7 %) | 138/150 | 79 | 91 | 192.833 | 1.593,7 | 252,5 | 53,27 % | 1321 s |
| ISTA IQ3_XXS | 15,54 | 14,03 | 16.414 | 119/150 (79,3 %) | 131/150 | 79 | 92 | 250.089 | 2.101,6 | 249,5 | 52,25 % | 1492 s |

Otras métricas reportadas:
- WikiText-2 PPL (`32x2048`): 7,3120 en V4-Mid; top-1 del 56,65 %; delta PPL de 0,0030 frente a PyTorch de etapa 5 (7,3090); referencia BF16: 7,4095.
- KL held-out frente al profesor: 0,06006 (-20,26 % frente a V3-Mid, -24,06 % en contexto largo).
- Puerta anti-bucle: 36/36 limpia, con 0 bucles.
- Configuración `q4_0` KV en v0.3.1: 132/150 pass@1 y 139/150 pass@3 en modo `high`; 107/150 pass@1 y 122/150 pass@3 en modo `off`.
- `llama-bench` en RTX 4090 (`sm_89`): pp4 = 563,6; pp8 = 920,1; pp16 = 1.223,7; pp32 = 1.859,4; pp512 = 9.434,2; pp2048 = 10.172,7; tg128 = 165,7 t/s.
- DFlash2 `-np 1` (`n_max=3`): 341,6 t/s en código, 236,1 t/s en prosa y 315,5 t/s en JSON.
- DFlash2 `-np 4` (`n_max=7`, serving): 457,0 t/s agregados (18,98 frente a 22,32 ms/ronda, +16,3 %).
- Perfil híbrido RTX 3060: 102,5 t/s en ensayo, 1.498,7 t/s en tarea de números primos (+9,8 % frente a legacy) y 145,4 t/s agregados con `--fanout 4` en la segunda ola (+13,9 %).

## Requisitos de hardware
- VRAM estimada (según datos del autor): 12,3888 GiB de cuerpo y cabeza por debajo del techo de 12,400 GiB; 14,00 GiB de VRAM viva en contexto 32K sobre RTX 5090; 11.469 MiB en el perfil híbrido `qwen4-mid-12gb`; 15.728 MiB medidos en la prueba de 131.072 tokens con KV Q8_0 en RTX 4090. La tabla Engram PLE Q8_0 ocupa 21,76 GB adicionales y su colocación (CPU o GPU) es determinante para el total de memoria del sistema.
- GPU recomendadas: RTX 5090 y RTX 4090 (24 GB) para ejecución íntegra en GPU; RTX 3060 12 GB en modo híbrido con offload de expertos a CPU.
- Cabe en GPU de consumo de 16 GB o más en modo totalmente GPU; por debajo de 16 GB requiere el perfil híbrido y suficiente RAM del sistema (el shard PLE Q8_0 suma 21,76 GB).
- Opciones de despliegue: runtime propio L0xRE-NEXT (v0.3.3 recomendado, con soporte de decodificación especulativa DFlash2 y caché de expertos en niveles); los ficheros GGUF son también compatibles con el ecosistema llama.cpp por formato, aunque la model card referencia principalmente el runtime L0xRE.
- Latencia y throughput medidos: `tg128 = 165,7 t/s` en RTX 4090; 250,3 t/s medios en el benchmark N/150; 457,0 t/s agregados en serving con `-np 4`; 102,5 t/s en texto de ensayo con la configuración híbrida de RTX 3060.
- Advertencias de memoria: el tamaño del recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM; los requisitos anteriores se basan en las cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Fichero GB | En GPU GB | Pass@1 (N/150) | Pass@3 | Aceptación DFlash2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| L0xRE V4-Mid | 14,33 | 13,30 | 122/150 (81,3 %) | 135/150 | 53,70 % (la más alta) | Apache 2.0 | Hugging Face, 6.529 descargas |
| L0xRE V4-Low | 10,68 | 9,65 | 128/150 (85,3 %) | 136/150 | 53,14 % | Apache 2.0 (según repo) | Misma familia, mismo autor |
| ISTA IQ2_S | 13,39 | 11,88 | 129/150 (86,0 %) | 139/150 | 50,96 % | no disponible | Cuantización de terceros |
| Unsloth UD-IQ2_M | 15,09 | 14,31 | 128/150 (85,3 %) | 137/150 | 50,58 % | no disponible | Cuantización de terceros |
| ISTA Q2_K_XL | 14,46 | 12,96 | 121/150 (80,7 %) | 138/150 | 53,27 % | no disponible | Cuantización de terceros |
| ISTA IQ3_XXS | 15,54 | 14,03 | 119/150 (79,3 %) | 131/150 | 52,25 % | no disponible | Cuantización de terceros |

Lectura de la comparativa: V4-Mid no es la cuantización con mayor pass@1 del grupo (122/150 frente a 129/150 de ISTA IQ2_S y 128/150 de Unsloth UD-IQ2_M), pero lidera la aceptación de decodificación especulativa (53,70 % frente a 50–53 % de los competidores) y mantiene 0 reasignaciones de grafo y 0 errores en runtime. En el mismo árbol L0xRE, V4-Low es la opción de menor poids (9,65 GB en GPU) con mejor puntuación, mientras que V4-Mid es la variante intermedia con mejor tasa de aceptación especulativa y un perfil de memoria más holgado que los IQ3_XXS de terceros (13,30 GB frente a 14,03 GB).

## Limitaciones y advertencias
- Sesgos: la model card no documenta sesgos ni la composición del dataset del modelo base; no hay información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; las puntuaciones del tipo pass@1 en tareas de código o agente no cubren la tasa de alucinación en texto abierto.
- Idiomas: el autor no declara idiomas soportados; no debe asumirse cobertura multilingüe verificada más allá del modelo base Qwen4-35B-A3B.
- Varianza de medición: el autor advierte de que con temperatura 1,0 y una sola ejecución se observan oscilaciones de pass@1 entre cuantizaciones (V4-Mid pasó de 132/150 en v0.3.1 a 122/150 en v0.3.3 con KV q8_0); los números de la tabla no deben extrapolarse como valores deterministas.
- Separación de shards: el modelo requiere ambos ficheros GGUF y el borrador DFlash2 Q6_K para la decodificación especulativa; ejecutar sin el shard Q8_0 de Engram o sin el proyector BF16 cambia el comportamiento (sin multimodalidad o sin el componente PLE).
- Licencia: Apache 2.0 permite uso comercial, pero las obligaciones de atribución deben aplicarse; la licencia del modelo base Qwen/Qwen4-35B-A3B debe verificarse antes de producción.
- Memoria: aunque el cuerpo en GPU cabe en 12,4 GiB, el shard PLE Q8_0 de 21,76 GB exige memoria del sistema o de GPU adicional; omitir este dato lleva a infravalorar los requisitos totales.
- Compatibilidad de runtime: las métricas de rendimiento se han obtenido con L0xRE-NEXT; otros motores GGUF (llama.cpp, Ollama, vLLM) pueden no soportar los formatos ragged PAIR1-W18/W16 o el códec DFlash2, y no se garantizan cifras equivalentes.
- Etiquetas `think`: el modo de razonamiento `high` consume muchos tokens (207.216 en 150 escenarios, ≈1.698 tokens por pass@1), lo que incrementa coste y latencia en producción.

## Enlaces
- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-Mid
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metodología, tablas por pack y procedencia SHA-256: https://github.com/seanyourhighness/L0xRE-Runtime/blob/main/docs/BENCHMARKS-N150.md
