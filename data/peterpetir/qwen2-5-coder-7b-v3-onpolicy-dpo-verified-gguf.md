# PeterPetir/Qwen2.5-Coder-7B-v3-OnPolicy-DPO-Verified-GGUF

## Resumen
Qwen2.5-Coder-7B-v3-OnPolicy-DPO-Verified-GGUF es una cuantización GGUF Q4_K_M de un fine-tuning del modelo base Qwen/Qwen2.5-Coder-7B-Instruct (7.6B parámetros), publicado por el autor PeterPetir. El modelo se ha entrenado mediante QLoRA 4-bit seguido de SFT de replay y DPO on-policy (TRL DPOTrainer, beta 0.1, lr 5e-6), con destilación de un modelo profesor identificado como DeepSeek v4.1 Flash y verificación estricta de aserciones en Python y SQL. El objetivo declarado es un asistente de programación local que funcione íntegramente en CPU sin GPU, en un portátil con 8 GB de RAM.

El autor lo presenta como una prueba de concepto (PoC) que combina el GGUF con un CLI agente en Rust llamado `rusdi`, que aplica test-time compute con auto-verificación y cinco herramientas locales. Según la model card, la puntuación en una batería local de 6 tareas pasa de 4/6 (66,7%) con el GGUF solo a 6/6 (100%) con `rusdi`. Es relevante para desarrolladores que necesitan inferencia de código en hardware muy limitado, sin GPU y con cuantización agresiva.

El repositorio ocupa 8.1 GB e incluye el GGUF Q4_K_M (4.36 GiB), un adaptador LoRA (`dpo_adapter/`), un `Modelfile` para Ollama y el binario `rusdi`. La licencia es Apache 2.0 y los idiomas declarados son indonesio (id) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (Transformer, 28 capas, 339 tensores matriciales) |
| Parametros totales | 7.6B (según la model card; el recuento del Hub no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 nativo; 4.096 recomendado en portátil con 8 GB de RAM y KV q8_0 |
| Tipos de cuantizacion | Q4_K_M (4.36 GiB); F16 intermedio (15.2 GB) durante el merge |
| Idiomas soportados | id, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M), safetensors (adaptador LoRA `dpo_adapter/`) |

Datos adicionales de arquitectura extraídos del header GGUF v3: dimensión de embedding 3584, FFN 18944, 28 cabezas Q y 4 cabezas KV (Grouped-Query Attention), tokenizer BPE con 152.064 tokens (151.387 merges, eos=151645, bos=151643).

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer Qwen2 de 28 capas con GQA (28 cabezas Q, 4 KV) y tokenizer BPE de 152k tokens. El fine-tuning se realizó con QLoRA 4-bit (r=16, alpha=32) sobre 196 matrices (q/k/v/o/gate/up/down_proj), seguido de un Replay-SFT y de DPO on-policy verdadero con TRL DPOTrainer (beta=0.1, lr=5e-6). La destilación usa como profesor DeepSeek v4.1 Flash.

El autor describe tres iteraciones de entrenamiento (v1, v2, v3). La v3 incorpora un banco de 250 preguntas verificadas en cinco dominios (physics_3d: 50, debug_traceback: 50, algo_ds: 50, data_sql_api: 45, tool_calling: 55) con un verificador estricto de aserciones (comprueba valores físicos como z_pos(0)==h0 y z_pos(t_impact)<=0.1, blit=False, tests unitarios de Python/SQL y anti-repetición de bugs). La generación on-policy se hizo en Colab T4 con batch=4, capturando fallos reales del modelo 7B (aproximadamente 37,5% de fallos) para construir pares `rejected` reales; el profesor genera `chosen` con reintentos automáticos hasta 3 veces hasta superar el verificador. El merge se hizo por shards (196/196 matrices LoRA) para ahorrar RAM, pasando por F16 (15.2 GB) y finalmente a Q4_K_M (4.36 GiB).

## Capacidades
- Generación de código Python y SQL, con énfasis en scripts ejecutables y verificables.
- Depuración de tracebacks y corrección de errores a partir de mensajes de error.
- Razonamiento multi-paso y tool calling con argumentos JSON (el autor menciona cinco herramientas locales en `rusdi`).
- Capacidades de agente con test-time compute mediante el CLI `rusdi` (auto-verificación en bucle cerrado).
- Generación de código para animaciones 3D con matplotlib y simulaciones físicas (validado en el banco de pruebas del autor).
- Soporte multilingüe limitado a indonesio e inglés según la model card.
- Compatible con endpoints y pipeline de text-generation; conversacional.

## Casos de uso
- Asistente de programación local sin GPU: el GGUF Q4_K_M (4.36 GiB) cabe en un portátil con 8 GB de RAM y se ejecuta con llama.cpp o `rusdi` en CPU, ideal para entornos sin acelerador.
- Generación y verificación de scripts Python en pipelines de datos: el modelo produce código con aserciones y el CLI `rusdi` aplica auto-verificación, reduciendo errores antes de ejecutar en producción.
- Depuración automática de tracebacks: el fine-tuning incluye 50 casos de debug_traceback, por lo que el modelo puede recibir un error y proponer una corrección concreta.
- Consultas y scripts SQL sobre SQLite: el banco incluye 45 casos de data_sql_api con tests unitarios, útil para generar migraciones o consultas verificables.
- Tool calling en agentes locales: el modelo emite argumentos JSON para herramientas; integrado en `rusdi` permite cadenas de acciones con verificación intermedia.
- Simulaciones físicas y visualizaciones con matplotlib: los 50 casos de physics_3d validan condiciones como posición inicial y tiempo de impacto, útil para generar animaciones correctas sin revisión manual.
- Prototipado educativo en indonesio e inglés: el soporte de ambos idiomas permite explicar código y generar ejemplos en esos idiomas.

## Benchmarks y rendimiento
La model card incluye una tabla de benchmark local ejecutada en CPU (Intel Core i5-1135G7, 4 núcleos, AVX-512, RAM 7.6 GiB, 0 GPU). Los datos disponibles en la información proporcionada son parciales: se menciona la evolución v1 → v2 → v3 y el resultado global de 4/6 (66,7%) con el GGUF solo frente a 6/6 (100%) con `rusdi`. La tabla detallada por tarea no está completa en el extracto disponible.

| Prueba | v1 (GGUF solo) | v3 (GGUF + rusdi) |
|---|---|---|
| Batería local de 6 tareas | 4/6 (66,7%) | 6/6 (100%) |

Otros datos citados: velocidad media de 5.73 t/s en v2; en v3 se reporta que aproximadamente el 37,5% de las generaciones del modelo 7B fallaban el verificador antes del DPO on-policy. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 0 GB (diseñado para CPU-only). El GGUF Q4_K_M ocupa 4.36 GiB en disco y requiere aproximadamente 5-6 GB de RAM en inferencia.
- GPU recomendadas: no aplica para el objetivo declarado; el entrenamiento on-policy se realizó en Colab T4.
- Cabe en consumer GPU: sí, en cualquier GPU con 6 GB o más de VRAM (por ejemplo RTX 3060, RTX 4060), aunque el diseño apunta a CPU.
- Cabe en CPU: sí, validado en Intel Core i5-1135G7 con 7.6 GiB de RAM y AVX-512.
- Opciones de despliegue: llama.cpp (`llama-server`), `rusdi` CLI, Ollama (Modelfile incluido), LM Studio.
- Latencia y throughput: 5.73 t/s reportado en la iteración v2 sobre el hardware de prueba; el contexto recomendado en ese equipo es 4.096 tokens con KV q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-7B-v3-OnPolicy-DPO-Verified-GGUF | 7.6B | 32.768 nativo / 4.096 recomendado | apache-2.0 | GGUF en Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7.6B | 32.768 | apache-2.0 | Hugging Face, ampliamente disponible |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible |

El autor compara su resultado con Qwen4-35B-A3B (MoE de 35B) afirmando una experiencia de coding cercana al 85-90% con un tamaño 7,6 veces menor (4.36 GiB frente a 33.59 GiB), pero se trata de una comparación cualitativa del autor, no de un benchmark estándar. No hay datos de benchmarks públicos comparativos en la información disponible.

## Limitaciones y advertencias
- Modelo derivado de Qwen2.5-Coder-7B-Instruct estándar, no uncensored/abliterated; mantiene los sesgos y filtros del base.
- Riesgo de alucinación en código: el autor documenta fallos reales en v1 y v2 (crashes en matplotlib, bugs de física, repetición de código), corregidos solo parcialmente con el verificador y `rusdi`.
- Los benchmarks son locales y autoinformados por el autor, con 0 descargas y 0 likes en el Hub; no hay validación independiente.
- Idiomas limitados a indonesio e inglés; el rendimiento en castellano no está documentado.
- Contexto práctico reducido a 4.096 tokens en el hardware de referencia (8 GB RAM), muy por debajo del nativo de 32.768.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor (DeepSeek v4.1 Flash) imponen sus propias condiciones; conviene revisar la licencia del modelo profesor antes de uso comercial.
- El recuento de parámetros del Hub no está verificado; el tamaño de 7.6B proviene de la model card.
- Dependencia de `rusdi` para alcanzar el 100% reportado: sin el CLI, el rendimiento cae a 66,7% en la batería local.
- Fecha de creación del repositorio (2026-12-29) y nomenclatura del profesor ("DeepSeek v4.1 Flash") no son verificables con la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/PeterPetir/Qwen2.5-Coder-7B-v3-OnPolicy-DPO-Verified-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del proyecto: https://github.com/peterpetir123/qwen2.5-coder-7b-onpolicy-dpo-verified
- Script de benchmark local: https://github.com/peterpetir123/qwen2.5-coder-7b-onpolicy-dpo-verified/blob/main/scripts/bench_local_6tasks.py
- Script de benchmark sin truncar: https://github.com/peterpetir123/qwen2.5-coder-7b-onpolicy-dpo-verified/blob/main/scripts/bench_untruncated_t3_t4_t5.py
- Proyecto previo Qwen4-35B-A3B: https://github.com/peterpetir123/qwen4-35b-a3b-deepseek-distill-dpo
- Portfolio del autor: https://peterpetir123.github.io
