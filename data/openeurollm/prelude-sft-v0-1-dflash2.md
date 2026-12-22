# openeurollm/prelude-sft-v0.1-DFlash2

## Resumen

`OpenEuroLLM/prelude-sft-v0.1-DFlash2` es un modelo borrador (*drafter*) de decodificación especulativa por difusión de bloques, desarrollado por OpenEuroLLM para acelerar la inferencia de su modelo objetivo `OpenEuroLLM/prelude-sft-v0.1` (un Qwen3ForCausalLM de 9B parámetros y 36 capas con vocabulario de 262.145 tokens y soporte para 35 lenguas europeas).

En lugar de proponer tokens de forma autorregresiva uno a uno, DFlash2 genera hasta K = 7 tokens candidatos en un único pase forward paralelo (block_size = 8), condicionado por 5 capas ocultas extraídas del modelo objetivo congelado. El modelo objetivo verifica esos candidatos, de modo que la aceleración es sin pérdida de calidad (*lossless*).

Su relevancia actual radica en que ofrece mejoras de throughput de hasta 2,53× en decodificación con lote 1 sobre vLLM 0.35.0, con una paridad de benchmarks prácticamente idéntica al modelo base, y con licencia Apache-2.0 y código de entrenamiento abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (borrador de difusión de bloques para decodificación especulativa) |
| Parámetros totales | 1.103.742.336 (aproximadamente 1,10B) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (heredada del modelo objetivo; no se especifica en la información) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; 2,1 GB) |
| Idiomas soportados | 35 lenguas europeas (según el modelo objetivo); evaluación en 12 lenguas europeas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo es un `DFlash2DraftModel` de 5 capas con dimensión oculta d = 4096, dimensión intermedia 12288 y 32/8 cabezas GQA. Incorpora una convolución causal agrupada intra-bloque con kernel k = 4 y un `CandidateSelector` Markov de bajo rango (rank = 64, top_k = 16). Comparte las capas `embed_tokens` y `lm_head` congeladas del modelo objetivo de 9B y utiliza `mask_token_id = 0` (`<unk>`), lo que evita descargas externas de embeddings de máscara. Se condiciona en 5 capas ocultas del objetivo (`[1, 9, 17, 25, 33]`).

El entrenamiento se realizó en dos etapas: la primera (backbone DFlash) con 750M de tokens *assistant-only* mediante destilación KL exacta sobre el vocabulario completo de 262K (`--shortlist 0`), sin truncado de vocabulario en ninguna de las 35 lenguas europeas; la segunda (refinamiento DFlash2) con 150M de tokens sobre el vocabulario completo, partiendo de la etapa 1, añadiendo la convolución causal agrupada intra-bloque y el `CandidateSelector` Markov (pérdida `L_KL + 1.0·L_selector_KL`). La mezcla de datos combina un 65–70% de datos SFT equilibrados en 37 lenguas de `OpenEuroLLM/prelude-v0.1-phase-2-S2-2s-safe` y un 30–35% de rollouts on-policy de `prelude-sft-v0.1` (31.470 completions EU-35 con `/think` y `/no_think`, generados a T=0.7, top_p=0.9 y filtrados por bucles). El código de entrenamiento está en `OpenEuroLLM/drafters` (Apache-2.0).

## Capacidades

- Aceleración de la decodificación del modelo objetivo `OpenEuroLLM/prelude-sft-v0.1` mediante propuesta paralela de hasta 7 tokens por pase forward.
- Decodificación especulativa sin pérdida (*lossless*), con paridad de benchmarks frente a la inferencia estándar.
- Soporte de los modos de razonamiento `/think` y `/no_think` del modelo objetivo.
- Cobertura multilingüe en 35 lenguas europeas, con evaluación en 12 (en, de, fr, es, it, nl, pl, fi, sv, cs, pt, ro).
- Compatibilidad nativa con vLLM >= 0.35.0 (servidor OpenAI-compatible y API offline de Python).
- Uso de `mask_token_id = 0` sin parches ni descargas adicionales.
- No es un modelo de propósito general: no genera texto por sí mismo ni ofrece tool calling, agentes o visión.

## Casos de uso

- **Servicio de chat multilingüe de baja latencia:** desplegado junto a `prelude-sft-v0.1` en vLLM, reduce el tiempo hasta el primer token y acelera la generación en 12 lenguas europeas con hasta 2,53× de throughput a lote 1.
- **Razonamiento con modo `/think`:** en tareas de razonamiento de cadena larga (GSM8K con `/think`), logra una aceleración de reloj de 2,29× con longitud de aceptación τ = 4,96, manteniendo la precisión.
- **Generación de código:** en tareas de código con `/no_think` alcanza τ = 4,52 a temperatura 0, adecuado para asistentes de código en producción donde la latencia es crítica.
- **Inferencia interactiva con lote pequeño:** con B=1 y B=4 se obtienen las mayores ganancias (2,51× y 1,64× a T=0), útil para aplicaciones de un solo usuario o prototipado.
- **Evaluación de modelos europeos:** permite ejecutar benchmarks multilingües (Belebele EU-7, GSM8K) sobre el modelo objetivo con menor coste de cómputo y sin alterar los resultados.
- **Despliegue en GPU de gama alta:** con 1× RTX PRO 6000 de 96 GB en BF16 se obtienen 209,8 tok/s a lote 1 y 3.563 tok/s a lote 64 con DFlash2.

## Benchmarks y rendimiento

Mediciones en vLLM 0.35.0, 1× RTX PRO 6000 96 GB, BF16, con CUDA graphs habilitados.

**Throughput y aceleración (tok/s):**

| Carga y muestreo | B=1 | B=4 | B=16 | B=64 | τ medio |
|---|---:|---:|---:|---:|---:|
| EU-14 Mix (T=0.0), vLLM simple | 83,6 | 303,6 | 1.205 | 3.249 | 1,00 |
| EU-14 Mix (T=0.0), + DFlash2 | 209,8 (2,51×) | 497,0 (1,64×) | 1.791 (1,49×) | 3.563 (1,10×) | 2,83 |
| EU-14 Mix (T=0.7), vLLM simple | 83,2 | 299,7 | 1.185 | 3.138 | 1,00 |
| EU-14 Mix (T=0.7), + DFlash2 | 210,1 (2,53×) | 595,7 (1,99×) | 1.730 (1,46×) | 3.247 (1,03×) | 2,65 |
| EN /think + Code + EN Chat (T=0.7), vLLM simple | 83,1 | 299,7 | 1.186 | 3.237 | 1,00 |
| EN /think + Code + EN Chat (T=0.7), + DFlash2 | 209,3 (2,52×) | 594,2 (1,98×) | 1.723 (1,45×) | 3.553 (1,10×) | 3,58 |

**Longitud de aceptación τ (tokens / pase forward del objetivo):**

| Dominio / idiomas | T=0.0 | T=0.7 |
|---|---:|---:|
| GSM8K (/no_think / /think) | 5,12 / 4,96 | — |
| Código (/no_think) | 4,52 | 3,97 |
| Chat en inglés | 3,74 | 3,37 |
| /think en inglés | 3,55 | 3,39 |
| Chat FR / SV / NL / ES / IT / PT | 2,50–2,92 | 2,37–2,66 |
| Chat RO / CS / FI / DE / PL | 2,25–2,47 | 2,12–2,33 |
| Media no ponderada de 14 conjuntos | 2,83 | 2,65 |

**Paridad de benchmarks (T=0.0, vLLM simple frente a vLLM + DFlash2):**

| Benchmark | vLLM simple | + DFlash2 | Δ | Notas |
|---|---:|---:|---:|---|
| Belebele EU-7 (n=1.400) | 81,43% | 81,50% | +0,07% | 98,9% de acuerdo en respuestas |
| GSM8K /no_think (n=250) | 93,20% | 92,40% | -0,80% | 97,6% de coincidencia exacta (τ = 5,12) |
| GSM8K /think (n=100, cap 4096) | 79,00% | 80,00% | +1,00% | 2,29× de aceleración de reloj (τ = 4,96) |

Las pequeñas diferencias por ítem a T=0 se atribuyen a no asociatividad de bfloat16 entre GEMV (q_len=1) y GEMM (q_len=8), sin sesgar la precisión.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB en bfloat16 para el borrador, más la memoria del modelo objetivo de 9B (que domina el consumo).
- GPU recomendadas: RTX PRO 6000 de 96 GB (configuración medida); se requiere hardware capaz de alojar el objetivo de 9B en BF16 o cuantizado.
- Compatibilidad con GPU de consumo: no disponible en la información (depende del modelo objetivo y de la cuantización elegida).
- Opciones de despliegue: vLLM >= 0.35.0 (obligatorio, con soporte nativo de `DFlash2DraftModel`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 209,8 tok/s a lote 1 y 3.563 tok/s a lote 64 con DFlash2 en la configuración medida.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros borradores de decodificación especulativa (EAGLE, Medusa, drafters autorregresivos) en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenEuroLLM/prelude-sft-v0.1-DFlash2 | 1,10B | no disponible | 2,53× a B=1 (T=0,7) | Apache-2.0 | Hugging Face |
| Otros borradores especulativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Específico del objetivo: debe emparejarse con `OpenEuroLLM/prelude-sft-v0.1`; no funciona con otros checkpoints sin adaptación por warm-start, ya que comparte `embed_tokens` y `lm_head` congelados.
- Requiere vLLM >= 0.35.0; no se documenta soporte en otros motores de inferencia.
- `num_speculative_tokens` debe fijarse en 7 (máximo para block_size = 8); valores menores (3–5) reducen la sobrecarga del borrador a lotes muy grandes.
- La aceleración se reduce a medida que crece el lote (1,10× a B=64 frente a 2,51× a B=1), por lo que el beneficio es menor en despliegues de alto throughput.
- No es un modelo de propósito general: no genera texto por sí mismo ni ofrece tool calling, agentes o visión.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no disponible (heredado del modelo objetivo).
- Restricciones de licencia: Apache-2.0, sin restricciones comerciales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/openeurollm/prelude-sft-v0.1-DFlash2
- Modelo objetivo: https://huggingface.co/OpenEuroLLM/prelude-sft-v0.1
- Código de entrenamiento: https://github.com/OpenEuroLLM/drafters
- Dataset SFT: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-2s-safe
