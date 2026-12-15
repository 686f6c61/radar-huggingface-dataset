# PaoAI/Qwen4-35B-A3B-PaoAI-STRIX-GGUF

## Resumen

Qwen4-35B-A3B-PaoAI-STRIX-GGUF es una cuantización comunitaria en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por PaoAI y optimizada específicamente para el APU AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151). El modelo base es un transformer de tipo mixture-of-experts (MoE) con visión multimodal, 35 000 millones de parámetros nominales y una ventana de contexto nativa de 1 048 576 tokens con atención GQA de 8 cabezas. La cuantización se distribuye en cuatro niveles de tronco (Q4, Q5, Q6 y Q8) más dos shards compartidos de embeddings por capa (PLE) que permiten ajustar el consumo de memoria a sistemas de 32, 64 o 128 GB.

La relevancia de esta publicación radica en que desbloquea el contexto de un millón de tokens en hardware de consumo (APU Strix Halo) mediante un motor de inferencia propietario (`paoai-engine:2.1.0`) que evita el coste cuadrático O(N²) del llama.cpp estándar a profundidades de 512K y 1M tokens, donde el motor de referencia agota el tiempo de espera. Incluye decodificación especulativa MTP sin deriva del muestreador (`0.000000` sampler drift) y soporte multimodal mediante un proyector `mmproj-F16.gguf` de 0,90 GB.

La licencia es Apache 2.0, heredada del modelo base. Es una cuantización de la comunidad, no afiliada al equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con visión multimodal; GQA con 8 cabezas |
| Parametros totales | 35B nominales (20 480 458 752 parámetros en los pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1 048 576 tokens (1M) nativo |
| Tipos de cuantizacion | Q4-1.0, Q5-1.0, Q6-1.0, Q8-1.0 (tronco); PLE-Q8_0 y PLE-IQ4_NL (shards compartidos); mmproj-F16 (visión) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalles adicionales de tamaño: el tronco Q4-1.0 ocupa 23,77 GB, Q5-1.0 26,72 GB, Q6-1.0 31,36 GB y Q8-1.0 38,25 GB. Los shards PLE son PLE-Q8_0 (21,77 GB) y PLE-IQ4_NL (11,53 GB). El proyector de visión mmproj-F16.gguf ocupa 0,90 GB. El repositorio completo suma 154,3 GB.

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con atención de consulta agrupada (GQA) de 8 cabezas y una ventana de contexto nativa de 1 048 576 tokens. La cuantización PaoAI reorganiza los 911 tensores del tronco unificado y separa los embeddings por capa (per-layer embeddings, PLE) en shards independientes que se combinan con cualquiera de los cuatro niveles de tronco. Esta modularidad permite que un sistema de 32 GB use Q4-1.0 con PLE-IQ4_NL (35,30 GB totales) mientras que un sistema de 128 GB puede usar Q8-1.0 con PLE-Q8_0 (60,02 GB totales).

El entrenamiento del modelo base (datos, número de tokens, composición del dataset, RLHF/DPO) no está documentado en la información disponible; la model card de esta cuantización solo describe el proceso de cuantización y el motor de inferencia. La innovación técnica destacable es el motor `paoai-engine:2.1.0` (de código privado, distribuido como contenedor `ghcr.io/guevae2/paoai-engine:2.1.0`), que implementa decodificación especulativa MTP con `n_max=2` y lista de borradores de 65K, logrando `0.000000` de deriva del muestreador y evitando el coste O(N²) del llama.cpp estándar a contextos de 512K y 1M tokens. La cuantización usa imatrix para preservar la calidad (KLD frente a BF16 de 0,040448 en Q4 con PLE-Q8_0 y 0,019371 en Q8).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multimodal: pipeline `image-text-to-text` con proyector `mmproj-F16.gguf` (visión).
- Modo de razonamiento extendido ("think"): la model card reporta métricas específicas de carga "8K Think".
- Contexto ultra-largo: 1 048 576 tokens con atención GQA=8, verificado con pruebas de aguja (needle) a 64K, 256K, 512K y 1M.
- Decodificación especulativa MTP (multi-token prediction) para acelerar la generación.
- Soporte de cuantización modular con shards PLE intercambiables según presupuesto de memoria.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de documentos extensos en local: con 1M tokens de contexto y velocidades de 1 550 pp / 46,9 tg a contexto completo, el modelo puede procesar libros completos, expedientes o bases de código enteras en un único prompt sobre un APU Strix Halo de 128 GB, sin fragmentación ni recuperación externa.
- Asistente de programación con edición de código: los benchmarks de carga "8K Edit" reportan 127,3–161,7 t/s de generación según el nivel, lo que permite iteraciones rápidas de edición sobre repositorios medianos en un equipo de escritorio.
- Procesamiento multimodal de imágenes y texto: el proyector `mmproj-F16.gguf` habilita tareas image-text-to-text (descripción de imágenes, extracción de información de capturas o documentos escaneados) en el mismo contenedor que el modelo de texto.
- Despliegue en estaciones de trabajo con 32 GB: la combinación Q4-1.0 + PLE-IQ4_NL (35,30 GB) verificada con `MemorySwapMax=0` a 30 GB permite ejecutar el modelo con contexto de 131 072 tokens por defecto en un APU de 32 GB, adecuado para prototipado y pruebas de concepto.
- Investigación sobre atención de contexto largo: las pruebas de aguja a 64K, 256K, 512K y 1M con velocidades medidas permiten estudiar el comportamiento de modelos MoE a profundidades extremas sin infraestructura de datacenter.
- Evaluación comparativa de cuantizaciones: los cuatro niveles con métricas KLD frente a BF16 (0,040448 en Q4 hasta 0,019371 en Q8) y porcentaje de coincidencia Top-1 (91,88%–94,46%) sirven para calibrar el compromiso calidad/memoria antes de desplegar en producción.
- Servicio de inferencia compatible con endpoints: el tag `endpoints_compatible` y el formato GGUF permiten integrarlo en servidores de inferencia existentes (llama.cpp, Ollama) para aplicaciones conversacionales en inglés.

## Benchmarks y rendimiento

Los benchmarks publicados son de rendimiento de inferencia (velocidad y calidad de cuantización), no de tareas académicas como MMLU o HumanEval. No se han publicado resultados de benchmarks de tareas en la información disponible.

Calidad de cuantización frente a BF16 (4×4096 KLD y coincidencia Top-1):

| Nivel | KLD vs BF16 | Same Top-1 |
|---|---|---|
| STRIX-Q4-1.0 | 0,040448 (Q8) / 0,042246 (IQ4) | 91,88% / 92,07% |
| STRIX-Q5-1.0 | 0,028603 | 93,28% |
| STRIX-Q6-1.0 | 0,021374 | 94,06% |
| STRIX-Q8-1.0 | 0,019371 | 94,46% |

Rendimiento medido en Strix Halo de 128 GB (gfx1151, KV en F16, `-b 8192 -ub 8192`, MTP `n_max=2`, pp/tg en t/s):

| Emparejamiento | 8K prosa | 8K código | 8K edición | 64K needle | 256K needle | 512K needle | 1M |
|---|---|---|---|---|---|---|---|
| Q4-1.0 + PLE-IQ4_NL | 2 300,2 / 71,1 | 2 301,1 / 71,5 | 2 286,6 / 161,7 | 2 294,6 / 63,6 | 2 086,3 / 58,4 | — | — |
| Q4-1.0 + PLE-Q8_0 | 2 293,2 / 74,9 | 2 290,5 / 69,8 | 2 299,1 / 127,9 | 2 286,1 / 68,8 | 2 071,9 / 68,3 | 1 806,3 / 58,6 | 1 550,4 / 46,9 |
| Q5-1.0 + PLE-Q8_0 | 2 089,1 / 79,9 | 2 087,9 / 67,4 | 2 093,5 / 156,0 | 2 100,6 / 70,0 | 1 894,3 / 58,5 | 1 699,3 / 55,9 | 1 465,1 / 46,0 |
| Q6-1.0 + PLE-Q8_0 | 2 086,6 / 69,9 | 2 087,8 / 65,1 | 2 086,7 / 146,9 | 2 094,9 / 63,2 | 1 890,2 / 61,1 | 1 683,6 / 52,2 | 1 460,4 / 45,1 |
| Q8-1.0 + PLE-Q8_0 | 2 328,2 / 65,9 | 2 364,6 / 61,8 | 2 361,9 / 141,1 | 2 335,4 / 61,8 | 2 095,4 / 53,8 | 1 844,4 / 47,2 | 1 579,4 / 43,7 |

Comparativa del motor PaoAI frente a llama.cpp estándar (Q4-1.0 + PLE-Q8_0 frente a UD-Q4_K_XL + PLE-Q8_0):

| Profundidad | llama.cpp stock (pp/tg) | PaoAI engine-35b (pp/tg) | Aceleración pp | Aceleración tg |
|---|---|---|---|---|
| 8K (prosa) | 1 162,2 / 51,8 | 2 290,9 / 74,1 | 1,97× | 1,43× |
| 64K | 836,5 / 37,6 | 2 286,1 / 68,8 | 2,73× | 1,83× |
| 256K | 383,7 / 18,4 | 2 071,9 / 68,3 | 5,40× | 3,71× |
| 512K | timeout (>1 800 s, O(N²)) | 1 806,3 / 58,6 | desbloqueado | desbloqueado |
| 1M | timeout (>1 800 s, O(N²)) | 1 550,4 / 46,9 | desbloqueado | desbloqueado |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,30 GB (Q4-1.0 + PLE-IQ4_NL) para sistemas de 32 GB; 45,54 GB (Q4-1.0 + PLE-Q8_0) para 64 GB; hasta 60,02 GB (Q8-1.0 + PLE-Q8_0) para 128 GB. El proyector de visión añade 0,90 GB.
- GPU/APU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). El repositorio está optimizado para esta plataforma; no se documenta compatibilidad con GPU NVIDIA o Apple Silicon en la información disponible.
- Configuraciones verificadas: 32 GB con `MemorySwapMax=0` a 30 GB de tope (2 279,3 pp / 65,2 tg a 64K, contexto por defecto 131 072); 64 GB con `MemorySwapMax=0` a 60 GB de tope (2 282,8 pp / 63,3 tg a 64K, contexto por defecto 262 144); 128 GB con cualquier nivel Q4–Q8 y contexto completo de 1 048 576 tokens.
- Opciones de despliegue: contenedor `ghcr.io/guevae2/paoai-engine:2.1.0` (motor propietario); el formato GGUF es compatible con llama.cpp y, presumiblemente, Ollama, aunque las velocidades publicadas corresponden al motor PaoAI.
- Latencia y throughput: 2 286–2 299 pp / 68–127 tg a 8K–64K; 1 550 pp / 46,9 tg a 1M tokens en el nivel Q4. La decodificación especulativa MTP con `n_max=2` y lista de borradores de 65K es la responsable de las aceleraciones de 1,43× a 3,71× frente a llama.cpp estándar.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se documentan resultados de benchmarks de tareas ni de otros modelos de la misma categoría o tamaño). Comparativa no disponible.

## Limitaciones y advertencias

- Idiomas: solo inglés (`en`); no se documenta soporte multilingüe.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo base de Qwen, hereda los sesgos del entrenamiento original, pero no se detallan.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de veracidad ni de tareas de razonamiento en la model card.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el motor de inferencia `paoai-engine:2.1.0` es de código privado y su licencia de uso no está documentada; las velocidades publicadas dependen de ese motor.
- Hardware: optimizado exclusivamente para AMD Strix Halo (gfx1151); el rendimiento en otras plataformas no está verificado y las métricas de contexto largo (512K, 1M) solo se han medido en 128 GB.
- Contexto: aunque el contexto nativo es de 1M tokens, las pruebas de aguja a 1M muestran una caída de velocidad de generación a 43,7–46,9 t/s frente a 61,8–79,9 t/s a 8K; la calidad de recuperación a profundidades extremas no está cuantificada con métricas de precisión.
- Cuantización comunitaria: no afiliada al equipo de Qwen; la calidad de Q4-1.0 presenta un KLD de 0,040448 frente a BF16 y un 91,88% de coincidencia Top-1, lo que implica una degradación medible respecto al modelo original.
- Shards PLE: el emparejamiento de tronco y shard debe respetarse (PLE-IQ4_NL solo verificado hasta 256K en 32 GB; PLE-Q8_0 necesario para 512K y 1M).
- No se documenta soporte de tool calling, function calling ni agentes, lo que limita su uso en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/PaoAI/Qwen4-35B-A3B-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia (contenedor): ghcr.io/guevae2/paoai-engine:2.1.0
- Licencia: LICENSE (Apache 2.0) en el repositorio del modelo
- Imagen de benchmarks: assets/benchmark-table-35b-v1.png en el repositorio del modelo
