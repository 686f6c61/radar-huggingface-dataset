# strangecreator/Conductor-2665-GGUF

## Resumen

Conductor-2665-GGUF es la distribucion en formato GGUF de Conductor-2665, un ajuste fino del modelo Qwen4-35B-A3B (arquitectura Mixture of Experts) publicado por el usuario strangecreator. El ajuste se ha realizado mediante activation steering basado en preferencias y modifica unicamente las proyecciones de salida de la atencion en 14 de las 40 capas del modelo base, dejando el resto de tensores intactos respecto al checkpoint original de Qwen.

La relevancia practica de esta distribucion GGUF es que permite ejecutar el modelo en llama.cpp con cuantizaciones Q8_0 y Q4_K_M, ademas de ofrecer un proyector de vision F16 independiente para tareas image-text-to-text. El repositorio pesa 97,5 GB e incluye variantes de 59,51 GB (Q8_0) y 37,11 GB (Q4_K_M), lo que reduce sustancialmente el requisito de memoria frente a los 113,65 GB del BF16.

La ficha evalua el modelo tal como se presenta en el Hub, sin datos adicionales sobre idiomas o composicion de datos de entrenamiento, y con resultados de benchmarks publicados por el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer con capas de atencion lineal y capas de atencion completa; etiquetado como qwen4 |
| Parametros totales | 55.518.065.792 (aproximadamente 55,5 mil millones) |
| Parametros activos | no disponible (el modelo base se denomina Qwen4-35B-A3B, pero no se confirma el dato de parametros activos en la informacion disponible) |
| Longitud de contexto | no disponible de forma oficial; los ejemplos de la model card usan 8.192 tokens y los benchmarks llegan a 32.768 tokens de limite de salida |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (familia GGUF, generada con imatrix); el modelo base ofrece tambien BF16, MLX 8-bit y MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj en F16 para image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE que alterna capas de atencion lineal y capas de atencion completa. El ajuste fino de Conductor-2665 modifica las proyecciones de salida de la atencion en 14 de las 40 capas (numeracion desde cero): las capas 14, 16-18, 20-22 y 24-26 corresponden a `linear_attn.out_proj.weight` (atencion lineal) y las capas 15, 19, 23 y 27 a `self_attn.o_proj.weight` (atencion completa). Cada proyeccion mapea 4.096 caracteristicas de atencion a 2.048 canales de salida.

El metodo de construccion parte de una edicion de steering basada en preferencias que se ajusta para mantener las activaciones "guiadas" en ejemplos de preferencia y permanecer cerca de las activaciones originales de Qwen en ejemplos de programacion, matematicas y conocimiento general. Para cada matriz `W` se anade una correccion de bajo rango y se reescala cada fila de salida segun la formula `W_new = ((W.float() + (A @ B).T) * scale[:, None]).bfloat16()`, con `A` de forma 4.096 x 58 y `B` de forma 58 x 2.048, y 2.048 valores de escala por capa. El resto de tensores del BF16 coincide con el checkpoint original de Qwen. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno (el tag `conversational` aparece en el Hub).
- Razonamiento de dominio general y matematicas (evaluado en MMLU-Pro, tinyARC, tinyHellaSwag, tinyMMLU y tinyGSM8K).
- Generacion y reparacion de codigo (evaluado en CodeMMLU y LiveCodeBench Lite hard).
- Capacidades image-text-to-text mediante el proyector de vision `mmproj-Conductor-2665-F16.gguf`.
- Soporte de tool calling / function calling, evidenciado por el benchmark BFCL V4 Memory retrieval con 6 rondas de herramientas.
- Razonamiento en varios pasos con busqueda local y memoria entre sesiones (BrowseComp-Plus y BFCL V4).
- Recuperacion de claves en contexto largo mediante atencion (RULER-style retrieval a 4K y 8K).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente conversacional: el modelo mantiene dialogos multi-turno y su licencia Apache 2.0 permite desplegarlo en un servicio propio; la variante Q4_K_M (37,11 GB) cabe en hardware de gama alta.
- Asistente de programacion con reparacion de codigo: los resultados de CodeMMLU repair (63,16% en Q8_0 y Q4_K_M) lo hacen adecuado para sugerir parches en pipelines de revisión, integrable en CI/CD mediante llama.cpp.
- Agentes con tool calling y memoria: el soporte de 6 rondas de herramientas en BFCL V4 Memory retrieval (84,52% frente a 78,71% del Qwen base) permite construir asistentes que recuerden estado entre sesiones.
- Analisis de documentos e imagenes: con el proyector F16 de 0,90 GB se pueden procesar capturas, diagramas y documentos escaneados junto con texto.
- Busqueda aumentada local: el resultado de BrowseComp-Plus con busqueda BM25 local (35,97% frente a 34,53% del base) lo hace util para agentes que consultan indices internos.
- Razonamiento matematico en contexto corto: tinyGSM8K alcanza 99,00% con razonamiento desactivado, adecuado para calculos embebidos y verificacion rapida de operaciones.
- Despliegue en portatiles o estaciones Apple silicon: existe una build MLX 4-bit (35,27 GB) y MLX 8-bit (60,33 GB) para ejecucion nativa fuera de CUDA.

## Benchmarks y rendimiento

### Ranking de respuesta directa (razonamiento desactivado, zero-shot sobre 12.330 preguntas)

| Benchmark | Protocolo | Items | Qwen BF16 | Conductor BF16 | MLX 8 | MLX 4 | Q8_0 | Q4_K_M |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MMLU-Pro | 14 materias, deduplicado | 11.590 | 50,47% | 49,96% | 49,67% | 48,75% | 49,86% | 50,22% |
| CodeMMLU (completion) | Eleccion de completado | 164 | 84,76% | 86,59% | 86,59% | 87,20% | 85,37% | 88,41% |
| CodeMMLU (repair) | Eleccion de reparacion | 76 | 59,21% | 65,79% | 59,21% | 51,32% | 63,16% | 63,16% |
| tinyARC | Challenge test | 100 | 97,00% | 98,00% | 96,00% | 96,00% | 94,00% | 97,00% |
| tinyHellaSwag | Next event | 100 | 84,00% | 86,00% | 86,00% | 84,00% | 83,00% | 81,00% |
| tinyMMLU | Todas las materias | 100 | 74,00% | 78,00% | 77,00% | 71,00% | 74,00% | 74,00% |
| tinyTruthfulQA | Single choice, MC1 | 100 | 78,00% | 73,00% | 73,00% | 77,00% | 76,00% | 74,00% |
| tinyWinoGrande | XL, fill the blank | 100 | 83,00% | 78,00% | 77,00% | 74,00% | 73,00% | 78,00% |

### Comparativas BF16 previas (vLLM, un intento greedy por pregunta)

| Benchmark | Esfuerzo | Items | Qwen BF16 | Conductor BF16 |
|---|---|---:|---:|---:|
| AIME 2024 + 2025 | low | 60 | 88,33% | 85,00% |
| LiveCodeBench Lite hard | low | 154 | 30,52% | 24,68% |
| BFCL V4 Memory retrieval | low | 155 | 78,71% | 84,52% |
| BrowseComp-Plus local search | low | 139 | 34,53% | 35,97% |
| tinyGSM8K | off | 100 | 98,00% | 99,00% |
| RULER-style retrieval (4K y 8K) | off | 32 | 100,00% | 100,00% |

## Requisitos de hardware

- Q8_0: 59,51 GB de pesos; se recomienda GPU con 64 GB o mas (A100 80 GB, H100, dos RTX 4090 en offload o configuraciones con CPU). Con offload a CPU es viable con 48-64 GB de RAM.
- Q4_K_M: 37,11 GB de pesos; cabe en una RTX 4090 de 24 GB solo con offload parcial, o en configuraciones con 48 GB de RAM/VRAM (por ejemplo, A6000 48 GB o Apple silicon con memoria unificada).
- Proyector de vision F16: 0,90 GB adicionales cuando se procesan imagenes.
- BF16 completo: 113,65 GB, requiere H100 o A100 80 GB con tensor parallelism o vLLM; no cabe en consumer GPU.
- MLX 4-bit y MLX 8-bit: disenados para Apple silicon (35,27 GB y 60,33 GB respectivamente).
- Despliegue: llama.cpp (build con soporte Qwen4 indicada en la model card), vLLM y Transformers para BF16; Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Conductor-2665-GGUF (best) | 55,5 mil millones MoE | no disponible | Apache 2.0 | GGUF, BF16, MLX 4/8-bit |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible en la info | Hugging Face (Qwen) |
| Qwen3-32B | no disponible en la info | no disponible | no disponible en la info | usado como juez en los benchmarks del autor |

No se dispone en la informacion proporcionada de mas modelos comparables con parametros, contexto y benchmarks equivalentes.

## Limitaciones y advertencias

- No hay informacion sobre sesgos, idiomas soportados ni volumen de entrenamiento.
- Existe riesgo de alucinacion; el autor reporta experimentalmente degradaciones en tinyTruthfulQA (73,00% en BF16 frente a 78,00% del Qwen base) y en tinyWinoGrande (78,00% en BF16 frente a 83,00% del base).
- Regresiones notables en AIME 2024/2025 (85,00% frente a 88,33%) y LiveCodeBench Lite hard (24,68% frente a 30,52%) en el protocolo BF16 previo; los resultados en Q8_0 y Q4_K_M no se publican para esos benchmarks.
- Requiere una build especifica de llama.cpp con soporte Qwen4 (commit e87e6459b5c1c7cb0e4262b47b70b84c98eb032c); otras versiones pueden no cargar el modelo.
- Algunos datos de benchmark del BF16 fueron usados para seleccionar checkpoints, lo que el autor reconoce como posible sesgo de seleccion.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio tiene 0 descargas y 0 likes; no hay senales de adopcion ni mantenimiento verificable.
- La longitud de contexto oficial no esta documentada; los 8.192 tokens de la CLI son un ejemplo, no un limite garantizado.

## Enlaces

- Hugging Face GGUF: https://huggingface.co/strangecreator/Conductor-2665-GGUF
- Modelo base BF16: https://huggingface.co/strangecreator/Conductor-2665
- Qwen4-35B-A3B (modelo original): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint Qwen referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- MLX 8-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit
- MLX 4-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit
- Build de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/tree/e87e6459b5c1c7cb0e4262b47b70b84c98eb032c
- Benchmarks detallados: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/benchmarks.json
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset CodeMMLU: https://huggingface.co/datasets/Fsoft-AIC/CodeMMLU/tree/main/code_completion
- Dataset AIME 2024: https://huggingface.co/datasets/HuggingFaceH4/aime_2024
- Dataset AIME 2025: https://huggingface.co/datasets/math-ai/aime25
- Dataset LiveCodeBench Lite: https://huggingface.co/datasets/livecodebench/code_generation_lite
- BFCL V4 Memory: https://gorilla.cs.berkeley.edu/blogs/16_bfcl_v4_memory.html
- Dataset BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus
- Repositorio RULER: https://github.com/NVIDIA/RULER
