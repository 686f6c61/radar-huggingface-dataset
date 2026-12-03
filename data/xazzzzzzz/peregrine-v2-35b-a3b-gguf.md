# xazzzzzzz/Peregrine-v2-35B-A3B-GGUF

## Resumen

Peregrine v2 es una exportación GGUF híbrida de precisión mixta del modelo `ornith-ai/Ornith-1.5-35B-A3B`, un transformer MoE con capas de atención lineal Gated DeltaNet (arquitectura de la familia Qwen3.5-35B-A3B). Lo publica el usuario `xazzzzzzz` sin entrenamiento adicional: se trata exclusivamente de una recuantización optimizada para hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, arquitectura gfx1151) bajo ROCm/HIP. El objetivo declarado es reducir el peso de 35,28 GiB (Q8_0 del vendor) a 23,75 GiB manteniendo una fidelidad de distribución casi idéntica (KLD medio de 0,0093 frente a Q8_0).

La innovación principal no es el modelo en sí, sino la estrategia de cuantización por grupos de tensores: embeddings, `lm_head`, atención, Gated DeltaNet, routers y expertos compartidos se mantienen en Q8_0/F32 (~2,2 GiB), mientras que los 256 expertos enrutados por capa (41 capas × 3 tensores) se cuantizan a Q5_0 directamente desde BF16 del vendor, sin doble cuantización. Además incorpora una cabeza MTP (multi-token prediction) residente en Q4_0 que habilita decodificación especulativa MTP3.

Es relevante para quien despliegue modelos MoE grandes en GPUs de memoria unificada de consumo profesional (32-128 GB LPDDR5X) y necesite contexto largo: con 262.144 tokens de ventana, el KV cache de las 10 capas de atención completa ocupa ~5,0 GiB, lo que permite ejecutar el modelo completo con contexto máximo en sistemas de 32 GB. Requiere obligatoriamente el motor Peregrine v2 (fork parcheado de `strix-llama.cpp`), no `llama.cpp` estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet (atención lineal) + atención completa; familia Qwen3.5-35B-A3B |
| Parámetros totales | 35.639.534.720 (35,64 B) |
| Parámetros activos | no disponible (MoE con top-8 routing, 256 expertos por capa, 41 capas) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Mixta: Q8_0/F32 (embeddings, lm_head, atención, GDN, routers, expertos compartidos, norms), Q5_0 (expertos enrutados), Q4_0 (cabeza MTP draft) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Ornith-1.5-35B-peregrine-v2-Q5_0-exps.gguf`, 23,75 GiB) |

## Arquitectura y entrenamiento

El modelo base `Ornith-1.5-35B-A3B` emplea una arquitectura híbrida: capas de atención lineal Gated DeltaNet combinadas con 10 capas de atención completa, más un bloque MoE con 256 expertos enrutados por capa y 41 capas, con routing top-8. La cabeza MTP (`blk.40.nextn.draft_head`) contiene 65.536 filas empíricas y se usa exclusivamente para propuestas especulativas, verificada contra el `output.weight` completo en Q8_0.

Esta exportación no entrena ni ajusta el modelo: es una recuantización con preservación selectiva de precisión. Los expertos enrutados se convierten de BF16 a Q5_0 en un solo paso (sin doble cuantización), mientras que los tensores sensibles a la fidelidad de routing y atención se mantienen en Q8_0/F32. La fidelidad medida es un KLD medio de 0,0093 frente al Q8_0 en GPU, con 99,08 % de retención de probabilidad de token en una puerta forward-KL de 260 posiciones. La decodificación especulativa MTP3 se activa con `--spec-type draft-mtp --spec-draft-n-max 3 --spec-draft-mtp-vocab -1 --spec-draft-sampling probabilistic --spec-n-rs-seq 3`.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (pipeline `text-generation`, tag `conversational`).
- Generación de código: los benchmarks del autor reportan rendimiento en tareas de coding y en SWE-bench Verified (13 tareas).
- Modo de razonamiento con presupuesto configurable (`--reasoning-budget`, `--reasoning-budget-soft-ratio`), con mensajes de cierre y gracia configurables.
- Decodificación especulativa MTP3 integrada para acelerar la generación.
- Compatible con endpoints (`endpoints_compatible`) y plantillas Jinja (`--jinja`).
- Soporte de tool calling y flujos de agente a través del servidor `llama-server` (no confirmado explícitamente en la model card, pero el flag `--reasoning-budget` menciona "emit tool calls now").
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de código en local sobre Strix Halo: con 109,3 tok/s de media en coding (121,1 de pico) y 98,6 tok/s en decodificación en frío a 1k de contexto, es viable como copiloto interactivo en un equipo de escritorio con 32-128 GB de memoria unificada.
- Agente de resolución de issues (SWE-bench-style): el autor reporta 8/13 tareas resueltas en 3,65 h, lo que lo hace apto para pipelines de parcheo automático de repositorios con verificación posterior.
- Procesamiento de repositorios completos: 262.144 tokens de contexto permiten cargar árboles de código extensos o documentación técnica completa sin truncamiento, con ~5,0 GiB de KV cache en las 10 capas de atención completa.
- Servidor de inferencia personal con API compatible: `llama-server` con `--jinja` y endpoints compatibles permite integrarlo en herramientas tipo OpenAI SDK o clientes de agentes.
- Razonamiento con presupuesto controlado: el `reasoning-budget` con mensajes de cierre permite acotar el coste de tokens en tareas de análisis sin truncar la respuesta final.
- Despliegue en hardware AMD de consumo profesional: es una de las pocas rutas para ejecutar un MoE de 35 B con contexto de 256k en una iGPU Radeon 8060S (gfx1151) bajo ROCm, sin GPU discreta.
- Evaluación de cuantizaciones: útil como referencia de hasta dónde se puede comprimir un MoE (37 % menos que Q8_0) manteniendo KLD bajo.

## Benchmarks y rendimiento

Datos publicados por el autor en Strix Halo (gfx1151, 128 GB LPDDR5X):

| Modelo | Tamaño | Coding media | Decode frío 1k | Decode frío 64k | TTFT 1k | SWE-bench Verified (13 tareas) |
|---|---:|---:|---:|---:|---:|---:|
| Peregrine v2 (Q5_0-exps MTP3) | 23,75 GiB | 109,3 tok/s (pico 121,1) | 98,6 tok/s | 54,7 tok/s | 468 ms | 8/13 (61,5 %, 3,65 h) |
| Ornith-1.5-35B-A3B stock (Q8_0 AR) | 35,28 GiB | 50,2 tok/s | 48,0 tok/s | 39,0 tok/s | 464 ms | 9/13 (69,2 %, 10,2 h) |
| Qwen3.5-35B-A3B (UD-Q4_K_XL AR) | 20,71 GiB | 59,2 tok/s | 58,7 tok/s | 44,4 tok/s | 413 ms | no disponible |
| Qwen3.8-27B Dense (Q4_K_XL MTP) | 16,45 GiB | 29,3 tok/s | 25,0 tok/s | 18,0 tok/s | 2,45 s | no disponible |

Métricas de fidelidad de la cuantización: KLD medio 0,0093 frente a Q8_0 en GPU; 99,08 % de retención de probabilidad de token en puerta forward-KL de 260 posiciones.

## Requisitos de hardware

- VRAM/memoria: 23,75 GiB para los pesos; ~5,0 GiB adicionales de KV cache para 262.144 tokens. Total mínimo práctico ~29 GiB, por lo que encaja en sistemas de 32 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) bajo ROCm/HIP. No hay soporte confirmado para NVIDIA, Apple Silicon ni otras GPU AMD.
- GPU de consumo: no cabe en GPUs discretas de 24 GB (RTX 4090) con contexto completo; requeriría reducir contexto o cuantización adicional no soportada por este export.
- Motor obligatorio: Peregrine v2 (`obselate/Peregrine-Engine`, fork parcheado de `strix-llama.cpp`), no `llama.cpp` estándar. Necesario para `GGML_OP_MOE_FFN_EXACT`, kernels fusionados GDN/atención RDNA 3.5, cabeza MTP residente y el guard anti-repetición 8-gram en C++.
- Despliegue: `llama-server` del fork con `-ngl 99 -fa on -c 262144 -np 1 -b 2048 -ub 2048 -t 8 --cache-ram 8192`.
- Rendimiento medido: 109,3 tok/s media en coding, 98,6 tok/s a 1k, 54,7 tok/s a 64k, TTFT de 468 ms a 1k. No se recomienda activar flags `--dry-*` en cargas de código o agentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peregrine v2 (este) | 35,64 B MoE (top-8) | 262.144 | GGUF 23,75 GiB | MIT | Hugging Face (repo propio) |
| Ornith-1.5-35B-A3B stock | 35,64 B MoE | 262.144 (según base) | Q8_0 35,28 GiB | MIT | Hugging Face |
| Qwen3.5-35B-A3B (UD-Q4_K_XL) | ~35 B MoE | no disponible | GGUF 20,71 GiB | no disponible | Hugging Face (Unsloth) |
| Qwen3.8-27B Dense (Q4_K_XL MTP) | 27 B dense | no disponible | GGUF 16,45 GiB | no disponible | Hugging Face |

Peregrine v2 ofrece mayor throughput que el stock Q8_0 (109,3 vs 50,2 tok/s) a costa de una ligera pérdida en SWE-bench (8/13 vs 9/13) y de un motor no estándar. Frente a Qwen3.5-35B-A3B en Q4_K_XL es más rápido en decoding (~1,85×) pero también más grande (23,75 vs 20,71 GiB).

## Limitaciones y advertencias

- Requiere un motor no estándar (Peregrine v2 / `strix-llama.cpp`); no funciona con `llama.cpp`, Ollama, vLLM ni TGI sin adaptación.
- Hardware objetivo muy específico: Strix Halo gfx1151 con ROCm. Sin validación en otras GPU.
- Pérdida de calidad medible: 8/13 frente a 9/13 en SWE-bench Verified respecto al Q8_0 stock, y KLD no nulo (0,0093).
- El tag `qwen3_5_moe` sugiere arquitectura Qwen3.5, pero la model card no detalla composición del dataset de entrenamiento ni idiomas soportados.
- Riesgo de alucinación inherente al modelo base; no hay evaluación de sesgos publicada.
- Los flags `--dry-*` corrompen firmas de código (TypeScript/Python) según el autor; no usarlos en cargas de código.
- El rendimiento reportado (109 tok/s, 8/13 SWE-bench) procede del propio autor, sin verificación independiente; el repo tiene 0 descargas y 1 like en el momento de la ficha.
- Licencia MIT declarada, compatible con uso comercial, pero conviene verificar la licencia del modelo base `ornith-ai/Ornith-1.5-35B-A3B` de forma independiente.
- Fecha de creación del repo: 2026-12-03; proyecto muy reciente y sin comunidad consolidada.

## Enlaces

- Hugging Face: https://huggingface.co/xazzzzzzz/Peregrine-v2-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Peregrine: https://github.com/obselate/Peregrine-Engine
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
