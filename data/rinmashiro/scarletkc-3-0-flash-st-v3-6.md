# RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6

## Resumen

ScarletKc-3.0-Flash-ST-v3.6 es un ajuste fino (fine-tune) orientado a rol literario en chino, narrativa interactiva y uso con SillyTavern, desarrollado por el usuario RINMASHIRO a partir del modelo base ScarletKc/ScarletKc-3.0-Flash. El modelo hereda la arquitectura MoE dispersa Qwen4-35B-A3B, con 55,98B parametros totales y aproximadamente 3B parametros activos por token, lo que permite ejecutar un modelo de gran tamano con un coste de inferencia reducido.

El ajuste se ha realizado con un pipeline de dos etapas (SFT con LoRA de doble alcance y DPO anclado a referencias en eventos de divergencia) que modifica unicamente 220 matrices de atencion y de expertos compartidos, un 0,0290% de los parametros totales. Los 256 expertos MoE enrutados, las puertas del router, la tabla de embeddings PLE de 20,5B, el codificador de vision multimodal y la cabeza MTP permanecen congelados, de modo que 27 de las 33 shards safetensors son identicas byte a byte al checkpoint base.

Su relevancia radica en que ataca problemas concretos de los modelos de rol en produccion: prosa novelistica natural frente a cliches, disciplina anti-godmoding (no actuar ni decidir por el usuario), notas de direccion en chino compactas mediante etiquetas think con `reasoning_effort="high"`, y preservacion de recall en contextos largos de 10k a 19k tokens. Se distribuye en BF16 completo, en GGUF cuantizado y como adaptador LoRA PEFT independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Qwen4-35B-A3B), multimodal image-text-to-text |
| Parametros totales | 55,98B (incluye 20,5B de tabla PLE de 3-gramas) |
| Parametros activos | Aproximadamente 3B (variante A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (se mencionan pruebas de recall en 10k-19k tokens) |
| Tipos de cuantizacion | BF16 (repo principal), GGUF Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, mmproj-F16, mtp-Q8_0 |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, 113,7 GB) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) disperso con 256 expertos enrutados, una tabla Per-Layer Embedding (PLE) de 3-gramas de 20,5B parametros, un codificador de vision multimodal y una cabeza de prediccion multi-token (MTP). Sobre esa base, el ajuste aplica un LoRA de doble alcance en dos etapas: primero SFT supervisado y despues DPO anclado a referencias en eventos de divergencia. Solo se actualizan 220 matrices de atencion y de expertos compartidos, lo que equivale a 16,22M parametros sobre 55,98B (0,0290%).

El entrenamiento esta orientado a suprimir artefactos tipicos de la generacion creativa: negaciones contrastivas del tipo "no es X, sino Y", pausas mecanicas de cronometro, formato de guion con dos puntos y cliches fisicos melodramaticos. Tambien introduce control de esfuerzo de razonamiento nativo (`reasoning_effort` en valores `high` y `off`), de modo que en modo `high` el modelo emite notas de direccion internas en chino de 120 a 240 caracteres que planifican continuidad espacial, aislamiento epistemico y ritmo antes de redactar la prosa. El adaptador LoRA se publica por separado con rango r=16 y alpha=32 (unos 58 MB).

## Capacidades

- Generacion de texto creativo y prosa novelistica en chino, con control de estilo y supresion de cliches.
- Rol interactivo multi-turno para SillyTavern, con handoff limpio de turno y disciplina anti-godmoding.
- Razonamiento con modo thinking controlable (`reasoning_effort="high"` con notas de direccion en chino; `reasoning_effort="off"` para chat rapido sin razonamiento).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, codificador de vision congelado).
- Conversacion bilingue chino-ingles y soporte de japones.
- Escritura de codigo en Python, con precision mantenida segun la evaluacion del autor.
- Recall de hechos en contextos largos de 10k a 19k tokens en conversaciones multi-turno.
- Soporte de plantilla de chat con `apply_chat_template` y parametro `reasoning_effort`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Rol literario en SillyTavern: el modelo esta ajustado especificamente para este cliente, con notas de direccion en chino que se pliegan en el panel de razonamiento y no contaminan el historial de dialogo en turnos posteriores.
- Narrativa interactiva y ficcion colaborativa: la disciplina anti-godmoding evita que el modelo actue o decida por el usuario, lo que resulta adecuado para historias donde el jugador mantiene agencia total.
- Chat conversacional rapido: con `reasoning_effort="off"`, temperatura 0,7 y top_p 0,80, el modelo responde en 1024-2048 tokens sin fase de planificacion, util para atencion conversacional de baja latencia.
- Generacion de prosa larga con coherencia espacial: las notas internas de 120-240 caracteres planifican continuidad espacial y ritmo antes de redactar, lo que reduce inconsistencias en escenas extensas.
- Asistencia de escritura bilingue chino-ingles: mantiene conversacion en ingles y recall de hechos en contextos de 10k-19k tokens, adecuado para borradores y revision de textos.
- Evaluacion de calidad de rol y red teaming de estilos: el modelo sirve como referencia de prosa limpia (0,07 sustituciones por 1k caracteres en el conjunto de holdout sellado) para comparar otros fine-tunes.
- Despliegue con cuantizacion GGUF en entornos de consumo: las variantes Q4_K_S a Q8_0 permiten ejecutar el modelo en hardware mas modesto que el BF16 completo.

## Benchmarks y rendimiento

| Suite de evaluacion | Resultados clave |
|---|---|
| Revision ciega aleatorizada de literatura y rol (4 vias) | 3,75 / 5,00 (#1 en revision ciega; +0,32 frente a v3.5 y +0,83 frente a SFT); 3,92 / 5,00 en prosa pura (Handoff Agency 4,28; Integrity 4,20; Character Fidelity 3,98) |
| Rollouts de contexto largo e historial sucio (`st_sampling_4096`) | 0 etiquetas think sin cerrar, 0 `closed_empty`, 0 repeticiones de bloque de 4 lineas, 0/6 contaminaciones de menu en 6 turnos |
| Suite de graduacion en holdout sellado (`sealed8`, single-shot) | 0/24 etiquetas think sin cerrar, 0/24 `closed_empty`, 0/24 bucles de 4 lineas, 0/15 deriva de pensamiento en ingles, 3/3 chat en ingles, 3/3 recall de hechos, 0,07/1k de slop (0 negaciones contrastivas, 0 cliches de cronometro, 0 guiones largos en 14,9k caracteres no vistos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son evaluaciones internas del autor sobre calidad de prosa y rol, no comparables directamente con benchmarks academicos.

## Requisitos de hardware

- VRAM estimada en BF16: el repo ocupa 113,7 GB en 33 shards, por lo que la inferencia completa en BF16 requiere del orden de 112-120 GB de VRAM (no confirmado en la informacion disponible).
- VRAM estimada en GGUF: las variantes Q4_K_S y Q4_K_M reducen el peso a un rango aproximado de 20-35 GB, Q5_K_M y Q6_K a 35-50 GB y Q8_0 a 50-60 GB (estimaciones basadas en el tamano del modelo, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el BF16 completo encaja en configuraciones multi-GPU tipo A100 80 GB o H100 80 GB; las cuantizaciones GGUF de 4 bits pueden caber en una RTX 4090 de 24 GB solo si el peso real cae por debajo de ese umbral, dato no confirmado.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True` (ejemplo oficial), GGUF mediante llama.cpp u Ollama (variantes publicadas en el repo GGUF), y el adaptador LoRA PEFT sobre el base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v3.6 | 55,98B totales / ~3B activos (MoE) | No disponible (pruebas en 10k-19k) | Fine-tune de rol literario en chino sobre Qwen4-35B-A3B | Apache 2.0 | HF: BF16, GGUF y LoRA |
| ScarletKc/ScarletKc-3.0-Flash (base) | 55,98B totales / ~3B activos | No disponible | Modelo base del que deriva este fine-tune | No disponible | HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 55,98B totales / ~3B activos | No disponible | Variante sin censura sobre Qwen4-35B-A3B | No disponible | HF |
| Qwen/Qwen4-35B-A3B | 55,98B totales / ~3B activos | No disponible | Modelo fundacional multimodal MoE | No disponible | HF |

Los tres comparables comparten arquitectura y escala; la diferencia de ScarletKc-3.0-Flash-ST-v3.6 es el ajuste especifico para prosa literaria y SillyTavern con solo el 0,0290% de parametros modificados.

## Limitaciones y advertencias

- El ajuste esta especializado en chino y rol literario; su rendimiento fuera de ese dominio (tareas tecnicas generales, matematicas, codigo complejo) no esta evaluado en la informacion disponible.
- El modelo base procede de una variante "Uncensored" de Qwen4-35B-A3B, por lo que puede generar contenido sin los filtros de seguridad del modelo fundacional; se recomienda moderacion adicional en produccion.
- Riesgo de alucinacion no cuantificado; las evaluaciones publicadas miden calidad de prosa, no veracidad factual.
- La longitud de contexto oficial no aparece en la model card; las pruebas de recall se limitan a 10k-19k tokens.
- El uso de etiquetas think requiere activar el parseo en SillyTavern para que las notas internas no entren en el historial de dialogo; sin esa configuracion pueden degradar la coherencia multi-turno.
- El repo BF16 ocupa 113,7 GB, lo que exige hardware de gama alta o recurrir a las cuantizaciones GGUF.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- Aunque la licencia declarada es Apache 2.0, las licencias de los modelos base (ScarletKc/ScarletKc-3.0-Flash, OpenUncensored/Qwen4-35B-A3B-Uncensored y Qwen/Qwen4-35B-A3B) no se detallan en la informacion disponible y conviene verificarlas antes de uso comercial.

## Enlaces

- Repo principal (BF16): https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6
- GGUF cuantizado: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-GGUF
- Adaptador LoRA: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Base del modelo base (sin censura): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
