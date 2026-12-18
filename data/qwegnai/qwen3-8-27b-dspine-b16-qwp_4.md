# qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4

## Resumen

Qwen3.8-27B-DSpine-b16-QWP_4 es un paquete de pesos cuantizado publicado por el usuario qwegnai, derivado del modelo base tencent/Qwen3.8-27B-DSpine-b16. No es un modelo generativo generalista: se trata de un drafter de decodificacion especulativa de 2,03 mil millones de parametros que acelera la inferencia de Qwen3.8-27B dentro del motor Qwegn, un runtime en Swift y Metal 4 para Apple Silicon.

El modelo emplea una arquitectura DSpine block-causal de 5 capas con bloques de 16 tokens (hasta 15 borradores por ronda), fusion de estados ocultos de las capas [1, 16, 31, 46, 61] del modelo objetivo, atencion GQA 32Q/8KV con ventana deslizante de 8.192 tokens y un puente de codigo de prefijo seleccionado de rango 512. Su relevancia radica en que sostiene tasas de aceptacion altas en horizontes largos de borrado, alcanzando hasta 148,0 tok/s en un Apple M5 Max con paridad greedy bit-exacta del 100 % frente a la decodificacion serial del objetivo.

El paquete ocupa 1,56 GiB en formato propietario QWP1 (cuantizacion HQ4_G32_M5 + BF16, 6,61 bits por parametro) y solo carga en Qwegn v0.52.1 o superior. No es un checkpoint safetensors, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpine block-causal de 5 capas (drafter), block_size = 16, GQA 32Q/8KV, head_dim = 128, SwiGLU con intermedio 17.408, ventana deslizante de 8.192 tokens |
| Parametros totales | 2,03 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de ventana deslizante en el drafter (max_position_embeddings = 262.144); genera bloques B = 2..16 para el modelo objetivo |
| Tipos de cuantizacion | HQ4_G32_M5 + BF16 (6,61 bits por parametro); el modelo objetivo Qwen3.8-27B-QWP_4 usa QWP_4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El drafter DSpine (arXiv:2609.36173) se diferencia de los drafters de difusion de bloque no causales en que propaga las representaciones del predecesor predicho entre posiciones adyacentes del borrador conforme avanza la profundidad, lo que mantiene una aceptacion alta hasta bloques de 16 tokens (D = 15 borradores por ronda). La arquitectura consta de cinco subsistemas: fusion de caracteristicas de 5 capas del objetivo (5 x 5.120 a 5.120 mediante fc.weight + hidden_norm), decodificador GQA de 5 capas con ventana deslizante de 8.192 tokens, puente de codigo de prefijo seleccionado (codebook de 248.320 x 1.024 en BF16 con rango 512 y recurrencia con compuerta), cola de refinamiento exact-sender con tabla de puntuaciones serial topK = 16 (first_exact = 4) ejecutada integramente en GPU, y verificacion en el objetivo para M <= 16 con rollback Gated-DeltaNet mediante QWGDNReplayCheckpoint de 16 filas.

La ejecucion en Qwegn Metal 4 utiliza dispatches emparejados de filas HQ4/AQ4 en dos mitades balanceadas (c0, c1) y kernels especificos (qwg_dspine_bridge_state, qwg_dspine_bridge_write_add, qwg_dspine_refine_code_to_msg, qwg_dspine_refine_write, qwg_dspine_refine_scores, qwg_dspine_refine_chain). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Qwen3.8-27B en el motor Qwegn.
- Verificacion en el modelo objetivo con bloques de B = 2..16 y hasta D = 15 borradores por ronda.
- Paridad greedy bit-exacta del 100 % (identidad SHA-256 del flujo de tokens) frente a la decodificacion serial del objetivo para B = 6..16.
- Verificacion estocastica multi-ronda exacta en GPU.
- Refinamiento exact-sender de segunda pasada con topK = 16 completamente en GPU.
- Rollback Gated-DeltaNet para gestionar verificaciones rechazadas sin perdida de estado.
- Aceleracion de prefilling y decodificacion en contextos largos (perfil LSA de 64K a 1M en el objetivo).
- No se documentan capacidades de vision, audio, tool calling ni agentes propias del drafter; estas residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: el drafter se combina con Qwen3.8-27B-QWP_4 en Qwegn para elevar la decodificacion de 32,1-32,9 tok/s en serial a 100,5 tok/s de media geometrica con B = 6 y hasta 148,0 tok/s en pico con B = 8-16, manteniendo paridad greedy bit-exacta.
- Servidores de generacion de texto de baja latencia: el perfil de servidor con streaming alcanza 144,1 tok/s, adecuado para endpoints interactivos desplegados en equipos Apple M5 Max con 128 GB de memoria unificada.
- Generacion de codigo asistida en local: con B = 6 y --mtp-drafts 5 se miden 93,9 tok/s en codigo algoritmico (2,86x serial) y 75/100 en Code-100 (44/50 HumanEval, 31/50 MBPP), util para autocompletado en IDE sin salida a la nube.
- Redaccion tecnica de documentos largos: 83,3 tok/s en prosa tecnica (2,54x serial) con ventana deslizante de 8.192 tokens en el drafter y contexto objetivo de hasta 262.144 posiciones, apropiado para resumenes y edicion de informes extensos.
- Flujos agenticos multi-paso: el perfil agentic reporta 76/88 (86,4 %) con 291/291 en la suite de conformidad de API y 100 % en capacidad y fidelidad, adecuado para pipelines de agentes que encadenan llamadas a herramientas sobre el modelo objetivo.
- Prefill de contextos muy largos: el perfil de prefill alcanza 1.043 tok/s a 4K y 2,23M-2,33M tok/s en cache caliente a 65,5K, util para analisis de repositorios o documentos extensos con TTFT caliente de 7-29,3 ms.
- Evaluacion comparativa de decodificacion especulativa: el paquete sirve como referencia reproducible para medir tasas de aceptacion y aceleracion frente a decodificacion serial en M5 Max.

## Benchmarks y rendimiento

Datos medidos en Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU de 40 nucleos, 585 GB/s), macOS 26+, llmprobe v0.6.16-v0.6.17, --kv-mode q4 --temperature 0, contra el objetivo qwegnai/Qwen3.8-27B-QWP_4.

| Metrica | Resultado |
|---|---|
| Decodificacion serial del objetivo (baseline) | 32,1-32,9 tok/s |
| Decodificacion especulativa, pico (B = 8-16) | 148,0 tok/s (144,1 tok/s en servidor; 134,5 tok/s con B = 8 en v0.14; 4,19x serial; tau = 7,47 tok/ronda; 92,4 % de aceptacion) |
| Decodificacion especulativa, por defecto (B = 6, --mtp-drafts 5, media geometrica de 3 cargas) | 100,5 tok/s (3,09x serial) |
| Codigo algoritmico (B = 6) | 93,9 tok/s (2,86x) |
| Prosa tecnica (B = 6) | 83,3 tok/s (2,54x) |
| Horizonte maximo de bloque (B = 16, --mtp-drafts 15) | 106,2-118,5 tok/s (tau = 10,58-12,70 tok/ronda; Split-KV/NAX attention + refinamiento estocastico en GPU; 0 allocs estables; 100 % SHA-256 exacto) |
| Prefill / TTFT frio / TTFT con cache caliente | 1.043 tok/s a 4K (801 en servidor; 850-914 a 10K-64K) / 94 ms / 7-29,3 ms (2,23M-2,33M tok/s a 65,5K) |
| Conformidad, capacidad, agentic y Code-100 (v0.28.0) | 291/291 (100 %) API; 100 % capacidad y fidelidad; 76/88 (86,4 %) agentic; 75/100 Code-100 (44/50 = 88 % HumanEval, 31/50 MBPP); cache 157,5x (1.890 -> 12 ms) |
| Paridad greedy frente al objetivo serial (B = 6..16) | 100 % bit-exacta (identidad SHA-256 del flujo de tokens) |

## Requisitos de hardware

- VRAM estimada para el drafter: 1,56 GiB de peso empaquetado en QWP1 (6,61 bits/parametro); el consumo real depende tambien del modelo objetivo Qwen3.8-27B-QWP_4 y de la cache KV en modo q4.
- GPU recomendadas: Apple M5 Max (Mac17,6, 128 GB de memoria unificada, 40 nucleos de GPU, 585 GB/s) es la plataforma de referencia; el runtime exige Apple Silicon con Metal 4 y macOS 26+.
- No cabe en GPUs consumer NVIDIA o AMD: el contenedor QWP1 solo carga en el motor Qwegn, que es un runtime Swift + Metal 4 para Apple Silicon.
- Opciones de despliegue: exclusivamente Qwegn v0.52.1 o superior (CLI y servidor con streaming). No hay soporte para vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: decodificacion especulativa de 100,5 tok/s (B = 6) y hasta 148,0 tok/s (B = 8-16); TTFT frio de 94 ms y caliente de 7-29,3 ms; prefill de 1.043 tok/s a 4K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DSpine-b16-QWP_4 (este) | 2,03 B (drafter) | 8.192 en drafter; 262.144 max_position_embeddings | 100,5 tok/s geomean y 148,0 tok/s pico en M5 Max con objetivo QWP_4 | Apache 2.0 | Solo Qwegn (QWP1) |
| tencent/Qwen3.8-27B-DSpine-b16 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| qwegnai/Qwen3.8-27B-QWP_4 | 27 B (objetivo) | Hasta 262.144 posiciones; LSA/sparse attention | 32,1-32,9 tok/s serial en M5 Max | Apache 2.0 | Solo Qwegn (QWP1) |

No se dispone de datos publicados sobre otros drafters de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete usa el contenedor propietario QWP1 y solo carga en Qwegn v0.52.1 o superior; no es compatible con safetensors, GGUF ni MLX, lo que impide su uso en stacks habituales de inferencia.
- Requiere Apple Silicon con Metal 4 y macOS 26+; no funciona en GPUs NVIDIA, AMD ni en CPU.
- Es un drafter, no un modelo de generacion autonomo: necesita el modelo objetivo Qwen3.8-27B-QWP_4 para producir texto final.
- Los resultados de rendimiento dependen del dominio del prompt, del tamano de bloque y de las condiciones termicas; las cifras de 148,0 tok/s corresponden a picos medidos en M5 Max con 128 GB.
- El drafter tiene una ventana deslizante de 8.192 tokens; el contexto largo (hasta 262.144) lo gestiona el objetivo, no el drafter.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni composicion del dataset de entrenamiento.
- No se documentan idiomas soportados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Qwegn debe verificarse por separado.
- El repositorio tiene 129 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Modelo objetivo: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Paper DSpine: https://arxiv.org/abs/2609.36173
