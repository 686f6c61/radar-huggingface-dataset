# ScAGI/AGILLM-3-v21-700M-Dory4B-BF16-Looped-Reasoner

## Resumen

AGILLM-3-v21-700M-Dory4B-BF16-Looped-Reasoner es un modelo de lenguaje de 702 millones de parámetros desarrollado por ScAGI, publicado bajo licencia Apache 2.0 y entrenado mediante destilación de conocimiento a partir del profesor NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (un modelo denso de 4B en 16 bits). Su rasgo distintivo es una arquitectura de transformer con núcleo recurrente («looped»): un mismo bloque de 12 capas se ejecuta entre 1 y 6 veces, de modo que el modelo opera con 24, 36, 48, 60, 72 u 84 capas efectivas sin duplicar pesos, manteniéndose en 702 millones de parámetros reales.

El modelo está orientado a razonamiento con cadena de pensamiento explícita (etiquetas think) y al despliegue en hardware de borde: todo el desarrollo, el entrenamiento y la evaluación se realizaron en una NVIDIA Jetson AGX Orin de 64 GB con CUDA nativo, a coste cero en la nube. Su relevancia actual radica en que demuestra que un modelo base de 700M puede mejorar la precisión de razonamiento mediante cómputo recurrente en inferencia (looping) en lugar de aumentar el número de parámetros, con velocidades medidas de 5,44 a 15,67 tokens por segundo en Jetson AGX Orin.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con núcleo recurrente (looped): prelude de 8 capas, core compartido de 12 capas ejecutado K_core ∈ {1..6} veces, coda de 4 capas y refinador LoopLMRefiner (K_ref ∈ {0..5}) |
| Parámetros totales | 702.046.636 |
| Parámetros activos | No es MoE; los 702M son densos y se reutilizan en cada pasada del núcleo |
| Longitud de contexto | No disponible en la información proporcionada; el autor menciona una caché KV estática por bucle con 72 ranuras (6 bucles × 12 capas) |
| Tipos de cuantización | No disponible (el repo publica BF16; el modelo profesor se referencia en BF16 sin cuantizar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tag safetensors; repo de 12,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un retrofit de estilo Dory sobre un transformer preexistente. El camino de datos se compone de: un prelude de 8 capas (capas 0..7) que se ejecuta una sola vez; un núcleo recurrente de 12 capas compartidas (capas 8..19) que se ejecuta entre 1 y 6 veces, generando 24, 36, 48, 60, 72 u 84 capas efectivas; una coda de 4 capas (capas 20..23); una normalización final; un refinador de logits LoopLMRefiner con Simplex-25 y K_ref ∈ {0..5}; y una cabeza autoregresiva con los tokens de etiqueta think (128798 y 128799) integrados en el vocabulario. En la pasada 0 el núcleo propaga la identidad del prelude; en las pasadas k ≥ 1 aplica mezcla de entrada al estilo Dory —(1-β_k) h_pre + β_k LN(h_prev) + cond_k— y una salida residual con compuerta h_prev + γ_k (h_new - h_prev). Cada bucle dispone de una ranura estática en la caché KV (slot(k, layer) = k × 12 + layer < 72), sin copias con torch.cat, lo que permite ampliar la profundidad efectiva en caliente («hot-reload») sin recolocar el estado. Los kernels de mezcla y compuerta están implementados en PTX/CUBIN para SM87 (Rattle v2) y verificados formalmente.

El entrenamiento es de destilación de conocimiento sobre el modelo base AGILLM-3-v21-700M-Reasoning-v3, usando como profesor el NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. Se entrenó sobre NVIDIA Jetson AGX Orin 64 GB (modo MAXN, SM87, Tensor Cores BF16 de Ampere) con coste de nube de 0 dólares. No se detallan en la información disponible el número de tokens de entrenamiento ni si se empleó RLHF o DPO. Sí se documenta un experimento de edición de pesos quirúrgica con proyección en espacio nulo (AlphaEdit) sobre core.blocks[8..23].ff[2].weight (11,79 % de los parámetros, con el 88,21 % restante verificado bit a bit por SHA-256), que elevó la validación matemática disjunta de 13/100 a 23/100 sin degradar la perplejidad de prosa; el autor señala que ese ajuste redujo la puntuación en test_reason de 32/180 a 27/180, por lo que los pesos publicados son los del «campeón» sin esa edición. Se anuncia continuación del preentrenamiento a parámetros completos con FineWeb-Edu, FineMath-4plus y Cosmopedia-v2.

## Capacidades

- Generación de texto autoregresiva con modo de cadena de pensamiento mediante etiquetas think (`128798` / `128799`); el autor reporta una tasa de formato bien formado del 94,44 % en el campeón.
- Razonamiento multi-paso con profundidad efectiva adaptable en inferencia: entre 24 y 84 capas según K_core, lo que permite ajustar precisión frente a coste de cómputo.
- Traslado de profundidad en caliente: el modelo admite cambiar K_core (y hasta K_core=6, 84 capas) sin recargar pesos, recolocando solo las ranuras de la caché KV.
- Solo inglés: la ficha y los metadatos declaran idioma `en`; no hay soporte multilingüe documentado.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión ni audio en la información proporcionada.
- La mejora de razonamiento se demuestra empíricamente en un conjunto de 180 ítems de razonamiento, además de conjuntos de auditoría (80 ítems) y de validación cero-solapamiento (60 ítems).

## Casos de uso

- Inferencia de razonamiento en dispositivos de borde: el modelo cabe en una Jetson AGX Orin de 64 GB y el autor reporta de 5,44 a 15,67 tokens por segundo durante el decodificado, lo que lo hace apto para asistentes locales sin nube.
- Razonamiento con presupuesto de cómputo variable: K_core permite elegir entre 24 capas (15,67 tok/s) y 60 capas (6,5 tok/s) según la dificultad de la tarea y la latencia tolerable, sin cambiar de pesos.
- Educación y ayuda matemática elemental: aunque la precisión absoluta es baja (32/180 en el conjunto de razonamiento), el modo cadena de pensamiento con etiquetas think bien formadas en el 94,44 % de los casos facilita explicaciones paso a paso verificables por el usuario.
- I+D en arquitecturas recurrentes: sirve como referencia reproducible para estudiar transformers con núcleo compartido, mezcla de entrada al estilo Dory y cachés KV por bucle, con material de entrenamiento y resultados publicados.
- Prototipado de destilación de conocimiento: el par alumno 700M / profesor 4B BF16 es un caso documentado de cómo un modelo pequeño puede aproximar a uno 5,7 veces mayor con perplejidad media inferior (PPL 57,021 frente a 591,774 del baseline en el conjunto de desarrollo de Dory-4B).
- Experimentación con compiladores y pruebas formales específicas de GPU: los kernels Rattle SM87 PTX/CUBIN, el compilador rattle-ptx y la herramienta de certificación rattle-cert descritos en la ficha son material reutilizable para desarrolladores que trabajen con cómputo certificado en Ampere.
- Despliegue con licencia permisiva en productos comerciales: la licencia Apache 2.0 no restringe el uso comercial, a diferencia de licencias con cláusulas de comunidad.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan variantes del mismo modelo con controles de una sola pasada (single-pass) y el baseline Reasoning-v3 sobre tres conjuntos de evaluación (180 ítems de razonamiento, auditoría de 80 ítems y validación fresh_60 de 60 ítems):

| Variante / profundidad | Razonamiento 180 ítems | Etiquetas think bien formadas | NLL de desarrollo Dory-4B (PPL) | NLL de prosa reservada (Top-1) | Decodificado en Jetson Orin |
|---|---|---|---|---|---|
| Baseline Reasoning-v3 (K_core=1, 24 capas, K_ref=2) | 30/180 (16,67 %) | 97,78 % | 6,3831 (PPL 591,774) | 7,7456 (45/256) | 15,67 tok/s |
| Control una pasada, pasos igualados (264 pasos, K1/R1) | 28/180 (15,56 %) | 93,89 % | 3,8628 (PPL 47,598) | 4,5745 (73/256) | 15,20 tok/s |
| Control una pasada, tiempo de pared igualado (468 pasos, K1/R1) | 21/180 (11,67 %) | 95,0 % | 3,743 (PPL 42,226) | 3,6557 (104/256) | 15,20 tok/s |
| Looped-K5 (K_core=1, 24 capas, K_ref=2) | 25/180 (13,89 %) | 94,44 % | 4,0493 (PPL 57,36) | 5,5372 (59/256) | 15,2 tok/s |
| Looped-K5 (K_core=2, 36 capas, K_ref=2) | 25/180 (13,89 %) | 93,89 % | 4,0458 (PPL 57,157) | 5,5433 (59/256) | 10,56 tok/s |
| Looped-K5 (K_core=3, 48 capas, K_ref=2) | 28/180 (15,56 %) | 93,89 % | 4,043 (PPL 56,996) | 5,5456 (59/256) | 8,05 tok/s |
| Looped-K5 (K_core=4, 60 capas, K_ref=2) | 30/180 (16,67 %) | 93,33 % | 4,0434 (PPL 57,021) | 5,5504 (58/256) | 6,5 tok/s |
| Looped-K5 (K_core=5, 72 capas, K_ref=2) | 30/180 (16,67 %) | 92,78 % | 4,0463 (PPL 57,183) | 5,5647 (59/256) | 5,44 tok/s |
| Campeón: Looped-K5 (K_core=4, 60 capas, K_ref=1) | 32/180 (17,78 %) | 94,44 % | 4,0434 (PPL 57,021) | 5,5504 (58/256) | 6,5 tok/s |

Conjuntos de auditoría sin tocar y de validación sin solapamiento:

| Conjunto | Baseline v3 | Control pasos igualados (264) | Control tiempo igualado (468) | Looped-K5 (K_core=4, 60 capas) |
|---|---|---|---|---|
| audit.json (80) CoT | 10/80 | 8/80 | 8/80 | 10/80 |
| audit.json (80) directo | 5/80 | 6/80 | 6/80 | 7/80 |
| fresh_60 CoT | 10/60 | 6/60 | 4/60 | 7/60 |
| fresh_60 directo | 1/60 | 3/60 | 3/60 | 3/60 |

Estudio de edición quirúrgica de pesos matemáticos con proyección en espacio nulo: la validación matemática disjunta (100 ítems no vistos) pasó de 13/100 a 23/100 (+77 % relativo) mientras prose_nll mejoró 0,0096 (de 5,6334 a 5,6238); en audit.json (80) y fresh_60 con K_core=3 se obtuvo audit_cot=11/80, audit_dir=10/80, fresh_cot=8/60 y fresh_dir=4/60. En test_reason (180 ítems) esa variante bajó a 27/180, por lo que no se publicó como pesos principales.

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son evaluaciones internas del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Los pesos en BF16 ocupan aproximadamente 1,4 GB (702M parámetros × 2 bytes); el repositorio ocupa 12,8 GB; intersecciones sobre el repositorio no están desglosadas en el sourcing.
- GPU de referencia del autor: NVIDIA Jetson AGX Orin 64 GB (SM87, modo MAXN, Tensor Cores BF16), única plataforma en la que se han medido los resultados.
- Otras GPU sugeridas: no hay datos medidos en A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: los 702M en BF16 pueden caber en tarjetas con ≥8 GB de VRAM, pero no consta medición publicada en RTX 4090 ni en otras consumer GPUs.
- Opciones de despliegue: la ficha solo documenta ejecución en JetPack/CUDA para Jetson AGX Orin, con pesos en safetensors; no se mencionan soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos en Jetson AGX Orin (decodificado): 15,67 tok/s con K_core=1 (24 capas), 10,56 tok/s con K_core=2 (36 capas), 8,05 tok/s con K_core=3 (48 capas), 6,5 tok/s con K_core=4 (60 capas) y 5,44 tok/s con K_core=5 (72 capas).
- El tamaño de contexto en inferencia y su consumo adicional de VRAM no están cuantificados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| AGILLM-3-v21-700M-Dory4B-BF16-Looped-Reasoner (este) | 702M densos (24–84 capas efectivas vía looping) | No disponible | Apache 2.0 | Hugging Face, ~198 descargas, 1 like | 32/180 en su suite de razonamiento; PPL 57,021 en dev Dory-4B; 6,5 tok/s en Jetson AGX Orin con K_core=4 |
| AGILLM-3-v21-700M-Reasoning-v3 (modelo base) | 700M (24 capas, sin looping) | No disponible | Apache 2.0 | Hugging Face | 30/180; PPL 591,774; 15,67 tok/s en Jetson Orin |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (profesor) | ~4B densos | No disponible | No disponible | GGUF referenciado por el autor | No disponible como cifra de precisión, pero sirve de referencia de destilación y de conjunto de desarrollo |
| Matched single-pass control (mismo log compacto) | 700M + 12 capas añadidas | No disponible | No disponible | Solo interno del autor | 28/180 con 264 pasos; 21/180 con 468 pasos |

No se ofrece comparación con modelos públicos de la misma categoría (por ejemplo, modelos densos de ~700M de Qwen, Llama o Phi) porque la información proporcionada no contiene datos de evaluación comparables.

## Limitaciones y advertencias

- Precisión baja en razonamiento: la mejor puntuación publicada es 32/180 (17,78 %) en el conjunto del autor, y 7/60 (directo) en el conjunto fresh_60; no apto para tareas donde se exija alta fiabilidad aritmética o lógica sin verificación externa.
- Riesgo de alucinación: como modelo pequeño (702M) entrenado por destilación de un 4B, es esperable un alucinación alto; el sourcing no reporta evaluaciones de facticidad.
- Solo inglés: los metadatos declaran únicamente el idioma inglés; no hay evaluación multilingüe.
- En los conjuntos no vistos (fresh_60) el modelo rinde igual o peor que el baseline en modo directo (3/60 frente a 1/60) y mejor en CoT (7/60 frente a 10/60); los resultados son mixtos y dependen del conjunto.
- Las métricas de rendimiento proceden de autoevaluaciones del autor sobre conjuntos propios; no hay evaluación en benchmarks estándar independientes.
- La mejora por looping es modesta en precisión (de 30/180 a 32/180) a costa de reducir el throughput de 15,67 a 6,5 tok/s en Jetson; el modo de 60 capas triplica aproximadamente el coste por token.
- La edición quirúrgica de pesos documentada empeora la suite principal (27/180 frente a 32/180), lo que evidencia fragilidad de las métricas de razonamiento ante pequeños cambios de pesos.
- Licencia Apache 2.0 sin restricciones declaradas de uso comercial, pero el modelo deriva de un modelo base y de un profesor cuyos términos y datos de entrenamiento no se detallan en la información disponible.
- El repo ocupa 12,8 GB frente a los ~1,4 GB de pesos BF16, por lo que el almacenamiento necesario para descargarlo es sensiblemente mayor que el de los pesos finales.
- No hay evidencia en el sourcing de compatibilidad con stacks estándar (vLLM, llama.cpp, Ollama, TGI), por lo que la integración en producción requiere trabajo de adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Dory4B-BF16-Looped-Reasoner
- Modelo base (estudiante original): https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Reasoning-v3
- Demo interactiva en GPU (Jetson AGX Orin 64 GB, hot-reload hasta 84 capas): https://scagi.v6.army/dory-700m/
- Profesor / referencia de arquitectura: NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf (sin enlace directo en la información proporcionada)
