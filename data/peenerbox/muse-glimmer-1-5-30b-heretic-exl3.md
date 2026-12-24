# peenerbox/Muse-Glimmer-1.5-30B-Heretic-exl3

## Resumen

Muse-Glimmer-1.5-30B-Heretic-exl3 es una cuantizacion EXL3 de 5,0 bits por peso (bpw) del modelo multimodal `synthetic0x/Muse-Glimmer-1.5-30B-Heretic`, publicada por el usuario peenerbox. El modelo original es una variante "Heretic" (ablacion de mecanismos de rechazo) de Muse Glimmer 1.5 30B con capacidades de vision (image-text-to-text) y soporte para ocho idiomas: ingles, aleman, frances, espanol, ruso, chino, japones y arabe.

La particularidad de esta publicacion es la preservacion de la torre de vision completa (ViT-G/14 de 50 capas, 1,8B de parametros) en BF16 sin cuantizar, manteniendo los pesos de texto en EXL3 a 5,0 bpw con `lm_head` a 6 bpw y decodificacion especulativa nativa DFlash-2 (K=11). El objetivo explicito del autor es evitar la desactivacion automatica de la vision que ocurre en `xe-serve` cuando la torre de vision viene cuantizada como `*.trellis`, y ofrecer un checkpoint que cabe en una unica GPU Intel Arc Pro B70 de 32 GB con cache KV INT4 de 512K tokens.

El modelo esta orientado a la comunidad de Intel Arc y `xe-serve`, con licencia Apache 2.0 y libreria exllamav3. Por su tamano cuantizado (21,69 GiB en disco) y su ventana de contexto extendida, resulta relevante para despliegues locales de vision-lenguaje con hardware de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer con 52 capas: 39 SWA con ventana de 2048 y 13 Global NoPE), mas torre de vision ViT-G/14 de 50 capas |
| Parametros totales | 11.642.962.816 (pesos cuantizados segun metadatos del Hub); el modelo base se denomina 30B; torre de vision de 1,8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 524.288 tokens con cache KV INT4 (256K con cache KV BF16) |
| Tipos de cuantizacion | EXL3-mul1 a 5,0 bpw (group_size=128), lm_head a 6 bpw, embeddings a 16 bits, torre de vision en BF16 sin cuantizar |
| Idiomas soportados | en, de, fr, es, ru, zh, ja, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3), revision `5.0bpw_h6_bf16vis` |

## Arquitectura y entrenamiento

La arquitectura `muse_glimmer` combina un transformer de 52 capas con atencion de ventana deslizante (SWA, ventana de 2048 tokens) en 39 capas y atencion global sin posicionamiento explicito (Global NoPE) en 13 capas. Esta mezcla de atencion local y global reduce el coste de la cache KV en contextos largos y permite sostener ventanas de cientos de miles de tokens. El modelo incorpora ademas una torre de vision ViT-G/14 de 50 capas (1,8B de parametros) que en esta cuantizacion se conserva integra en BF16, de modo que la capacidad de procesamiento de imagenes no se degrada.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni sobre el uso de RLHF o DPO en el modelo. El sufijo "Heretic" indica que el modelo base ha pasado por una ablacion destinada a eliminar mecanismos de rechazo (comportamiento "uncensored"), pero no se documentan los detalles tecnicos del procedimiento. La cuantizacion EXL3 se realizo con `exllamav3 v1.7.4` usando los parametros `-b 5.0 -hb 6 -vb 16 -eb 16 -cb mul1 -cr 125 -cc 4096`, con decodificacion especulativa nativa DFlash-2 (K=11) compatible con un drafter externo.

## Capacidades

- Generacion de texto conversacional en ocho idiomas (en, de, fr, es, ru, zh, ja, ar).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante la torre de vision ViT-G/14 conservada en BF16.
- Razonamiento visible (etiquetas think) segun los resultados de las pruebas del autor.
- Contexto largo: hasta 524.288 tokens con cache KV INT4, verificado con prueba de passkey NIAH (`NIAH_PASS = True` a 5.472 tokens de prefill).
- Decodificacion especulativa DFlash-2 (K=11) para acelerar la generacion con un drafter EXL3 de 5,0 bpw.
- Comportamiento sin restricciones de rechazo (variante Heretic, "uncensored").
- Soporte de tool calling y agentes: no disponible (no se documenta en la informacion proporcionada).

## Casos de uso

- Atencion al cliente multimodal en varios idiomas: el modelo admite conversaciones de imagen y texto y mantiene contexto de hasta 524K tokens, lo que permite arrastrar historiales largos y adjuntos de imagenes sin truncar.
- Analisis de documentos con imagenes en entornos con GPU Intel Arc: la torre de vision en BF16 y el contexto largo permiten procesar capturas, diagramas o paginas escaneadas junto a texto extenso en un unico prompt.
- Generacion de texto local en un solo equipo de 32 GB: el checkpoint ocupa 21,69 GiB en disco y cabe en una Arc Pro B70 con 512K de cache KV INT4, util para asistentes privados que no salen de la maquina.
- Decodificacion acelerada con drafter especulativo: el rendimiento de 116,56 tok/s en contexto largo y 64,08 tok/s en prosa corta lo hace adecuado para aplicaciones interactivas que necesitan baja latencia.
- Procesamiento multilingue en produccion: los ocho idiomas soportados permiten atender usuarios en ingles, aleman, frances, espanol, ruso, chino, japones y arabe con un solo modelo.
- Investigacion sobre alineacion y comportamiento sin censura: la variante Heretic permite estudiar casos donde los modelos base rechazan peticiones, con la advertencia de que no hay filtros de seguridad.
- Evaluacion de cuantizaciones EXL3: el checkpoint sirve como referencia reproducible para medir el impacto de 5 bpw en texto frente a torre de vision en BF16.

## Benchmarks y rendimiento

El autor publica metricas de rendimiento en una sola Intel Arc Pro B70 de 32 GB con `xe-serve v0.19.0` y DFlash-2 K=11:

| Prueba | Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | Resultado |
|---|---:|---:|---:|---|
| Prosa alemana corta | 169 | 638,9 (TTFT 264,5 ms) | 64,08 | Razonamiento limpio y fluidez en aleman |
| Prefill de contexto largo + passkey NIAH | 5.472 | 2.679,8 (TTFT 2,04 s) | 116,56 | NIAH_PASS = True |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,5 / 31,25 GiB en uso (pesos 19,66 GiB, cache KV INT4 2,30 GiB, vision 3,58 GiB) con 512K de contexto y DFlash-2 K=11.
- GPU recomendada: Intel Arc Pro B70 de 32 GB (una) o dos Arc Pro B70 (64 GB) con `--tp 2` para un ~1,7x mas de velocidad en decode y prefill.
- Hardware de conversion usado por el autor: NVIDIA RTX PRO 6000 de 96 GB para reproducir la cuantizacion con exllamav3 v1.7.4.
- CPU y memoria observadas en las pruebas: AMD Ryzen 7 3700X y 80 GB DDR4-3200.
- Cabe en GPU de consumo: no hay datos publicados para RTX 4090 u otras; el modelo cuantizado pesa 21,69 GiB, por lo que una GPU consumer de 24 GB podria ser justa con KV BF16 y no cabria con KV INT4 de 512K.
- Opciones de despliegue: `xe-serve v0.19.0+` (recomendado, con `--dflash` y `--kv-quant int4`) y ExLlamaV3 (libreria exllamav3). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: TTFT 264,5 ms en prefill de 169 tokens y 2,04 s con 5.472 tokens; decode de 64,08 a 116,56 tok/s segun longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peenerbox/Muse-Glimmer-1.5-30B-Heretic-exl3 | 11,64B (pesos cuantizados; base 30B) | 524K (KV INT4) | EXL3 5,0 bpw + vision BF16 | Apache 2.0 | Hugging Face |
| synthetic0x/Muse-Glimmer-1.5-30B-Heretic | 30B nominales (base) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| peenerbox/Amuse-Glummer-30B-v1-heretic-exl3 | 30B nominales (finetune de RP) | no disponible | EXL3 | no disponible | Hugging Face |
| SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw | 30B nominales (drafter) | no disponible | EXL3 5,0 bpw | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a estos modelos ni frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La variante Heretic elimina mecanismos de rechazo, por lo que no aplica filtros de seguridad y puede generar contenido inapropiado; el uso en produccion requiere moderacion externa.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de exactitud publicados.
- El contexto verificado en las pruebas es de 5.472 tokens (NIAH); aunque se anuncia soporte de 512K, no se publican evidencias de calidad a esa longitud.
- La cuantizacion EXL3 de 5,0 bpw introduce perdida de precision frente al BF16 original; el autor no publica comparativas de perplexidad.
- La licencia Apache 2.0 del repositorio no aclara las condiciones del modelo base ni de la ablacion Heretic; conviene revisar la licencia del modelo original antes de uso comercial.
- Dependencia de `xe-serve v0.19.0+` y ExLlamaV3: la vision se desactiva si la torre viene cuantizada en otras builds, y el soporte fuera de Intel Arc no esta documentado.
- El numero de parametros del Hub (11,64B) no coincide con el nombre comercial "30B"; la cifra corresponde a los tensores del checkpoint cuantizado y no a los parametros reales del modelo original.
- No se documenta soporte de tool calling ni de agentes, por lo que no se debe asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Muse-Glimmer-1.5-30B-Heretic-exl3
- Modelo base: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Drafter DFlash-2: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Finetune relacionado: https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-exl3
- Finetune relacionado (Heretic): https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-heretic-exl3
- Guia de conversion EXL3 de xe-serve: https://github.com/SergiioB/xe-serve/blob/main/docs/EXL3-CONVERSION-GUIDE.md
