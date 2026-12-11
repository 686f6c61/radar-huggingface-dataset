# Send-Off/Tessera-4B

## Resumen

Tessera-4B v4 es un modelo híbrido de razonamiento visual-2D y lenguaje desarrollado por Send-Off, construido específicamente para la competición ARC-AGI-2 (Abstraction and Reasoning Corpus). El modelo parte del checkpoint `sorokin/qwen3_4b_grids15_sft139`, un Qwen3-4B preentrenado con rejillas de un solo dígito, y le añade un codificador visual de 12 capas denominado Paired-Delta Grid-JEPA junto con un proyector MLP con compuerta `tanh`. El resultado son cuatro soft-tokens espaciales compactos que se inyectan delante de las embeddings del prompt de texto.

La motivación es técnica: los LLM puramente textuales leen las rejillas 2D de ARC como cadenas planas separadas por saltos de línea, lo que debilita su sesgo inductivo espacial. Tessera-4B v4 resuelve este problema codificando cada par de demostración como un latente de transformación a nivel de tarea, calculado mediante la diferencia entre la salida y la entrada del codificador JEPA y promediado sobre las demostraciones válidas. Sobre esa representación se inyecta el prefijo visual en el backbone Qwen3-4B, afinado con SFT multimodal y GRPO filtrado.

El modelo tiene 3.633.593.856 parámetros totales en `bfloat16`, un repositorio de 7,3 GB y licencia Apache 2.0. Está pensado exclusivamente para razonamiento sobre rejillas 2D de ARC (de 1x1 a 30x30, colores enteros 0-9) y no para chat general en inglés, a pesar de que el tag de idioma declare `en`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: encoder Transformer 2D (GridJEPA, 12 capas, d_model=256, 8 cabezas, FFN=1024, GELU, Pre-LN) + proyector MLP 2 capas (256 -> 2560 -> GELU -> 2560) con compuerta `tanh` + backbone Qwen3-4B |
| Parametros totales | 3.633.593.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | `en` (según tag; el modelo está especializado en rejillas ARC, no en chat general) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`bfloat16`) para el backbone; `jepa_projector.pt` (PyTorch) para encoder y proyector |

## Arquitectura y entrenamiento

La arquitectura se divide en tres etapas. El `GridJEPAEncoder` rellena cada rejilla ARC a 30x30 (colores 0-9 más un token de padding 10) y combina `color_emb` (256d), `row_emb` (128d) y `col_emb` (128d) con cuatro tokens de consulta `rule_pool` aprendibles. Procesa las rejillas mediante un Transformer Encoder Pre-LN de 12 capas y calcula, para cada par de demostración, el delta latente `Δ_p = JEPA(Output_p) - JEPA(Input_p)`, que se promedia sobre las demostraciones válidas para producir un latente de transformación a nivel de tarea de forma `[B, 4, 256]`.

El `JEPAProjector` mapea esos latentes al espacio oculto de Qwen3-4B mediante un MLP de dos capas escalado por una compuerta escalar aprendible (`output = tanh(gate) * MLP(x)`), que en v4 convergió a `tanh(gate) = +0.0770`. Esto permite una inyección visual suave sin desestabilizar los pesos preentrenados del LLM. El backbone `tessera_4b_v4_merged` se construye sobre `sorokin/qwen3_4b_grids15_sft139` (tokenización de dígitos 0-9, formato ChatML), se adapta con SFT multimodal y GRPO filtrado, y se fusiona en pesos `bfloat16` independientes. La concatenación se realiza como `inputs_embeds = concat([vis_embeds, text_embeds])`.

El proceso de Test-Time Training (TTT) recomendado congela el encoder, el proyector y `embed_tokens` al 100 % durante el ajuste por tarea, con `lr=3e-5`, 32 secuencias aumentadas con D8 u 8 pasos, para evitar sobreajuste del backbone ya afinado con SFT y GRPO.

## Capacidades

- Razonamiento sobre rejillas 2D de ARC-AGI-2 con colores enteros 0-9 y tamaños de 1x1 a 30x30.
- Codificación de transformaciones a nivel de tarea mediante latentes JEPA calculados sobre pares de demostración.
- Generación de rejillas de salida en formato textual con tokenización de un solo dígito.
- Decodificación greedy con 4 vistas D8 (aumento de simetría del grupo diedral).
- Test-Time Training por tarea con congelación selectiva de componentes visuales.
- Compatibilidad con el pipeline NVARC+ Pass B (Deficit-First + Multimodal Turbo-DFS) como segundo modelo de un ensemble junto a Sorokin Base en Pass A.
- Soporte de `attn_implementation="sdpa"` y carga en `bfloat16` mediante `transformers`.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en ARC-AGI-2: evaluación controlada de modelos neuro-simbólicos con TTT y decodificación D8, aprovechando que el modelo está diseñado para integrarse en pipelines de evaluación existentes como NVARC+.
- Ensemble multimodal en competiciones ARC: uso como Pass B junto a Sorokin Base en Pass A para obtener diversidad real de modelos, ya que el autor documenta compatibilidad directa.
- Estudio de inyección visual en LLM: el par encoder JEPA + proyector con compuerta `tanh` sirve como banco de pruebas para investigar cómo inyectar latentes espaciales en un backbone textual sin degradar sus pesos.
- Ablaciones de Test-Time Training: la guía de congelación de componentes y el uso de `lr=3e-5` con 8 pasos permiten reproducir experimentos de TTT sobre tareas ARC con bajo riesgo de sobreajuste.
- Análisis de representaciones de transformación: los latentes Paired-Delta (`[B, 4, 256]`) permiten estudiar si el modelo captura la regla de transformación de una tarea a partir de sus demostraciones, comparando con el backbone sin JEPA.
- Reproducción de resultados de la model card: las 15 tareas de evaluación (26 rejillas de test) y las métricas publicadas (Pass@2, mean cell accuracy, parse rate) permiten verificar el delta de 3,0x frente al base con semillas idénticas en GPUs T4.

## Benchmarks y rendimiento

Evaluación controlada frente al modelo base `sorokin/qwen3_4b_grids15_sft139` sobre las mismas 15 tareas de evaluación (26 rejillas de test), idéntico TTT de 8 pasos, decodificación greedy D8 de 4 vistas y semillas idénticas en dos GPUs T4:

| Metrica | Sorokin Base (`sft139`) | Tessera-4B v4 (Merged + JEPA) | Delta |
|---|---|---|---|
| Pass@2 exact match (rejillas) | 3,85 % (1/26) | 11,54 % (3/26) | 3,0x (+7,69 %) |
| Puntuación oficial ARC por tarea | 0,5/15 (3,33 %) | 2,5/15 (16,67 %) | +2,0 tareas completas |
| Precisión media por celda | 49,58 % | 65,47 % | +15,89 % |
| Tasa de parseo válido de rejilla | 97,12 % | 98,08 % | +0,96 % |
| Tiempo total (15 tareas) | 174,7 min | 147,6 min | 27,1 min más rápido |

El modelo resuelve de forma estricta un superconjunto de las tareas del base: `135a2760` (1/1), `1818057f` (1/1) y `221dfab4` (1/2), frente a solo `221dfab4` (1/2) del base. No se han publicado resultados en benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en `bfloat16` ocupan aproximadamente 7,3 GB; con overhead de activaciones y caché KV se recomienda al menos 10-12 GB para una sola tarea.
- El autor documenta ejecución en GPUs T4 (16 GB) para el pipeline completo de evaluación con TTT y decodificación D8.
- GPU recomendadas: T4 para reproducción del setup del autor; A100 o H100 para mayor throughput en barridos de muchas tareas; RTX 4090 (24 GB) es suficiente para inferencia en `bfloat16`.
- Cabe en GPUs de consumo con 12 GB o más en `bfloat16`; no se documentan versiones cuantizadas (GGUF, AWQ, GPTQ) que permitan bajar de ese umbral.
- Opciones de despliegue: `transformers` con `attn_implementation="sdpa"` y `device_map`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face, pero la carga del encoder JEPA y del proyector requiere código propio (`tessera_jepa`) fuera del pipeline estándar.
- Latencia y throughput: no disponible de forma aislada; el autor reporta 147,6 min para las 15 tareas de evaluación completas (TTT de 8 pasos más decodificación D8 de 4 vistas) en dos T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Pass@2 ARC-AGI-2 (26 rejillas) |
|---|---|---|---|---|---|
| Tessera-4B v4 | 3,63 B | no disponible | ARC-AGI-2 con encoder JEPA + TTT | Apache 2.0 | 11,54 % |
| sorokin/qwen3_4b_grids15_sft139 | ~4 B | no disponible | ARC sobre Qwen3-4B textual | no disponible | 3,85 % |
| Qwen3-4B (base) | ~4 B | no disponible | LLM generalista | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y al backbone, ya que no se han publicado resultados de otros modelos ARC-AGI-2 en la información disponible. Frente al base, Tessera-4B v4 mejora el Pass@2 en 3,0x, la precisión por celda en +15,89 puntos y reduce el tiempo de evaluación en 27,1 min, manteniendo la misma licencia permisiva.

## Limitaciones y advertencias

- Optimizado exclusivamente para razonamiento sobre rejillas 2D de ARC-AGI-2 (1x1 a 30x30, colores 0-9); no está pensado para chat general en inglés a pesar del tag `en`.
- El rendimiento absoluto es bajo en términos generales: 11,54 % de Pass@2 y 16,67 % de puntuación oficial sobre 15 tareas, por lo que no debe presentarse como un modelo resuelto para ARC.
- Requiere código externo (`tessera_jepa`) para cargar el encoder y el proyector; no funciona con el pipeline estándar de `transformers` sin ese módulo.
- El TTT debe congelar encoder, proyector y `embed_tokens` para evitar deriva en la alineación texto-visual; ignorar esta guía puede degradar el rendimiento.
- Riesgo de fuga de objetivo en TTT: al reservar un par de demostración como objetivo, solo deben pasarse los pares restantes al encoder.
- No se documentan sesgos específicos, pero al derivar de Qwen3-4B y de un checkpoint afinado sobre rejillas, puede heredar sesgos del corpus original.
- Riesgo de alucinación en la generación de rejillas: la tasa de parseo válido es del 98,08 %, lo que implica que en torno al 2 % de las salidas no son rejillas parseables.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del modelo y su dependencia de código no publicado en el repo principal desaconsejan su uso en producción sin validación adicional.
- No se dispone de información sobre cuantizaciones, por lo que el despliegue en hardware por debajo de 12 GB de VRAM no está soportado de forma documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Send-Off/Tessera-4B
- Modelo base: https://huggingface.co/sorokin/qwen3_4b_grids15_sft139
- Qwen3-4B (backbone original): https://huggingface.co/Qwen/Qwen3-4B
- ARC-AGI-2 (competición): https://arcprize.org/arc-agi/2/
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
