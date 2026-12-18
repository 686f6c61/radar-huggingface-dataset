# r0wdrunner/noxchai-flash-e2b-v1

## Resumen

NoxchAI-Flash-E2B v1.0 es un modelo de traduccion especializado en checheno, desarrollado por el usuario r0wdrunner a partir de `google/gemma-4-E2B-it`. Cubre las direcciones checheno (`ce`) hacia y desde ingles (`en`), aleman (`de`) y ruso (`ru`), es decir, seis direcciones de traduccion. El autor lo presenta como un traductor "ultra-ligero para edge" de 2,38 mil millones de parametros, con cuantizaciones GGUF de 1,495 GB (Q4_0-Exact) y 1,882 GB (Q5_K_M).

El modelo incorpora un vocabulario checheno especifico de 48.000 tokens (con 2.048 tokens BPE nativos y 340 tokens de la letra palochka `ӏ`), embeddings por capa (PLE) de 35 capas, destilacion white-box desde `r0wdrunner/chechen-gemma4-12b-v13` y on-policy GKD. Ademas incluye artefactos auxiliares: un "Omission Radar" bidireccional de 2 capas (5,29 MB, AUROC 0,9882) para detectar omisiones en la traduccion, un lexico morfosintactico checheno de 88.272 entradas y un drafter MTP Q8_0.

Su relevancia actual radica en que el checheno es un idioma de bajos recursos con escasa cobertura en modelos generales; este modelo demuestra que una destilacion quirurgica sobre un modelo base pequeno puede superar en limpieza gramatical a un modelo de 12B del mismo autor en pruebas ciegas, con licencia Apache 2.0 y despliegue en CPU. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma4ForCausalLM`), con 35 capas de Per-Layer Embeddings (PLE) |
| Parametros totales | 2,381B (2.381B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (valor usado en la configuracion de ejemplo con `llama-server -c 4096`; no se indica contexto maximo oficial) |
| Tipos de cuantizacion | BF16 (SafeTensors), Q4_0-Exact (con Q6_K en embeddings atados), Q5_K_M (con Q8_0 en embeddings), Q8_0 para el drafter MTP |
| Idiomas soportados | checheno (`ce`), ingles (`en`), aleman (`de`), ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y conserva su arquitectura de transformer decoder-only con 35 capas de Per-Layer Embeddings (PLE). La modificacion principal es un vocabulario checheno de 48.000 tokens que incluye 2.048 tokens BPE nativos y 340 tokens dedicados a la palochka `ӏ` (U+04CF), un caracter critico del alfabeto checheno que los tokenizadores generales suelen fragmentar. El entrenamiento combina destilacion white-box desde el modelo mayor `r0wdrunner/chechen-gemma4-12b-v13` con on-policy GKD (Generalized Knowledge Distillation).

La cuantizacion Q4_0-Exact se obtuvo mediante 600 pasos de QAT con fake-quant en grupos de 32, calibrado con imatrix, lo que segun el autor permite que Q4_0-Exact supere a Q5_K_M en +0,61 chrF++ en el conjunto WMT24++ de 72 frases. Se incluye tambien un drafter MTP (Multi-Token Prediction) de 4 capas y 26,72 MB en Q8_0, aunque el autor advierte que su decodificacion de flujo unico en CPU es actualmente mas lenta que la decodificacion base sin entrenamiento MTP acoplado a KV. El "Omission Radar" es una sonda bidireccional RoPE de 2 capas y 2,64M de parametros que detecta omisiones de palabras en la traduccion generada (AUROC 0,9882, recall del 97,1% con 8% de FPR).

## Capacidades

- Traduccion en seis direcciones: `ce↔en`, `ce↔de`, `ce↔ru`.
- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Prompt con etiquetas think desactivables (`enable_thinking=False` en el formato de prompt documentado).
- Deteccion de omisiones mediante el componente auxiliar Omission Radar.
- Normalizacion morfosintactica asistida por lexico externo (88.272 entradas, 56.789 de diccionario impreso y 31.483 de Govzalla).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Traduccion de documentacion oficial y administrativa entre ruso y checheno: el modelo maneja documentos humanos de varias frases (prueba SMOL-Doc Blind 17 con chrF++ de 39,22 en `ru→ce` y 37,03 en `ce→ru`), adecuado para contextos institucionales donde el ruso es la lengua vehiculo.
- Subtitulado y localizacion de contenido audiovisual al checheno: con latencia de 2,80 s para un lote de 6 parrafos en una NVIDIA L4 con vLLM BF16, es viable procesar transcripciones por lotes en pipelines de localizacion.
- Atencion al ciudadano en checheno en entornos con recursos limitados: la cuantizacion Q4_0-Exact ocupa 1,495 GB y corre en CPU (25,5 tok/s en 8 vCPU Xeon), lo que permite desplegarlo en VPS o portatiles sin GPU.
- Traduccion de literatura y textos divulgativos: la prueba Martha-6P Blind muestra 0 errores gramaticales con Q4_0-Exact y renderiza correctamente expresiones figuradas (por ejemplo, "йалсамани" para cielo figurado y "болх санна а ца хеташ" para "no parece ni trabajo").
- Control de calidad automatico de traducciones existentes: el Omission Radar (AUROC 0,9882) puede integrarse como filtro para detectar palabras omitidas en traducciones generadas o humanas antes de su publicacion.
- Investigacion en PLN para lenguas de bajos recursos: el lexico morfosintactico y el vocabulario checheno especializado sirven como base para experimentos de destilacion y evaluacion en un idioma con escasa cobertura en benchmarks estandar.
- Traduccion en el ambito sanitario o de emergencias entre aleman y checheno: la direccion `de→ce` alcanza chrF++ de 31,35 en WMT24++, suficiente para comunicaciones basicas en contextos donde no hay interpretes disponibles.

## Benchmarks y rendimiento

| Benchmark | Resultado BF16 greedy | Con pilares 1+2+3 | Notas |
|---|---:|---:|---|
| WMT24++ 600 (media 6 direcciones, chrF++) | 36,40 | no disponible | `en→ce` 32,20; `de→ce` 31,35; `ru→ce` 38,91; `ce→en` 37,51; `ce→de` 35,46; `ce→ru` 42,99 |
| SMOL-Doc Blind 17 documentos humanos | `ru→ce` 39,22; `en→ce` 35,31; `ce→ru` 37,03; `ce→en` 40,32 | no disponible | Documentos humanos no vistos |
| Blind 10 libros no vistos (600 frases) | 86,0% sin errores (95 errores) | no disponible | Supera al 12B v13.1 (85,67%, 101 errores) |
| INTENT_30 (intencion e idiomatismos) | 22/30 (23/30 morfologico), 1 error | 21/30 (22/30 morfologico), 0 errores / 0 fugas | Supera al 12B v13.1 (20/30) |
| OMIT_30 (anti-omision de palabras) | 16/30 (22/30 morfologico), 1 error | 17/30, 0 errores / 0 fugas (`rt_chrF++` 59,78) | Pilar 1 (lexico) + guardia Spotlight |
| Martha-6P Blind 6 parrafos | 1 error gramatical (BF16) | 0 errores gramaticales (Q4_0-Exact) | Renderiza correctamente expresiones figuradas |
| Paridad cuantizada (WMT24++ 72) | BF16: 36,71 | Q4_0-Exact: 35,23; Q5_K_M: 34,62 | Q4_0-Exact supera a Q5_K_M en +0,61 |

El autor indica que la evaluacion se realizo con "zero leakage" (0 coincidencias sobre 290.478 hashes de evaluacion).

## Requisitos de hardware

- VRAM estimada en BF16: no disponible de forma explicita; el modelo tiene 2,381B de parametros, lo que en BF16 supone aproximadamente 4,8 GB de pesos mas overhead de activaciones y KV cache.
- VRAM estimada en GGUF: 1,495 GB para Q4_0-Exact y 1,882 GB para Q5_K_M (tamanos de fichero).
- GPU recomendadas: el autor reporta vLLM BF16 en una NVIDIA L4 (24 GB) con 1.262,9 tok/s en lote de 64 y 2,80 s de latencia en un lote de 6 parrafos (7,14 s en secuencial).
- CPU: llama-server Q4_0-Exact en 8 vCPU x86 Xeon alcanza 25,5 tok/s y 18,53 s de latencia en Martha-6P, con `RssAnon` de 1.111 MB y `VmRSS` de 2.553 MB; en Q5_K_M, 19,4 tok/s, 23,22 s y `VmRSS` de 1.944 MB.
- Cabe en GPU de consumo: si, dado el tamano de los GGUF (1,5-1,9 GB), aunque el autor no documenta pruebas en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: vLLM y transformers (SafeTensors BF16), llama.cpp / llama-server (GGUF), endpoints compatibles (tag `endpoints_compatible`). Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: los valores medidos figuran en la tabla de rendimiento del autor (ver seccion de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoxchAI-Flash-E2B v1 | 2,381B | 4.096 tokens (uso documentado) | WMT24++ 36,40 chrF++; 86,0% sin errores en 600 frases | Apache 2.0 | Hugging Face (0 descargas) |
| NoxchAI-Flash-E4B v1 (hermano Pro) | 4,67B | no disponible | Mayor precision WMT24++ segun el autor (sin cifras en la informacion disponible) | Apache 2.0 | Hugging Face |
| chechen-gemma4-12b-v13 (profesor) | 12B | no disponible | 85,67% sin errores en 600 frases; INTENT_30 20/30 | no disponible | Hugging Face |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | no disponible para checheno en la informacion proporcionada | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en traduccion entre checheno y en/de/ru; no es un modelo de proposito general y su rendimiento en otras tareas no esta documentado.
- El autor advierte que la decodificacion con el drafter MTP es actualmente mas lenta en CPU que la decodificacion base sin entrenamiento MTP acoplado a KV.
- El contexto documentado en el ejemplo de despliegue es de 4.096 tokens; textos mas largos requieren troceado.
- La evaluacion cierra con 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.
- La licencia Apache 2.0 se hereda de `google/gemma-4-E2B-it` segun el autor, quien afirma que no contiene pesos de Qwen ni de Gemma-Terms-of-Use; conviene verificar esta afirmacion antes de uso comercial.
- El vocabulario y el lexico estan orientados a la ortografia chechena de 2020; textos con ortografia anterior pueden degradar la calidad.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El repositorio ocupa 22,5 GB, muy superior al tamano de los pesos del modelo, por lo que la descarga completa incluye artefactos auxiliares (lexico, radar, drafter).

## Enlaces

- Hugging Face: https://huggingface.co/r0wdrunner/noxchai-flash-e2b-v1
- Modelo hermano Pro: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo profesor: https://huggingface.co/r0wdrunner/chechen-gemma4-12b-v13
