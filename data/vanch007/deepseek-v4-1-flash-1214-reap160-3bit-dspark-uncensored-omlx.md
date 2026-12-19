# vanch007/DeepSeek-V4.1-Flash-1214-REAP160-3bit-DSpark-Uncensored-oMLX

## Resumen

DeepSeek-V4.1-Flash-1214-REAP160-3bit-DSpark-Uncensored-oMLX es una compilación comunitaria del modelo DeepSeek-V4.1-Flash-1214 (754B parámetros en su versión original, arquitectura MoE) optimizada para ejecutarse de forma nativa en Apple Silicon con 128 GB de memoria unificada. El autor, vanch007, aplica técnicas de poda de expertos (REAP), cuantización de 3 bits en formato MLX, decodificación especulativa DSpark de 3 capas y una abliteración quirúrgica por capas para eliminar rechazos.

El resultado es un modelo que cabe en 103 GiB de RAM activa sin swap, manteniendo capacidades de generación de código, JSON agéntico, chino e inglés y renderizado 3D con Three.js. El repositorio ocupa 221,2 GB e incluye un motor de embeddings Engram almacenado en NVMe interno para no consumir RAM residente.

Es relevante porque demuestra que un modelo MoE de escala masiva puede ejecutarse en hardware de consumo Apple con latencias competitivas (21,2 tok/s en decodificación, 11,4 s en prefill de 2K contexto) frente a alternativas GGUF de 2 bits en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con decodificación especulativa DSpark de 3 capas |
| Parametros totales | 31.350.498.514 (pesos del checkpoint cuantizado; modelo base original: 754B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado hasta 6K en benchmarks del autor) |
| Tipos de cuantizacion | 3-bit MLX (group_size=128); Engram en 4-bit NVMe (group_size=64) |
| Idiomas soportados | no disponibles (el autor menciona chino e inglés en el conjunto de calibración) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), split safetensors para Engram |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE de 754B parámetros. Esta versión aplica poda REAP de expertos (de 384 a 160 expertos, reduciendo un 58,3% los parámetros MoE), calibrada sobre un conjunto equilibrado de Web/HTML5/Three.js, Python/código y chino/inglés. Posteriormente se cuantiza a 3 bits en MLX con group_size=128.

Incluye decodificación especulativa nativa de 3 capas DSpark, un módulo Engram de 4 bits almacenado en NVMe interno (sin consumo de RAM residente) y abliteración quirúrgica en las capas 18, 22, 24, 26 y 27 con fuerza 0,85 sobre `attn.wo_b` y `shared_experts.w2`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Generación de código (Python, JavaScript) y JSON agéntico.
- Generación de escenas 3D con Three.js y WebGL (6/8 renders sin errores en benchmarks del autor).
- Decodificación especulativa DSpark de 3 capas para acelerar la inferencia.
- Modo sin censura (0/2 rechazos en pruebas U1/U2 del autor).
- Soporte de contexto largo (probado hasta 6K tokens).
- No se menciona soporte explícito de tool calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Generación de escenas 3D interactivas: el modelo produce HTML/WebGL con Three.js; en las pruebas del autor logra 6 de 8 renders sin errores, adecuado para prototipado de visualizaciones 3D en local.
- Asistencia de programación en local: con 21,2 tok/s de decodificación en M3 Max 128GB, es viable para autocompletado y generación de scripts Python sin conexión a la nube.
- Generación de JSON estructurado para pipelines agénticos: el autor valida JSON agéntico en su suite de calibración; útil para orquestación de herramientas en entornos sin API externa.
- Investigación sobre poda de MoE: el checkpoint sirve como referencia reproducible de REAP (384→160 expertos) para estudiar el impacto de la poda en calidad.
- Evaluación de abliteración quirúrgica: útil para investigadores que comparan métodos de eliminación de rechazos por capas y su efecto en tareas de código y 3D.
- Despliegue en Apple Silicon con memoria limitada: con 103 GiB activos y 0 swap, permite ejecutar un modelo de escala masiva en un Mac de 128 GB sin depender de servidores.
- Procesamiento multilingüe inglés/chino en local: adecuado para tareas de generación de texto en ambos idiomas sin servicios externos.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M3 Max 128GB con NVMe interno:

| Modelo | Motor | RAM activa | Velocidad voxel | Contexto 2K | HTML completo | Renders 3D sin error | Rechazo U1/U2 |
|---|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1 REAP160 3-bit Uncensored (este) | oMLX main | 103 GiB (0 swap) | 21,2 tok/s | 11,4 s | 7/8 | 6/8 | 0/2 |
| Unsloth UD-IQ2_XXS (2-bit GGUF, 280 GiB) | llama.cpp Metal | mmap | 5,4 tok/s | 65,6 s | 7/8 | 6/8 | 0/2 |
| Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp | oMLX + MTP | 29 GiB | 65,5 tok/s | 4,4 s | 6/8 | 2/8 | 0/2 |

Con `iogpu.wired_limit_mb=114688`, el autor reporta 31,35 tok/s en generación 3D sostenida (+48%) y 22,04 s en contexto de 6K tokens.

## Requisitos de hardware

- VRAM/RAM: 103 GiB activos en Apple Silicon con 128 GB de memoria unificada, 0 GB de swap.
- GPU recomendadas: Apple M3 Max 128GB (probado); no se han probado GPUs NVIDIA.
- Cabe en GPU de consumo: solo en Apple Silicon de 128 GB; no en RTX 4090 (24 GB) ni similares.
- Despliegue: requiere `jundot/omlx` main con PR #5780, #6467 y #6477 (CED + A8 + Fused Metal + 3-Layer DSpark + DiskEngramEmbedding).
- Almacenamiento: repositorio de 221,2 GB; el autor recomienda NVMe interno para el streaming de Engram.
- Ajuste del sistema: `sudo sysctl iogpu.wired_limit_mb=114688` para evitar thrashing en el límite Metal.
- Latencia/throughput: 21,2 tok/s (decodificación), 11,4 s (prefill 2K), 22,04 s (contexto 6K).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento 3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (REAP160 3-bit MLX) | 31,35B en checkpoint (base 754B) | no disponible (probado 6K) | 6/8 renders | MIT | Hugging Face, MLX |
| Unsloth UD-IQ2_XXS (2-bit GGUF) | 754B base | no disponible | 6/8 renders | no disponible | GGUF, llama.cpp |
| Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp | 35B (MoE A3B) | no disponible | 2/8 renders | no disponible | oMLX |

## Limitaciones y advertencias

- El modelo ha sido abliterado (eliminación de rechazos); puede generar contenido sensible sin filtros, lo que supone un riesgo en producción.
- La poda REAP de 384 a 160 expertos puede degradar capacidades no evaluadas en el conjunto de calibración del autor.
- La cuantización a 3 bits introduce pérdida de precisión frente al modelo original en punto flotante.
- Solo se ha validado en Apple M3 Max 128GB con oMLX; no hay datos de despliegue en otras plataformas.
- Requiere una versión específica de oMLX (`main` con PRs concretos), lo que limita la portabilidad.
- El repositorio ocupa 221,2 GB, lo que exige almacenamiento considerable.
- No se dispone de información sobre sesgos, idiomas oficialmente soportados ni restricciones de uso comercial más allá de la licencia MIT.
- El autor reporta 285 descargas y 1 like, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/DeepSeek-V4.1-Flash-1214-REAP160-3bit-DSpark-Uncensored-oMLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Benchmark 3D del autor: https://github.com/ivanfioravanti/8-world-voxel-benchmark
- Hilo de comparación en X: https://x.com/vanchYe/status/2132982929446031495
