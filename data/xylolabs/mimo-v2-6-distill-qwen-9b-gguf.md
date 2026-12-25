# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF es la distribucion cuantizada en formato GGUF de MiMo-V2.6-Distill-Qwen-9B, un modelo de 9.000 millones de parametros orientado a tareas agenticas (codigo, ciberseguridad, automatizacion general y codificacion visual) desarrollado por Xiaomi MiMo mediante fine-tuning supervisado de Qwen3.5-9B sobre datos generados por MiMo. Esta version concreta ha sido producida por Xylolabs usando cuantizacion con matriz de importancia (imatrix) y publicada con licencia MIT.

El modelo resuelve el problema de desplegar un modelo agentico de 9B en hardware con memoria limitada sin renunciar a una calidad razonable: la repo incluye 10 variantes de cuantizacion entre Q2_K (3,92 GB) y Q8_0 (9,53 GB), con metricas de divergencia KL medidas frente a BF16 en WikiText-2, conversacion y texto reservado. La distribucion GGUF es directamente consumible por llama.cpp, Ollama y otros runtimes compatibles, y su repo ocupa 58,8 GB en total por agrupar todos los ficheros.

Su relevancia actual radica en que Xiaomi libera el checkpoint SFT como punto de partida para investigacion abierta en RL agentico, mientras Xylolabs ofrece una via practica de ejecucion local compatible con endpoints (tag `endpoints_compatible`) y con el esquema conversacional del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B (no se detalla en la informacion disponible) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base cuantizado) |
| Formato de pesos | GGUF (imatrix-quantized), mas tokenizer y plantilla de chat MiMo v2.6 |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B se obtiene por fine-tuning supervisado (SFT) de Qwen3.5-9B con datos generados por MiMo. La mezcla de datos SFT ponderada contiene 77.400 millones de tokens totales, de los cuales 27.200 millones son tokens que contribuyen a la perdida: 23.200 millones (29,9 %) de codigo, 11.000 millones (14,2 %) de ciberseguridad, 22.000 millones (28,5 %) de uso general y 21.200 millones (27,4 %) de dominio visual. El checkpoint incluye tokenizador propio y plantilla de chat MiMo v2.6, y en SGLang se sirve con el parser de razonamiento `mimo` y con la opcion `enable_thinking` del chat template.

La version GGUF de Xylolabs aplica cuantizacion k-quants e i-quants con calibracion imatrix, midiendo la divergencia KL frente a BF16 en tres conjuntos: WikiText-2, conversacion y texto reservado. Los datos muestran una degradacion controlada hasta Q4_K_M (KL medio 0,02690, 93,38 % de coincidencia Top-1) y un salto apreciable por debajo de 4,5 bits por peso (Q3_K_S llega a KL medio 0,18614 y 82,29 % Top-1), por lo que las variantes marcadas con asterisco estan pensadas solo para entornos con memoria muy limitada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito activable mediante `enable_thinking`, que expone el contenido de razonamiento en `reasoning_content`.
- Fine-tuning orientado a tareas agenticas: SWE (resolucion de incidencias sobre repositorios), automatizacion general, uso de terminal y herramientas.
- Ciberseguridad: el modelo base reporta mejoras notables en el benchmark interno MiMo Cyber (mini) frente a Qwen3.5-9B.
- Codificacion visual: incluye evaluacion especifica de codificacion visual (MiMo Visual Coding mini).
- Compatible con endpoints OpenAI (tag `endpoints_compatible`) y con el parser de razonamiento `mimo` de SGLang.
- Capacidad conversacional multi-turno declarada mediante el tag `conversational` y la plantilla de chat incluida.
- No hay informacion disponible sobre soporte explicito de tool calling, vision nativa, audio o cobertura multilingue detallada.

## Casos de uso

- Resolucion automatica de incidencias de software en repositorios: el modelo base obtiene 61,1 en SWE Verified y 44,6 en SWE Pro (avg@3), frente a 60,0 y 32,0 de Qwen3.5-9B, por lo que es util como agente de parcheo integrado en pipelines de CI.
- Asistentes de terminal y automatizacion de operaciones: con 37,1 frente a 27,0 en Terminal Bench 2.1, el modelo puede ejecutar tareas encadenadas en entornos de linea de comandos con supervision humana.
- Automatizacion de flujos de oficina y ofimatica: los resultados en OfficeQA (19,5 frente a 9,0) y JobBench (18,3 frente a 2,6) lo hacen adecuado para agentes que manipulan documentos y tareas administrativas en lotes.
- Orquestacion de herramientas en entornos controlados: 35,2 en Toolathlon-Verified y 30,3 en AutomationBench v1.0.6 lo posicionan como candidato para agentes multi-paso de baja criticidad, siempre con validacion de salidas.
- Auditoria de codigo y tareas de seguridad ofensiva/defensiva de investigacion: el 31,3 en MiMo Cyber (mini) frente a 5,7 del modelo base indica una especializacion util para analisis estatico asistido, en entornos aislados.
- Generacion de codigo en produccion sobre GPU de consumo: con la variante Q4_K_M (5,68 GB) el modelo cabe en GPUs de 8-12 GB y puede servirse con llama.cpp en un portatil o workstation para autocompletado y refactorizacion asistida.
- Despliegue en entornos sin conexion o con privacidad estricta: los GGUF se ejecutan con llama-cli directamente desde el Hub (`llama-cli -hf Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF:Q4_K_M`) o con Ollama, adecuado para analisis de datos internos sin salida a la nube.
- Punto de partida para investigacion en RL agentico: Xiaomi publica este checkpoint SFT explicitamente como base para investigacion abierta en refuerzo sobre tareas agenticas.

## Benchmarks y rendimiento

Evaluacion del checkpoint SFT publicada en el informe tecnico MiMo-V2.6 (dominios y metricas):

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---:|---:|---:|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

Los cinco benchmarks marcados como "(mini)" son conjuntos de evaluacion internos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

Fidelidad de las cuantizaciones GGUF frente a BF16 (medida en GPU NVIDIA CUDA con llama.cpp b13270, `-ngl 99`):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,00364 | 0,00200 | 0,00162 | 0,00242 | 98,25 % |
| Q6_K | 7,36 GB | 0,00932 | 0,00445 | 0,00479 | 0,00619 | 96,97 % |
| Q5_K_M | 6,49 GB | 0,01089 | 0,00715 | 0,00878 | 0,00894 | 95,95 % |
| Q5_K_S | 6,31 GB | 0,01335 | 0,00839 | 0,01025 | 0,01066 | 95,68 % |
| Q4_K_M | 5,68 GB | 0,02819 | 0,02576 | 0,02675 | 0,02690 | 93,38 % |
| Q4_K_S | 5,36 GB | 0,03180 | 0,02926 | 0,03014 | 0,03040 | 92,85 % |
| IQ4_XS | 5,26 GB | 0,04318 | 0,03019 | 0,03797 | 0,03712 | 92,29 % |
| Q3_K_M | 4,68 GB | 0,12275 | 0,09863 | 0,10798 | 0,10978 | 86,50 % |
| Q3_K_S | 4,26 GB | 0,19613 | 0,17566 | 0,18663 | 0,18614 | 82,29 % |
| Q2_K | 3,92 GB | 0,27284 | 0,21752 | 0,25297 | 0,24778 | 79,52 % |

## Requisitos de hardware

- El peso de los ficheros oscila entre 3,92 GB (Q2_K) y 9,53 GB (Q8_0); la VRAM necesaria debe sumar al peso el espacio de la cache KV, que depende de la longitud de contexto (no disponible).
- GPU de consumo: Q4_K_M (5,68 GB) entra holgadamente en RTX 4090 (24 GB), RTX 4080 (16 GB) y con puerto de 12 GB en RTX 3060; Q3_K_M (4,68 GB) y Q2_K (3,92 GB) estan pensados para tarjetas de 6-8 GB o incluso iGPU con memoria unificada suficiente.
- GPU de datacenter: caben en A100, H100, L4, L40S y A10G sin problema; en estos casos conviene usar Q8_0 o Q6_K para maximizar la fidelidad.
- Se puede activar el volcado completo de capas a GPU (`-ngl 99`) en llama.cpp, segun la metodologia de medida del autor.
- Despliegue: llama.cpp (`llama-cli -hf ...`, `llama-server`), Ollama y cualquier runtime que consuma GGUF; el modelo base se sirve con SGLang (build reciente con soporte Qwen3.5) usando `--reasoning-parser mimo`.
- Latencia y throughput: no disponibles; el autor no publica cifras de tok/s, solo metricas de calidad y tamano de fichero medidos en GPU NVIDIA CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-GGUF | 8,95B | no disponible | SWE Pro 44,6 (avg@3), Terminal Bench 2.1 37,1 | MIT | GGUF en Hugging Face, servible en llama.cpp/Ollama |
| Qwen3.5-9B | 9B | no disponible | SWE Verified 60,0 (avg@3), Terminal Bench 2.1 27,0 | no disponible | Peso completo en Hugging Face |
| MiMo-V2.6-Distill-Qwen-9B (BF16) | 8,95B | no disponible | Mismos valores que la version GGUF, sin perdida de cuantizacion | MIT | Checkpoint SFT en Hugging Face, servible con SGLang |

En tareas agenticas el modelo supera a su base Qwen3.5-9B en todos los benchmarks publicados, con las mayores ganancias en MiMo Code (mini) (+32,1), MiMo Cyber (mini) (+25,6) y MiMo General (mini) (+33,7). No hay informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, Q3_K_S, Q2_K) degradan notablemente la fidelidad; Q3_K_S cae a 82,29 % de coincidencia Top-1 y Q2_K a 79,52 %, por lo que no se recomiendan para tareas agenticas con decisiones criticas.
- Los benchmarks internos (marcados "(mini)") no son reproducibles fuera del equipo de MiMo y pueden sobreestimar el rendimiento en entornos reales.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; el uso agentico con ejecucion de comandos o edicion de codigo requiere supervision y validacion de acciones.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide dimensionar la VRAM necesaria para contextos largos.
- Se recomienda activar `enable_thinking` cuando se requiera razonamiento explicito; el comportamiento sin ese parametro no esta documentado en la ficha.
- El modelo esta especializado en ciberseguridad ofensiva/defensiva; su uso debe restringirse a entornos autorizados y aislados.
- La licencia MIT se hereda del checkpoint base cuantizado; el autor de la cuantizacion incluye `LICENSE` y `NOTICE` en la repo, que conviene revisar antes de un uso comercial.

## Enlaces

- Repo GGUF: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Qwen3.5-9B (base del fine-tuning): https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
