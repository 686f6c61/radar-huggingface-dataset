# uptimegirl/furl-retrieve-0.6b-apache

## Resumen

Furl-Retrieve-0.6B-Apache es un conjunto de adaptadores LoRA de rango 48 publicados por el usuario uptimegirl sobre el tronco congelado Qwen/Qwen3-Embedding-0.6B (28 capas, dimensión oculta 1.024, contexto de 32k). Su función es actuar como reranker cross-encoder en pipelines de recuperación de información, permitiendo reordenar candidatos obtenidos por búsqueda vectorial o híbrida sin necesidad de cargar un segundo modelo de 0,6B adicional.

El repositorio incluye dos adaptadores de 58,06 MiB y 30.344.193 parámetros cada uno: el paquete por defecto `rerank/` (interpolación al 0,5 en espacio de pesos entre el checkpoint del paso 700 y la inicialización SVD del paso 0, proyectada a r=48) y el paquete sin interpolar `rerank-raw/`. Ambos se destilaron desde Qwen/Qwen3-Reranker-4B sobre nueve conjuntos de datos comercialmente permisivos, sin MS MARCO, sin datos no comerciales y sin datos ShareAlike.

La relevancia práctica del modelo radica en que, con el adaptador desactivado (`fold_mode="off"`), los embeddings base coinciden bit a bit con Qwen/Qwen3-Embedding-0.6B (diferencia máxima absoluta de 0,00e+00 en fp32), por lo que los índices vectoriales existentes siguen siendo compatibles sin reindexar. Con el adaptador activo, el modelo iguala o supera al baseline de dos modelos (Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B, 1,2B en total) en varias métricas de recuperación usando un único tronco de 0,6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con adaptadores LoRA r=48 sobre tronco congelado; 28 capas, hidden size 1.024 |
| Parametros totales | 30.344.193 por adaptador (58,06 MiB en fp16); tronco base Qwen3-Embedding-0.6B no incluido en el recuento |
| Parametros activos | No es MoE; adaptadores LoRA densos (embed_lora_rank=0) |
| Longitud de contexto | 32.768 tokens (heredada del tronco Qwen3-Embedding-0.6B) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16), librería pytorch; evaluación también en MLX fp16 |
| Pipeline | text-ranking (reranker cross-encoder) |
| Modelo base | Qwen/Qwen3-Embedding-0.6B (relación: adapter) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea un tronco transformer Qwen3 congelado de 28 capas y dimensión oculta 1.024, sobre el que se insertan adaptadores LoRA de rango 48. El repositorio distribuye dos variantes: `rerank/` (interp_a05_r48), que interpola en espacio de pesos al 0,5 entre el checkpoint del paso 700 y la inicialización SVD del paso 0 proyectada a r=48, y `rerank-raw/` (raw-step700-r48), sin interpolar. La interpolación con la inicialización SVD mejoró la variante por defecto sobre la cruda en los cuatro conjuntos de BEIR evaluados (+0,0067 en SciFact, +0,0016 en NFCorpus, +0,0123 en ArguAna, +0,0073 en FiQA).

El entrenamiento consistió en destilación desde Qwen/Qwen3-Reranker-4B sobre nueve conjuntos de datos comercialmente permisivos: ServiceNow/repliqa, nvidia/HelpSteer3, HuggingFaceTB/cosmopedia-100k, OpenAssistant/oasst2, qiaojin/PubMedQA, openlifescienceai/medmcqa, next-tat/TAT-QA, nomic-ai/cornstack-python-v1 y openai/gsm8k. No se usó MS MARCO, ni datos no comerciales, ni datos ShareAlike. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta por tarea ni si hubo fases de RLHF o DPO.

Una innovación destacable es el mecanismo de conmutación (`fold_mode`): con el adaptador desactivado, los embeddings base reproducen exactamente los de Qwen/Qwen3-Embedding-0.6B, permitiendo reutilizar índices vectoriales existentes sin reindexación. La evaluación completa de 2.672 consultas se ejecutó en Apple M4 Pro con MLX fp16 (1.191,6 MiB activos, 3.578,9 MiB pico), y se verificó la paridad numérica entre MLX (Prefix-KV y Global Sys-KV) y PyTorch MPS fp16 con max_diff=0,0093 y correlación de Pearson 1,0000 en Prefix-KV.

## Capacidades

- Reranking cross-encoder para recuperación de información: reordena candidatos de un pool inicial (vectorial o híbrido) puntuando pares consulta-documento.
- Generación de embeddings compatibles con Qwen/Qwen3-Embedding-0.6B cuando el adaptador está desactivado, sin pérdida de fidelidad numérica.
- Soporte de contexto largo de hasta 32k tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidad multilingüe: limitada al inglés según la model card.
- Evaluado en tareas de recuperación científica (SciFact, NFCorpus, PubMedQA), argumentativa (ArguAna), financiera (FiQA), código (StackOverflow, cornstack-python), memoria conversacional (LoCoMo) y ciencia de la tierra (BRIGHT-4).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reranking en pipelines RAG empresariales: el modelo reordena los 30 candidatos principales de una búsqueda híbrida (vectorial + BM25) usando un único tronco de 0,6B en lugar de dos modelos separados de 0,6B cada uno, reduciendo el consumo de VRAM a la mitad en producción.
- Búsqueda científica y biomédica: su entrenamiento incluye PubMedQA y medmcqa, y en SciFact alcanza 0,7756 nDCG@10 frente a 0,7593 del baseline de dos modelos, lo que lo hace adecuado para recuperación de evidencia en literatura médica.
- Búsqueda financiera: en FiQA obtiene 0,4700 nDCG@10 frente a 0,4303 del baseline (+0,0397), útil para sistemas de preguntas y respuestas sobre documentos financieros.
- Memoria conversacional en asistentes: en LoCoMo mejora Any@1 de 56,92% a 61,95% y All@5 de 66,97% a 68,93% respecto al baseline, siendo adecuado para recuperar información relevante en conversaciones largas con 32k de contexto.
- Búsqueda de código y documentación técnica: entrenado con cornstack-python-v1, puede reordenar fragmentos de código y respuestas técnicas, aunque en StackOverflow (BRIGHT-4) rinde por debajo del baseline (-0,0312), por lo que conviene validar en el dominio concreto.
- Migración sin reindexación de índices vectoriales: al desactivar el adaptador los embeddings coinciden bit a bit con Qwen3-Embedding-0.6B, permitiendo añadir la etapa de reranking a un sistema existente sin regenerar el índice.
- Despliegue en hardware de consumo: con 1.191,6 MiB activos y 3.578,9 MiB pico en MLX fp16 sobre Apple M4 Pro, es viable en portátiles y estaciones de trabajo sin GPU dedicada de datacenter.

## Benchmarks y rendimiento

Evaluación completa de BEIR-4 (N=2.672 consultas, @1024, pool híbrido top-30) frente al baseline de dos modelos Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B (1,2B total):

| Dataset (N) | Vec | Hyb | `rerank/` (interp_a05_r48) | `rerank-raw/` (r48) | Dos modelos Qwen3 0.6B (1,2B) | Delta `rerank/` vs dos modelos [IC 95%] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| SciFact (300) | 0,7008 | 0,7129 | 0,7756 | 0,7689 | 0,7593 | +0,0163 [+0,0034, +0,0296] |
| NFCorpus (323) | 0,3552 | 0,3573 | 0,3900 | 0,3884 | 0,3790 | +0,0110 [+0,0037, +0,0182] |
| ArguAna (1.401) | 0,6755 | 0,5907 | 0,6783 | 0,6660 | 0,7047 | -0,0264 [-0,0378, -0,0154] |
| FiQA (648) | 0,4684 | 0,3714 | 0,4700 | 0,4627 | 0,4303 | +0,0397 [+0,0282, +0,0513] |
| Macro avg (4) | | | 0,5785 | 0,5715 | 0,5683 | +0,0102 [+0,0045, +0,0158] |
| Micro avg (2.672) | | | 0,6038 | 0,5947 | 0,6049 | -0,0011 [-0,0080, +0,0060] |

BRIGHT-4 (448 consultas, 4 splits completos, nDCG@10, medido sobre `rerank-raw/`):

| Split (N) | BM25 | Vec | Hyb | `rerank-raw/` (r48) | Dos modelos Qwen3 0.6B (1,2B) | Delta emparejado [IC 95%] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Pony (112) | 0,0580 | 0,0117 | 0,0455 | 0,0554 | 0,0396 | +0,0158 [+0,0076, +0,0252] |
| Biology (103) | 0,0790 | 0,1231 | 0,1184 | 0,1521 | 0,1456 | +0,0064 [-0,0070, +0,0209] |
| StackOverflow (117) | 0,1492 | 0,1192 | 0,2087 | 0,1168 | 0,1480 | -0,0312 [-0,0634, -0,0037] |
| Earth Science (116) | 0,1163 | 0,2151 | 0,2103 | 0,2558 | 0,2205 | +0,0353 [+0,0114, +0,0606] |
| Macro avg (4) | 0,1006 | 0,1173 | 0,1457 | 0,1450 | 0,1384 | +0,0066 [-0,0043, +0,0168] |

LoCoMo completo (1.532 consultas puntuadas, 10 conversaciones, medido sobre `rerank-raw/`; se excluyen 446 ítems de categoría 5 y 8 no parseados):

| Métrica | Vec | Hyb | `rerank-raw/` (r48) | Dos modelos Qwen3 0.6B (1,2B) | Delta emparejado [IC 95%] |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Any@1 | 34,27% | 37,66% | 61,95% | 56,92% | +5,03 pp [+3,26, +6,79] |
| Any@3 | 52,74% | 55,09% | 77,48% | 74,93% | +2,55 pp |
| Any@5 | 62,47% | 62,34% | 82,51% | 81,07% | +1,44 pp [+0,52, +2,42] |
| Any@10 | 71,80% | 73,37% | 85,44% | 85,25% | +0,19 pp |
| All@5 | 49,93% | 50,72% | 68,93% | 66,97% | +1,96 pp [+1,04, +2,87] |
| All@10 | 58,62% | 60,25% | 72,19% | 71,67% | +0,52 pp [-0,13, +1,24] |
| Multi-hop All@5 | 14,18% | 9,57% | 23,76% | 24,11% | -0,35 pp [-2,49, +1,77] |
| Temporal Any@5 | 70,31% | 70,31% | 84,06% | 86,25% | -2,19 pp (dato parcialmente truncado en la fuente) |

LongMemEval-S aparece mencionado en la model card, pero los resultados no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en MLX fp16, 1.191,6 MiB activos y 3.578,9 MiB pico para la evaluación completa de BEIR-4 (2.672 consultas) sobre Apple M4 Pro. En PyTorch con el tronco Qwen3-Embedding-0.6B en fp16 se espera un consumo del orden de 1,2-2 GB de VRAM más el overhead de activaciones, aunque no se publican cifras exactas para PyTorch.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; no requiere A100 ni H100. Funciona en Apple Silicon (M4 Pro verificado) y se espera que funcione en RTX 3060, RTX 4060, RTX 4090 y superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 6 GB o más de VRAM, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: PyTorch (MPS y CUDA) y MLX están verificados en la model card; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo de embeddings/reranking basado en Qwen3 es compatible con frameworks de inferencia que soporten safetensors y LoRA.
- Latencia y throughput: no se publican cifras de latencia por consulta ni de throughput (consultas/segundo) en la información disponible; solo se indica que la evaluación completa de 2.672 consultas se ejecutó en Apple M4 Pro en MLX fp16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento BEIR-4 (macro nDCG@10) | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Furl-Retrieve-0.6B-Apache (`rerank/`) | 0,6B tronco + 30,3M adaptador | 32k | 0,5785 | Apache-2.0 | Hugging Face (uptimegirl) |
| Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B (dos modelos) | 1,2B total | 32k | 0,5683 | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3-Embedding-0.6B (solo vectorial) | 0,6B | 32k | No disponible en la información (valores Vec por dataset en la tabla BEIR-4) | Apache-2.0 | Hugging Face (Qwen) |
| Furl-Retrieve-4B | 4B tronco + adaptador | No disponible | No disponible en la información | Apache-2.0 | Hugging Face (uptimegirl) |

La comparativa principal es frente al baseline de dos modelos Qwen3 de 0,6B: Furl-Retrieve-0.6B-Apache logra +0,0102 de macro nDCG@10 con la mitad de parámetros totales (0,6B frente a 1,2B), aunque pierde en ArguAna (-0,0264) y empata estadísticamente en micro nDCG@10 (-0,0011 con IC que cruza cero). Frente a la variante de 4B del mismo autor, no hay datos de rendimiento en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: al ser un modelo de reranking y no de generación, el riesgo de alucinación se manifiesta como puntuaciones mal calibradas en dominios fuera de la distribución de entrenamiento; en StackOverflow (BRIGHT-4) rinde por debajo del baseline (-0,0312), lo que indica degradación en ciertos dominios técnicos.
- Limitaciones de contexto o idioma: contexto máximo de 32k tokens heredado del tronco; idioma soportado únicamente inglés según la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el entrenamiento excluyó explícitamente datos no comerciales y ShareAlike; los conjuntos de datos utilizados son comercialmente permisivos según el autor.
- Caveats para producción: los benchmarks de BRIGHT-4, LoCoMo y LongMemEval-S se midieron sobre `rerank-raw/`, no sobre el checkpoint por defecto `rerank/`, por lo que el rendimiento del modelo por defecto en esas tareas no está verificado. La variante `rerank/` pierde frente al baseline en ArguAna (-0,0264), por lo que conviene validar en el dominio de uso antes de desplegar. La paridad MLX-PyTorch se verificó solo en 30 pares de BEIR-4, no en el conjunto completo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recién publicado sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uptimegirl/furl-retrieve-0.6b-apache
- Variante de 4B del mismo autor: https://huggingface.co/uptimegirl/furl-retrieve-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo destilado (profesor): Qwen/Qwen3-Reranker-4B (referenciado en la model card, sin URL explícita)
- Conjuntos de datos de entrenamiento: ServiceNow/repliqa, nvidia/HelpSteer3, HuggingFaceTB/cosmopedia-100k, OpenAssistant/oasst2, qiaojin/PubMedQA, openlifescienceai/medmcqa, next-tat/TAT-QA, nomic-ai/cornstack-python-v1, openai/gsm8k (todos en Hugging Face)
- No se encontraron papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
