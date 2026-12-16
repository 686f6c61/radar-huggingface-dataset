# qwegnai/Qwen3.8-27B-DSpine-b16-hq4g32

## Resumen

Qwen3.8-27B-DSpine-b16-hq4g32 es un paquete de pesos cuantizados publicado por el usuario `qwegnai` para el motor de inferencia Qwegn (runtime en Swift + Metal 4 para Apple Silicon). No es un modelo generativo completo, sino un *drafter* de decodificacion especulativa de 2,03 B de parametros y 1,56 GiB que acelera la decodificacion del modelo objetivo `Qwen3.8-27B` (distribuido como `qwegnai/Qwen3.8-27B-QWP_4`).

El drafter implementa una arquitectura DSpine de 5 capas con causalidad por bloques (`block_size = 16`), ventana deslizante de 8.192 tokens y fusion de estados ocultos de 5 capas del modelo objetivo. La model card reporta hasta 148,0 tok/s en pico y 100,5 tok/s de media geometrica en un Apple M5 Max de 128 GB, frente a una linea base serial de 32,1-32,9 tok/s, con paridad greedy bit-exacta del 100 % (SHA-256) respecto al modelo serial.

Su relevancia es practica: demuestra que la decodificacion especulativa con bloques de hasta 16 tokens puede sostenerse en hardware de consumo Apple Silicon con un drafter de apenas 2 B de parametros, aunque su uso queda restringido al ecosistema Qwegn y no es compatible con safetensors, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpine block-causal de 5 capas (drafter de decodificacion especulativa); GQA 32Q/8KV, `head_dim = 128`, SwiGLU con intermedio 17.408, QK-RMSNorm, `rope_theta = 10.000.000` |
| Parametros totales | 2,03 B (drafter) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de ventana deslizante en el drafter; `max_position_embeddings = 262.144`; genera bloques `B = 2..16` para el modelo objetivo |
| Tipos de cuantizacion | `HQ4_G32_M5` + BF16, 6,61 bits/parametro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `QWP1` (solo carga en Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El drafter es una red DSpine (referencia `arXiv:2609.36173`) de 5 capas con causalidad por bloques y propagacion de representaciones predecesoras entre posiciones adyacentes del borrador a medida que avanza la profundidad, lo que permite sostener tasas de aceptacion altas hasta bloques de 16 tokens (`D <= 15` borradores por ronda). Extrae estados ocultos de las capas `[1, 16, 31, 46, 61]` del modelo objetivo `Qwen3.8-27B` y los fusiona de `5 x 5.120` a `5.120` mediante `fc.weight` en `HQ4_G32_M5` mas `hidden_norm`.

Incluye un puente de codigos de prefijo seleccionado (`248.320 x 1.024` en BF16, rango 512, recurrencia con compuerta `qwg_dspine_bridge_state` y `qwg_dspine_bridge_write_add`) y una cola de refinamiento exact-sender de segunda pasada con `topK = 16` (`first_exact = 4`) ejecutada integramente en GPU. La verificacion en el objetivo se realiza con anchura `M <= 16` (`B en [2, 16]`, `D en [1, 15]`) usando despachos emparejados `HQ4`/`AQ4` y rollback `QWGDNReplayCheckpoint` de Gated-DeltaNet.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco detalla el proceso de cuantizacion `HQ4_G32_M5` mas alla de su tasa de 6,61 bits/parametro.

## Capacidades

- Decodificacion especulativa de texto para `Qwen3.8-27B`: genera borradores de hasta 15 tokens por ronda (`B = 16`) que el modelo objetivo verifica en paralelo.
- Paridad greedy bit-exacta del 100 % (identidad SHA-256 del flujo de tokens) respecto a la decodificacion serial del objetivo en `B = 6..16`.
- Verificacion estocastica multi-ronda exacta en GPU.
- Aceptacion medida de `tau = 7,47` a `10,58-12,70` tokens aceptados por ronda segun configuracion.
- Aceleracion sobre el modelo objetivo: de 32,1-32,9 tok/s seriales a 148,0 tok/s en pico (`4,19x`).
- Soporte de atencion Split-KV/NAX y rollback de estado Gated-DeltaNet durante la verificacion.
- No es un modelo autonomo: no genera texto por si solo, no soporta tool calling, agentes ni capacidades multilingues propias.

## Casos de uso

- Inferencia local acelerada en Apple Silicon: usar el drafter junto a `Qwen3.8-27B-QWP_4` en Qwegn para multiplicar por 3-4 la velocidad de decodificacion en un Mac con M5 Max, manteniendo salida identica a la decodificacion serial.
- Servidores de streaming de baja latencia: la model card reporta 144,1 tok/s en modo servidor, adecuado para endpoints interactivos de generacion de texto en local con TTFT en cache caliente de 7-29,3 ms.
- Generacion de codigo asistida en local: con `B = 6` y `--mtp-drafts 5` se miden 93,9 tok/s en codigo de algoritmos (`2,86x` sobre serial), util para autocompletado en editores sobre hardware Apple.
- Redaccion tecnica de documentos largos: 83,3 tok/s (`2,54x`) en prosa tecnica con el perfil por defecto, aprovechando la ventana de 8.192 tokens del drafter y el contexto extendido del objetivo.
- Evaluacion de tecnicas de decodificacion especulativa: el paquete sirve como referencia reproducible para investigar aceptacion por bloque (`B en [6, 16]`), horizonte de borrador y compromiso velocidad/aceptacion.
- Despliegue de agentes locales con presupuesto de memoria ajustado: el drafter ocupa solo 1,56 GiB, por lo que puede convivir con el modelo objetivo de 27 B en un equipo de 128 GB de memoria unificada.
- Pruebas de conformidad y regresion de motores de inferencia: la paridad SHA-256 bit-exacta permite validar implementaciones de verificacion especulativa contra la linea base serial.

## Benchmarks y rendimiento

Datos medidos en Apple M5 Max (`Mac17,6`, 128 GB de memoria unificada, GPU de 40 nucleos, 585 GB/s), macOS 26+, con `llmprobe v0.6.16-v0.6.17`, `--kv-mode q4 --temperature 0` y objetivo `qwegnai/Qwen3.8-27B-QWP_4`:

| Metrica | Resultado |
|---|---|
| Decodificacion serial del objetivo (linea base) | 32,1-32,9 tok/s |
| Decodificacion especulativa, pico (`B = 8`-`16`) | 148,0 tok/s (`4,19x` serial, `tau = 7,47` tok/ronda, 92,4 % de aceptacion) |
| Decodificacion especulativa, servidor | 144,1 tok/s |
| Decodificacion especulativa, por defecto (`B = 6`, `--mtp-drafts 5`) | 100,5 tok/s de media geometrica en 3 cargas (`3,09x` serial) |
| Codigo de algoritmos (`B = 6`) | 93,9 tok/s (`2,86x`) |
| Prosa tecnica (`B = 6`) | 83,3 tok/s (`2,54x`) |
| Horizonte maximo (`B = 16`, `--mtp-drafts 15`) | 106,2-118,5 tok/s (`tau = 10,58-12,70` tok/ronda) |
| Prefill | 1.043 tok/s a 4K (801 en servidor; 850-914 a 10K-64K) |
| TTFT en frio / en cache caliente | 94 ms / 7-29,3 ms (2,23M-2,33M tok/s a 65,5K) |
| Conformidad `v0.28.0` (API) | 291/291 (100 %) |
| Capacidad y fidelidad | 100 % |
| Agentic | 76/88 (86,4 %) |
| Code-100 | 75/100 (`44/50` HumanEval, `31/50` MBPP) |
| Aceleracion de cache | 157,5x (1.890 -> 12 ms) |
| Paridad greedy frente al objetivo serial (`B = 6..16`) | 100 % bit-exacta (SHA-256) |

Los resultados de aceptacion y throughput provienen de barridos A/B emparejados e intercalados frente a `Qwen3.8-27B-QWP_4` serial. El autor advierte de que varian segun el dominio del prompt, el tamano de bloque y la temperatura del equipo. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar de calidad del drafter en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete ocupa 1,56 GiB en disco y en memoria; se suma al modelo objetivo `Qwen3.8-27B-QWP_4` y a la cache KV (`--kv-mode q4`).
- Hardware objetivo: Apple Silicon con Metal 4 y macOS 26 o superior. Las mediciones se realizaron en un Apple M5 Max con 128 GB de memoria unificada y GPU de 40 nucleos.
- No hay soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para GPU de consumo x86: el contenedor `QWP1` solo carga en Qwegn.
- Despliegue: exclusivamente mediante el motor Qwegn `v0.52.1+` (recomendado), con CLI y modo servidor. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: prefill de 1.043 tok/s a 4K, TTFT de 94 ms en frio y 7-29,3 ms en cache caliente; decodificacion de 100,5 tok/s por defecto y hasta 148,0 tok/s en pico en el hardware citado.
- Ajuste del horizonte: `--mtp-drafts 5` (`B = 6`) como valor por defecto; `--mtp-drafts 7` y `15` (`B = 16`) para mayor horizonte a costa de verificacion mas ancha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DSpine-b16-hq4g32 (este) | 2,03 B (drafter) | 8.192 (ventana deslizante) | 100,5-148,0 tok/s con objetivo 27 B en M5 Max | Apache 2.0 | Solo Qwegn (`QWP1`) |
| tencent/Qwen3.8-27B-DSpine-b16 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| qwegnai/Qwen3.8-27B-QWP_4 | 27 B (objetivo) | no disponible | 32,1-32,9 tok/s seriales | no disponible | Solo Qwegn (`QWP1`) |
| Borradores EAGLE/Medusa para modelos de ~27 B | no disponible | no disponible | no disponible | no disponible | Ecosistema safetensors/GGUF/MLX |

La comparativa con drafters de decodificacion especulativa de otros ecosistemas no esta disponible en la informacion proporcionada. La diferencia clave frente a ellos es el formato propietario `QWP1` y la dependencia exclusiva de Qwegn y Metal 4.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `Qwen3.8-27B` y el motor Qwegn; no puede usarse con safetensors, GGUF, MLX, vLLM, llama.cpp ni Ollama.
- Dependencia de plataforma: solo Apple Silicon con Metal 4 y macOS 26+; sin soporte para CUDA ni ROCm.
- Licencia Apache 2.0 en el paquete, pero el modelo base `tencent/Qwen3.8-27B-DSpine-b16` no declara licencia en la informacion disponible, por lo que el uso comercial del conjunto debe verificarse contra los terminos del modelo base y del objetivo.
- El rendimiento reportado es del autor y procede de un unico hardware (M5 Max de 128 GB); no hay mediciones independientes ni en otros chips.
- La aceptacion y el throughput varian segun el dominio del prompt, el tamano de bloque y la temperatura; los valores de pico no son representativos de cargas arbitrarias.
- Riesgo de alucinacion: no aplica de forma directa al drafter, pero la calidad final del texto depende integramente del modelo objetivo, cuyos sesgos y errores no se documentan aqui.
- Idiomas soportados no disponibles: la model card no documenta cobertura linguistica.
- La cuantizacion `HQ4_G32_M5` con 6,61 bits/parametro puede introducir divergencias frente al modelo base en contextos no cubiertos por la verificacion bit-exacta reportada.
- Repositorio con 126 descargas y 0 likes: ecosistema muy pequeno, sin garantia de mantenimiento continuado del formato `QWP1`.
- La documentacion de la model card esta orientada al rendimiento del motor y no incluye detalles de entrenamiento, dataset ni evaluaciones de calidad del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-hq4g32
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Paper DSpine: https://arxiv.org/abs/2609.36173
