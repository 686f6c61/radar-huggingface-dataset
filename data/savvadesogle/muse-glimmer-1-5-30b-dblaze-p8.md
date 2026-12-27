# savvadesogle/Muse-Glimmer-1.5-30B-DBlaze-P8

## Resumen

Muse-Glimmer-1.5-30B-DBlaze-P8 es un drafter de decodificación especulativa de tipo DFlash-2, publicado por el usuario savvadesogle (con origen en el repositorio upstream nxtlvltech) para el modelo objetivo Muse-Glimmer-1.5-30B de Meta Superintelligence Labs y su variante cuantizada INT4. No es un modelo generativo independiente: su función es proponer tokens candidatos que el modelo objetivo verifica, acelerando la inferencia de forma matemáticamente sin pérdida (a temperatura mayor que cero preserva la distribución exacta del objetivo y a temperatura cero coincide con el argmax token a token).

El drafter ocupa 2.772.159.744 parámetros (aproximadamente 2,77 mil millones), todos ellos entrenables salvo `embed_tokens` y `lm_head` congelados, repartidos en 5 capas DFlash-2. Frente a la fase anterior (DBlaze-P7, basada en LoRA), multiplica por 32,4 los parámetros entrenables, lo que se traduce en una mayor aceptación por paso de decodificación.

Su relevancia radica en el caso de uso: sobre la pila B-Line para GPU Intel Arc Pro B70/B60 con el modelo INT4 QAT de Muse-Glimmer, alcanza hasta 302,6 tok/s medianos por HTTP en modo greedy con 2× B70 y 8,90 tokens por paso en CLI, con mejoras de entre el 4,5 % y el 11,6 % sobre el drafter oficial de Meta según la configuración. Se publica bajo licencia Apache-2.0 en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (drafter de decodificacion especulativa sobre arquitectura tipo transformer, base qwen3) |
| Parametros totales | 2.772.159.744 (2,77 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el drafter (el servidor de referencia usa `--context 131072`) |
| Tipos de cuantizacion | safetensors BF16 en este repo; GGUF `bf16`, `q8_0` y `q4_k_m` en el repo upstream; soporte de `--drafter-int4` en B-Line |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (HF BF16, 81/81 tensores verificados) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 de 5 capas, con todos los pesos entrenables (32,4 veces más parámetros entrenables que el drafter LoRA DBlaze-P7) salvo `embed_tokens` y `lm_head`. Se apoya en la arquitectura base qwen3 declarada en los tags del repositorio y se publica en dos ficheros safetensors (`model-00001/00002.safetensors`) más `config.json`, con 5,16 GiB de pesos BF16 y verificación `SHA256SUMS` de los 81 tensores.

El entrenamiento se realizó íntegramente en VRAM sobre 8 GPU Intel Arc Pro B70 (32 GiB) con capturas on-policy del modelo objetivo y contaminación cero: 6.000 prompts procedentes de 11 conjuntos de datos públicos, con verificación de 0 coincidencias exactas y 0 solapamientos de 8-gramas frente a los conjuntos de evaluación reservados. No se ha publicado número de tokens de entrenamiento, composición detallada del dataset ni si hubo etapas de RLHF o DPO. La decodificación especulativa que habilita es sin pérdida: cada token propuesto lo valida el modelo objetivo.

## Capacidades

- Generación de borradores especulativos para Muse-Glimmer-1.5-30B (BF16) y su variante INT4 QAT `g256`, reduciendo el coste de la decodificación autoregresiva.
- Decodificación sin pérdida: a `temp > 0` conserva la distribución exacta del modelo objetivo y a `temp = 0` coincide con el argmax token a token.
- Soporte de vocabulario completo de 202.048 tokens (`--draft-vocab 0`).
- Compatibilidad con árboles de borrador configurables (`--drafter-wide` y `--drafter-tree-wide`, con valores de 15 y 23 en los benchmarks).
- Integración con el servidor B-Line (`bline-server`) para Intel Arc Pro B70/B60, con modo HTTP y CLI, cuantización INT4 del drafter, KV en INT8 y ventana de contexto de hasta 131.072 tokens.
- Modo de razonamiento (thinking) heredado del modelo objetivo, etiquetas think incluidas en los benchmarks.
- No dispone de capacidades de visión, audio, tool calling ni agentes propias: son responsabilidad del modelo objetivo.

## Casos de uso

- Aceleración de servidores de inferencia LLM: colocar DBlaze-P8 como `--drafter` en `bline-server` para elevar el throughput del modelo objetivo de 30B INT4 en Intel Arc Pro B70/B60; el repo documenta incrementos de hasta el 11,6 % en mediana sobre el drafter oficial de Meta.
- Atención al cliente de baja latencia: con contexto de 131.072 tokens y decodificación especulativa, mantener conversaciones multi-turno extensas con menor tiempo hasta el primer token completado y mayor tasa de generación sostenida (hasta 302,6 tok/s en 2× B70 HTTP greedy).
- Generación de código en pipelines de revisión: usar el drafter para reducir la latencia de completado de código en herramientas IDE o servicios de revisión, dado que la aceptación en el dominio Code se documenta dentro del mix de 5 dominios (hasta 5,34 tok/step en DBlaze-P6 y 5,16 en P8).
- Servicios de razonamiento matemático: los benchmarks reservados incluyen GSM8K con `max_tokens=600` y modo thinking activado, adecuado para asistentes de resolución de problemas con presupuesto de salida amplio.
- Despliegue de tool calling y uso conversacional: el mix de 5 dominios incluye Tool Use y Chat, con mejora del 10,4 % en Chat frente al drafter stock, útil en asistentes con llamadas a herramientas que requieren baja latencia.
- Generación de prosa y contenido largo: el mix reporta 6,08 tok/step en Prose, apropiado para informes o resúmenes llargos en los que el coste por token domina el presupuesto.
- Evaluación comparativa de drafters en investigación: el repo publica un banco de 4 vías (Stock, P6, P7, P8) sobre configuraciones idénticas, útil como referencia reproducible para medir aceptación por configuración de hardware.

## Benchmarks y rendimiento

Los resultados se midieron en B-Line `v1.4.0-rc2` con repack oficial INT4 QAT `g256`, `--draft-vocab 0`, `XEN_MUSE_QAT_HEAD=1`, `XEN_MUSE_WIRE_I8=1`, `--copy-lookup 0`, `--kv int8` y `FAULT_DELTA=0`, sobre 20 prompts reservados de GSM8K (`max_tokens=600`) y un mix reservado de 5 dominios. Formato: `E2E pooled / E2E median tok/s (tok/step)`.

| Hardware / Config | Meta Stock | DBlaze-P6 | DBlaze-P7 | DBlaze-P8 (2,77B) |
|---|---:|---:|---:|---:|
| 1× B70 `tw23` (`T=1.4`) | 158,5 / 157,6 (6,29) | 163,4 / 160,1 (6,50) | 162,6 / 162,3 (6,46) | 165,4 / 164,7 (6,58, +4,5 %) |
| 1× B70 `tw15` | 154,5 / 158,6 (5,81) | 158,8 / 158,8 (6,00) | 160,8 / 164,9 (6,08) | 156,5 / 165,4 (5,92) |
| 2× B70 `tw15` | 230,1 / 228,4 (5,69) | 235,9 / 229,3 (5,86) | 243,7 / 244,3 (6,06, +7,0 %) | 239,2 / 241,9 (5,94, +5,9 %) |
| 2× B70 `tw23` (`T=1.4`) | 226,3 / 227,0 (6,22) | 243,0 / 241,5 (6,72) | 235,4 / 234,3 (6,49) | 240,1 / 237,7 (6,64) |
| 1× B70 mix 5 dominios (`tw15`) | 129,3 (5,028) | 135,9 (5,340, +6,2 %) | 132,7 (5,198, +3,4 %) | 132,7 (5,160; Prose 6,08, Chat +10,4 %) |

Modo greedy (`temp=0.0`) y CLI directo:

| Hardware / Modo | Meta Stock | DBlaze-P6 | DBlaze-P7 | DBlaze-P8 (2,77B) |
|---|---:|---:|---:|---:|
| 2× B70 HTTP Greedy (`tw15`) | 278,0 / 271,2 (6,83) | 291,3 / 290,2 (7,19) | 292,4 / 295,7 (7,23) | 295,4 / 302,6 (7,30, +11,6 % med) |
| 1× B70 HTTP Greedy (`tw23`) | 188,4 / 186,9 (7,46) | 192,8 / 193,2 (7,66) | 193,8 / 194,8 (7,69) | 196,8 / 198,8 (7,82, +6,4 % med) |
| 1× B70 HTTP Greedy (`tw15`) | 182,0 / 177,4 (6,85) | 191,6 / 192,7 (7,24) | 193,3 / 194,2 (7,29) | 194,4 / 196,9 (7,34, +11,0 % med) |
| 2× B70 CLI Greedy (`max-new 256`) | 352,4 / 379,5 (8,58) | 358,5 / 385,9 (8,71) | 361,3 / 400,4 (8,78) | 364,9 / 392,4 (8,90; máximo 524,3) |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K accuracy) en la información disponible: las métricas son exclusivamente de throughput y aceptación de borrador.

## Requisitos de hardware

- VRAM estimada: el repo pesa 5,5 GB y los pesos BF16 suman 5,16 GiB; el modo `--drafter-int4 1` reduce el espacio ocupado, aunque no se indica la cifra exacta.
- GPU validadas: Intel Arc Pro B70 (32 GiB) en configuraciones de 1× y 2× con `--tp 1`. No hay datos de rendimiento para Arc Pro B60 pese a estar mencionada, ni para GPU NVIDIA o AMD.
- No se confirma compatibilidad con GPU de consumo (RTX 4090, etc.); los tags y la documentación se centran en Intel Arc con la pila B-Line.
- Despliegue: B-Line `bline-server` sobre Intel Arc, con GGUF `bf16`, `q8_0` y `q4_k_m` publicados en el repo upstream `nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8`. No hay paquetes publicados de vLLM, TGI, Ollama ni llama.cpp para este drafter.
- Latencia y throughput: entre 156,5 y 165,4 tok/s medianos en 1× B70, 237,7 a 244,3 tok/s en 2× B70 (sampleo), y de 196,9 a 302,6 tok/s en greedy HTTP; configuración de árbol `tw15` o `tw23` según `TP` (en `TP2`/`TP4` o slots host-mode se recomienda `tw15`).

## Comparativa con modelos similares

Comparativa limitada a los drafters de la misma serie documentados por el autor; no hay disponible información de drafters externos equivalentes.

| Drafter | Parámetros | Enfoque | Mejor resultado documentado | Licencia |
|---|---|---|---|---|
| DBlaze-P8 (este repo) | 2,77B, todos entrenables salvo embedding y lm_head | Full-weight DFlash-2, 5 capas | Mejor en 1× B70 `tw23` `temp=1.0` (165,4 med) y en greedy 1×/2× (302,6 med); 8,90 tok/step CLI | Apache-2.0 |
| DBlaze-P7 | no disponible | LoRA DFlash-2 | Mejor en 2× B70 `tw15` `temp=1.0` (244,3 med) | no disponible |
| DBlaze-P6 | no disponible | LoRA DFlash-2 | 243,0 med en 2× B70 `tw23` y 135,9 en mix 5 dominios | no disponible |
| Meta Stock (drafter oficial) | no disponible | DFlash-2 de Muse | Línea base: 157,6 a 271,2 med según configuración | Apache-2.0 (según base) |

## Limitaciones y advertencias

- Es un drafter, no un modelo conversacional: sin el objetivo Muse-Glimmer-1.5-30B no genera respuestas útiles.
- Los rendimientos publicados proceden únicamente de hardware Intel Arc Pro B70 con B-Line; el autor pide a la comunidad datos de otras GPU. La extrapolación a NVIDIA/AMD no está respaldada.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación independiente.
- El modo `--drafter-int4 1` y el repack QAT `g256` exigen configuraciones específicas (`XEN_MUSE_QAT_HEAD`, `XEN_MUSE_WIRE_I8`); usar valores distintos puede degradar o impedir la aceleración.
- Dependencia de una engine externa (B-Line), no respaldada por el fabricante del modelo base.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas o robustez del drafter; al ser sin pérdida, la calidad de salida depende del objetivo, pero la aceptación puede caer en dominios no representados en los 6.000 prompts de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero el repositorio es una copia safetensors-only de un repositorio upstream; los GGUF solo residen allí.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/savvadesogle/Muse-Glimmer-1.5-30B-DBlaze-P8
- Repositorio upstream (pesos GGUF): https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8
- Drafter DBlaze-P7: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
- Colección completa: https://huggingface.co/collections/nxtlvltech/muse-glimmer-15-30b-for-intel-arc-pro-b70-b-line-6b280d38faec90e5a11d77ab
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión INT4 del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Fichero de verificación de checksums: https://huggingface.co/savvadesogle/Muse-Glimmer-1.5-30B-DBlaze-P8/blob/main/SHA256SUMS
