# TensorFold/NemoChonk-Nano-95B-A7B-DFlash2

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2 es un modelo borrador (drafter) de decodificación especulativa basado en difusión por bloques, desarrollado por TensorFold. No es un modelo generativo autónomo: se entrena de forma on-policy para acelerar la inferencia del modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de 95.000 millones de parámetros totales y 7.000 millones activos. El drafter propone bloques de hasta 16 tokens que el modelo objetivo verifica después, manteniendo una verificación 100 % sin pérdidas (greedy exacto y muestreo especulativo exacto con la configuración recomendada de Mistral 5).

La arquitectura DFlash2DraftModel tiene 5 capas en BF16, 921.720.064 parámetros (1,84 GB en 81 tensores) y un vocabulario de 262.144 entradas que reutiliza el `lm_head` del modelo objetivo. Incluye un selector de candidatos de bajo rango (`selector_rank=256`, `top_k=32`) que habilita el modo Tree-DFlash2, una expansión de árbol de candidatos sin pasadas adicionales.

Su relevancia radica en el ahorro de latencia: con verificación exacta, el drafter multiplica el throughput del modelo objetivo entre 1,4 y 3,5 veces según la carga (de 98,5 a 150,2 tok/s de media en 11 prompts sobre Apple M5 Ultra), sin degradar la calidad de la salida. Está pensado para despliegues de Mistral 5 en Apple Silicon, CUDA y Vulkan mediante el runtime TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (borrador de difusión por bloques, 5 capas: 4 con ventana deslizante de 4096 y 1 de atención completa, `no_rope_layers: [4]`) |
| Parametros totales | 921.720.064 (921,7 M) |
| Parametros activos | No aplica (no es MoE; el modelo objetivo sí lo es: 95B totales / A7B activos) |
| Longitud de contexto | No disponible como valor propio; el ejemplo de despliegue usa `--context 262144` para el modelo objetivo |
| Tipos de cuantizacion | No disponible para el drafter (pesos en BF16); el runtime menciona `LBF11` y `MXFP4` para el objetivo |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | safetensors (BF16, 81 tensores, 1.843.449.008 bytes) |

Otros parámetros técnicos del contrato de tensores: `hidden_size` 3072, `intermediate_size` 12288 (MLP con SiLU), 24 cabezas de atención, 8 cabezas KV, `head_dim` 128, `block_size` 16, `mask_token_id` 999, `conv_kernel_size` 4, `conv_group_size` 16, `target_layer_ids` [0, 10, 19, 29, 39] con `tap_mode` "block_readout".

## Arquitectura y entrenamiento

El modelo es un borrador de difusión por bloques de 5 capas que lee las activaciones intermedias del modelo objetivo en las capas 0, 10, 19, 29 y 39 (modo `block_readout`, lectura exacta tras cada bloque) y propone un bloque de 16 tokens en una sola pasada. Cuatro capas usan atención de ventana deslizante de 4096 y la quinta usa atención completa sin RoPE. El vocabulario de 262.144 entradas reutiliza los pesos del `lm_head` del objetivo (no atados). El `CandidateSelector` es un puntuador bilineal de pares de bajo rango (`selector_rank=256`, `top_k=32`) que permite expandir un árbol de candidatos (Tree-DFlash2) sin pasadas extra.

El entrenamiento fue on-policy sobre 84.987 conversaciones con `BOS=1` (46,28 M de tokens únicos, de los cuales 35,98 M fueron generados directamente por el modelo objetivo: 60 % greedy y 40 % con `temperature=1.0, min_p=0.005`). La composición estratificada es 29,2 % ficción creativa, 28,5 % ensayos y explicaciones técnicas, 24,4 % razonamiento/thinking, 13,5 % código y 4,4 % tool calling. Se vieron 250,08 M de tokens en 28.712 pasos con LR coseno de 6e-4 a 3e-5, destilación KL más regularización de norma residual (`rMax = 3.111`) y entrenamiento conjunto por pares del `CandidateSelector`. En validación estratificada de 160 conversaciones: `val_kl0 = 0,979 nats`, precisiones por slot s0..s4 de 68,2 % / 50,2 % / 39,8 % / 32,8 % / 27,6 % y aceptación media de 3,31 tok/ronda (3,34 de pico; prosa creativa 2,36, ensayos 2,38, thinking 3,46, código 4,14, tool calling 4,47).

## Capacidades

- Aceleración de decodificación especulativa del modelo objetivo NemoChonk-Nano-95B-A7B-Preview con verificación 100 % sin pérdidas (greedy exacto y muestreo especulativo exacto con `temperature=1.0, top_p=1.0, min_p=0.005`).
- Modo de cadena lineal DFlash2 y modo Tree-DFlash2 con expansión de árbol best-first mediante el `CandidateSelector` entrenado.
- Propuesta de bloques de 16 tokens en una sola pasada (2,75 ms por pasada de borrador según la model card).
- Soporte de dominios diversos gracias al entrenamiento estratificado: prosa, ensayos técnicos, razonamiento/thinking, código (Python, Rust, SQL) y tool calling paralelo.
- No es un modelo de chat ni de generación autónoma: no se usa solo, siempre acompaña al modelo objetivo.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Servir el modelo objetivo con baja latencia en Apple Silicon: el drafter se carga con `tensorfold-native serve --drafter` y eleva el throughput de 98,5 a 150,2 tok/s de media en 11 prompts sobre M5 Ultra, con picos de 343,4 tok/s en prosa estocástica. Es el caso de uso principal.
- Atención al cliente automatizada con Mistral 5: el modelo objetivo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens y el drafter reduce la latencia percibida en respuestas largas de prosa, donde la aceptación media ronda 2,2–2,4 tok/ronda.
- Generación de código en producción: en cargas de Python y SQL el drafter alcanza 173,7 y 168,4 tok/s respectivamente (frente a ~99 tok/s sin borrador), adecuado para asistentes de código integrados en editores o pipelines de CI/CD.
- Agentes con tool calling paralelo: en el caso `weather_flights` el sistema pasa de 82,3 a 322,7 tok/s con aceptación de 6,75 tok/ronda, útil para agentes que encadenan llamadas a funciones.
- Razonamiento y matemáticas con modo thinking: el drafter mantiene 148,3–154,9 tok/s en `math_combo` con aceptación de 2,45–2,58 tok/ronda, reduciendo el tiempo de respuesta en tareas de razonamiento largo.
- Despliegue multi-backend (CUDA y Vulkan): los tags del repositorio incluyen apple-silicon, cuda y vulkan, por lo que el drafter puede acompañar al objetivo en estaciones de trabajo con GPU NVIDIA o entornos Vulkan, siempre que se use el runtime TensorFold.
- Evaluación de técnicas de decodificación especulativa: el modelo sirve como referencia reproducible para investigar difusión por bloques y selección de candidatos en árbol frente a borradores autorregresivos.

## Benchmarks y rendimiento

Longitud de aceptación (evaluación dual-mode con 18 prompts no vistos, 128 tokens, `block_size=16`):

| Dominio | Greedy (T=0) | Muestreo Mistral 5 (T=1.0, min_p=0.005) |
|---|---:|---:|
| Prosa directa (3 prompts) | 1,99 tok/rd | 1,91 tok/rd |
| Prosa difícil no vista (6 prompts) | 2,07 tok/rd | 1,86 tok/rd |
| Thinking / razonamiento (3 prompts) | 2,63 tok/rd | 2,46 tok/rd |
| Código (3 prompts: Python, Rust, SQL) | 2,98 tok/rd | 2,66 tok/rd |
| Tool calling (3 prompts) | 3,66 tok/rd | 3,74 tok/rd |
| Media de 18 prompts | 2,57 tok/rd | 2,42 tok/rd |

Velocidad extremo a extremo en Apple M5 Ultra (TensorFold Metal 4.1, `LBF11` bit-exacto + `MXFP4` nativo + Tree-DFlash2, vía HTTP compatible con OpenAI):

| Carga | Sin borrador | Tree-MTP adaptativo | Tree-DFlash2 (8×4) | Aceptación |
|---|---:|---:|---:|---:|
| Prosa greedy no vista (5 prompts) | 100,7 tok/s | 123,1 tok/s | 140,6 tok/s (hasta 166,5) | 2,23 tok/rd |
| Prosa estocástica (T=1.0, min_p=0.005) | 98,8 tok/s | 224,9 tok/s | 343,4 tok/s | 7,00 tok/rd |
| Thinking (`math_combo`) | 100,8 tok/s | 145,5 tok/s | 148,3–154,9 tok/s | 2,45–2,58 tok/rd |
| Código Python (`python_lru`) | 99,1 tok/s | 167,4 tok/s | 173,7 tok/s | 3,00 tok/rd |
| SQL (`sql_window`) | 96,1 tok/s | 137,3 tok/s | 168,4 tok/s | 2,87 tok/rd |
| Tool calling paralelo (`weather_flights`) | 82,3 tok/s | 206,7 tok/s | 322,7 tok/s (322,0 con caché) | 6,75 tok/rd |
| Media de 11 prompts | 98,5 tok/s | 130,9 tok/s | 150,2 tok/s | 2,46 tok/rd |

## Requisitos de hardware

- VRAM del drafter: 1,84 GB en BF16 (921,7 M de parámetros, 81 tensores). Debe sumarse a la memoria del modelo objetivo, que no se detalla en la información disponible.
- GPU recomendadas: Apple Silicon (medido en M5 Ultra con Metal 4.1); los tags indican soporte para CUDA y Vulkan, sin cifras de rendimiento publicadas para esas plataformas.
- Cabe en cualquier GPU de consumo con al menos 2 GB libres para el drafter, siempre que el modelo objetivo (95B totales / 7B activos) también quepa con la cuantización elegida.
- Opciones de despliegue: runtime TensorFold (`tensorfold-native serve`) con los modos `--drafter`, `--no-drafts` y Tree-MTP adaptativo; el ejemplo usa `--context 262144` y `--prompt-cache-gib 16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia del borrador: 2,75 ms por pasada única con lista corta UTF-8 BF16 de 64K; throughput medido de 82,3 a 343,4 tok/s según carga y modo.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros borradores de decodificación especulativa (por ejemplo, EAGLE, Medusa o borradores autorregresivos pequeños) en la información disponible. La model card solo compara el propio drafter contra los modos sin borrador y Tree-MTP adaptativo del mismo runtime.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2 | 921,7 M (borrador) | No disponible (objetivo a 262.144) | 150,2 tok/s de media en M5 Ultra (11 prompts) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros borradores especulativos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona acoplado a mistralai/NemoChonk-Nano-95B-A7B-Preview con el runtime TensorFold; no se puede usar con vLLM, llama.cpp u otros motores sin adaptación.
- La verificación sin pérdidas está garantizada para greedy exacto y para el muestreo recomendado de Mistral 5 (`temperature=1.0, top_p=1.0, min_p=0.005`); otras configuraciones de muestreo no están cubiertas por la garantía.
- La aceptación es notablemente menor en prosa creativa y ensayos (2,36–2,38 tok/ronda) que en código y tool calling (4,14–4,47 tok/ronda), por lo que la ganancia de velocidad depende mucho del dominio.
- La licencia es mistral-5-ecosystem-open-weight-license (etiqueta `other`); hay que revisar `LICENSE.md` antes de cualquier uso comercial, y la model card indica que es una obra derivada del modelo objetivo.
- Los idiomas soportados no están declarados; el entrenamiento se describe por dominios, no por lenguas.
- El recuento de parámetros de la plataforma está sin verificar; las cifras de 921,7 M y 1,84 GB provienen de la model card y de los checksums publicados.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, con creación en diciembre de 2026; es un artefacto muy reciente y poco validado por la comunidad.
- Los benchmarks de velocidad se midieron en un único entorno (Apple M5 Ultra con Metal 4.1) y no hay datos de rendimiento en CUDA ni Vulkan.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2/blob/main/LICENSE.md
