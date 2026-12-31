# xero0000/Qwen4-Alembic-Flash-10B

## Resumen
Qwen4-Alembic-Flash-10B es un modelo MoE híbrido de 10.2B parámetros totales y 3.1B activos, desarrollado por el usuario xero0000 y derivado del modelo base Qwen/Qwen4-35B-A3B y de xero0000/Qwen4-35B-Alembic-v6. Combina 64 expertos enrutados más un experto compartido con una arquitectura de memoria lineal: 30 capas GatedDeltaNet y 10 capas de atención completa QSA, además de un cabezal MTP nativo en el bloque 40.

El modelo está orientado a la programación de sistemas y a entornos de enjambre («swarm») con hasta 256 flujos de código concurrentes, y se distribuye en formato GGUF con cuantizaciones de 3 y 4 bits. Su propuesta diferencial es caber en GPUs de consumo de 8 GiB y en dispositivos Android de gama alta mediante el motor Expert Streaming Engine, con compresión de caché KV LastKV y cuantización BC5_TMU.

La relevancia actual reside en que ofrece una alternativa MoE de bajo consumo de VRAM para tareas de ingeniería verificables por ejecución, aunque su ecosistema depende de un motor de inferencia propio y de un entrenador local también propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas GatedDeltaNet (memoria lineal) + 10 capas QSA de atención completa; 64 expertos enrutados + 1 experto compartido; Per-Layer Embedding Engram; cabezal MTP nativo (bloque 40) |
| Parametros totales | 11.119.298.432 (según metadatos del Hub; la model card indica 10.2B) |
| Parametros activos | 3.1B |
| Longitud de contexto | No disponible de forma explícita; los experimentos citados usan 4K por flujo (256 flujos = 1.048.576 tokens agregados) y 32K por slot en configuraciones de 8 slots |
| Tipos de cuantizacion | GGUF: UD-IQ4_XS e IQ3_XXS (mencionadas en la model card); otras no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors según los metadatos del Hub, aunque el repositorio se describe como GGUF) |

## Arquitectura y entrenamiento
La arquitectura es una mezcla de expertos híbrida entre SSM y atención: 30 capas GatedDeltaNet con memoria lineal frente a 10 capas de atención completa QSA, lo que reduce el coste de la caché KV en contextos largos. Sobre esa base se añade un Per-Layer Embedding Engram y un cabezal MTP (Multi-Token Prediction) en el bloque 40, que habilita decodificación especulativa. El enrutamiento usa 64 expertos más un experto compartido, con 3.1B parámetros activos por token.

El proceso de entrenamiento descrito es una destilación con ablaciones A/B realizadas localmente en tres GPUs de consumo (RTX 3060 Ti 8G, RTX 2080 SUPER 8G y RTX 3080 10G, 26 GB de VRAM total) mediante la herramienta ese-moe-trainer, partiendo del profesor xero0000/Qwen4-35B-Alembic-v6. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Como innovaciones técnicas destacan la compresión de caché KV LastKV (donante de 10 capas a 1 capa, factor 38,8), el streaming de expertos del motor ESE, la cuantización BC5_TMU apoyada en unidades de textura y el soporte de «fast-weights» y aprendizaje continuo.

## Capacidades
- Generación de texto en inglés con modo conversacional.
- Programación de sistemas: C, C++, Rust, CUDA, intrínsecos SIMD y optimización con AVX2/FMA.
- Depuración y reparación multiarchivo de repositorios.
- Ingeniería inversa de binarios y verificación de pruebas formales.
- Razonamiento multi-salto y tareas algorítmicas.
- Decodificación especulativa mediante cabezal MTP.
- Escalado en enjambre: hasta 256 flujos concurrentes de 4K de contexto según la model card.
- Soporte de streaming de expertos y cuantización de estado SSM (--ssm-state-q8) en ESE.
- No se documentan capacidades de visión, audio ni tool calling nativo.

## Casos de uso
- Enjambres de agentes de código a gran escala: usar 256 flujos simultáneos de 4K de contexto en 22,25 GiB de VRAM permite paralelizar revisiones o generaciones independientes en un mismo equipo de tres GPUs de consumo.
- Programación CUDA en producción: el modelo se ha evaluado compilando reducciones warp shuffle con nvcc -O3, por lo que encaja en pipelines de generación y corrección de kernels.
- Mantenimiento de código Rust concurrente: soporta la generación de anillos SPSC sin bloqueo y estructuras multihilo compiladas con rustc -O.
- Ingeniería inversa y auditoría de binarios C: la tarea de reverse engineering en sala limpia con verificación por ejecución es uno de sus puntos fuertes declarados.
- Generación de código SIMD optimizado: productos escalares AVX2 no alineados y dequantizadores de bloques q4_0 con precisión bit a bit.
- Asistente de programación en Android de gama alta: con IQ3_XXS alcanza 14,36 tok/s de decodificación y 65,40 tok/s de prefill en un Galaxy S25 Ultra, útil para asistencia puntual sin nube.
- Validación de motores de expresiones regulares y asignadores de memoria: la model card incluye pruebas con fuzzing de 150 pasos sobre un asignador de caché KV con Copy-on-Write.

## Benchmarks y rendimiento

| Modelo | Arquitectura y cuantización | Tamano GGUF (GPU) | flash_eval_32 pass@1 | Enjambre k=4 / k=8 | Gauntlet de sistemas (1-shot → enjambre) | Decodificación (tok/s) |
|---|---|---|---|---|---|---|
| Qwen4-Alembic-Flash-10B (UD-IQ4_XS) | 10,2B MoE (3,1B act., 64E) | 6,51 GiB (5,83 GiB) | 34,4% (11/32, r=0,424) | 46,9% / 50,0% | 4/6 (66,7%) → 5/6 (83,3%) | 96,4 (127,4 con MTP) |
| Qwen4-Alembic-Flash-10B (IQ3_XXS) | 10,2B MoE (3,1B act., 64E) | 4,85 GiB (4,31 GiB) | 25,0% (8/32, r=0,347) | Cuantización de enjambre de 256 flujos | No evaluado | 104,7 (135,6 con MTP) |
| Gemma-4-12B-IT | 12,2B denso, IQ4_XS | 5,94 GiB | 28,1% (9/32, r=0,305) | — | 0/6 (0,0%) | 27,2 |
| Qwen3.5-9B | 9,0B denso, Q4_K_M | 5,29 GiB | 25,0% (8/32, r=0,259) | — | 0/6 (0,0%) | 68,0 |
| Qwen4-Alembic-Flash-6.5B (v1) | 6,5B MoE (2,7B act., 32E) | 4,33 GiB | 15,6% (5/32, r=0,190) | — | 0/6 → 2/6 (33,3%) | 100,1 |
| DeepSeek-R1-0528-Qwen3-8B | 8,2B denso, Q4_K_M | 4,68 GiB | 12,5% (4/32, r=0,153) | — | 0/6 (0,0%) | 72,1 |
| Seed-Coder-8B-Reasoning | 8,2B denso, Q4_K_M | 4,72 GiB | 9,4% (3/32, r=0,094) | — | 0/6 (0,0%) | 80,6 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. Todos los datos anteriores proceden de la model card del autor y se han obtenido con el motor ESE en GPUs de consumo, no en configuraciones estándar de evaluación.

## Requisitos de hardware
- VRAM en inferencia: 4,31 GiB con IQ3_XXS + LastKV y 5,83 GiB con UD-IQ4_XS con token_embd en CPU, según la model card.
- Cabe en GPUs de consumo de 8 GiB (RTX 3060 Ti, RTX 2080 SUPER, RTX 3080 10G) y en Android de gama alta con 12 GB (Galaxy S25 Ultra).
- Configuración agregada documentada: 22,25 GiB de VRAM pico para 256 flujos en tres GPU (7,02 + 7,00 + 8,76 GiB); 8 slots × 32K en unos 380 MiB con BC5_TMU; 80 slots × 4K = 328K en una GPU de 8 GiB con compresión 38,8×.
- Despliegue: motor Expert Streaming Engine (ESE v2.19.0+) con opciones -ctk bc5_tmu, -ctv bc5_tmu, --lastkv, --gdn-cartridge, --spec-type mtp y --moe-topk-alpha, con ESE Studio Desktop y Android LAN Remote. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 96,4 tok/s decodificación (127,4 con MTP) en UD-IQ4_XS y 104,7 tok/s (135,6 con MTP) en IQ3_XXS; 484,1 tok/s agregados en el enjambre de 256 flujos; 14,36 tok/s de decodificación y 65,40 tok/s de prefill en Galaxy S25 Ultra.

## Comparativa con modelos similares

| Criterio | Qwen4-Alembic-Flash-10B | Gemma-4-12B-IT | Qwen3.5-9B |
|---|---|---|---|
| Parámetros | 10,2B totales / 3,1B activos (MoE) | 12,2B densos | 9,0B densos |
| Contexto | 4K por flujo en los experimentos de enjambre; 32K por slot en 8 slots | 24K por slot citado; requiere bajar a 8K por OOM en 8 GiB | 24K en 4 slots |
| Rendimiento evaluado | 34,4% en flash_eval_32; 4/6 en gauntlet | 28,1%; 0/6 | 25,0%; 0/6 |
| Licencia | Apache 2.0 | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Motor de inferencia | ESE propio | Genérico (no especificado) | Genérico (no especificado) |

## Limitaciones y advertencias
- Entrenado y evaluado solo en inglés; no hay datos sobre otros idiomas.
- Sesgos conocidos no documentados en la información disponible.
- Riesgo de alucinación no cuantificado; los benchmarks se basan en tareas verificadas por ejecución, lo que no implica fiabilidad en texto libre.
- Requiere el motor ESE, con dependencias específicas de CUDA y Rust, para aprovechar el streaming de expertos, LastKV y BC5_TMU; el rendimiento fuera de ese motor no está documentado.
- La cuantización IQ3_XXS degrada la precisión: 25,0% frente a 34,4% en UD-IQ4_XS en la misma evaluación.
- El proceso de entrenamiento fue local en tres GPU de consumo con ablaciones no publicadas en detalle; no hay número de tokens ni composición de datos.
- No se documentan capacidades de tool calling ni de agentes en el sentido de la API de function calling.
- Los modelos comparados registran 0/6 en el gauntlet de sistemas, lo que sugiere una evaluación muy sesgada hacia el dominio del modelo propio; conviene contrastar con cifras externas.
- Licencia Apache 2.0: uso comercial permitido en principio, aunque el ecosistema de herramientas asociado (ESE, ese-moe-trainer) no tiene licencia indicada en la información disponible.

## Enlaces
- https://huggingface.co/xero0000/Qwen4-Alembic-Flash-10B
- https://huggingface.co/xero0000/Qwen4-35B-Alembic-v6
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/xero00000/expert-streaming-engine
- https://github.com/xero00000/ese-moe-trainer
- https://discord.gg/A7cHGupjKx
- media/alembic_flash_10b_256stream_zoom.mp4
- media/zoom_01s.png
- media/zoom_16s.png
- media/alembic_flash_10b_vs_peers.png
- media/alembic_flash_systems_gauntlet.png
