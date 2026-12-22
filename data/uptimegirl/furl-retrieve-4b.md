# uptimegirl/furl-retrieve-4b

## Resumen

Furl-Retrieve-4B es un adaptador LoRA de rango bajo publicado por el usuario uptimegirl sobre el modelo base Qwen/Qwen3-Embedding-4B, orientado a reranking cross-encoder para pipelines de recuperación de información. En lugar de desplegar dos modelos separados (un embedder de 4B y un reranker de 4B, 8B parámetros en total), el proyecto comparte un único tronco congelado de 4B y conmuta el adaptador LoRA para pasar de modo embedding a modo reranking, reduciendo el peso en disco un 48,76 % (de 15.341,96 MiB a 7.860,84 MiB).

El repositorio incluye dos adaptadores en formato safetensors FP16: el paquete por defecto `rerank/` (rango 48, 189,87 MiB, 99.299.329 parámetros) y el paquete `rerank-compact/` (rango 32, 126,87 MiB, 66.269.185 parámetros), ambos con una tabla `_ModeExtraEmbed` de 20 KiB que añade los cuatro tokens especiales presentes en Qwen/Qwen3-Reranker-4B y ausentes en Qwen/Qwen3-Embedding-4B. Con el adaptador desactivado, las embeddings base coinciden bit a bit con el modelo original, de modo que los índices vectoriales existentes siguen siendo compatibles sin reindexar.

Su relevancia radica en que consigue un rendimiento comparable (y en algunos splits superior) al stack de dos modelos de 4B con la mitad de huella de memoria, lo que facilita el despliegue en hardware con VRAM limitada manteniendo la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-Embedding-4B, 36 capas, hidden size 2.560) con adaptador LoRA conmutable |
| Parametros totales | 4B en el tronco congelado; adaptador `rerank/` de 99.299.329 parametros y `rerank-compact/` de 66.269.185 parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 safetensors (no se documentan otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16); tambien se mencionan variantes `.pt` en la fase de seleccion de candidatos |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=48 en el paquete por defecto, r=32 en la variante compacta) montado sobre un tronco Qwen/Qwen3-Embedding-4B congelado de 36 capas, dimensión oculta de 2.560 y vocabulario base de 151.665 filas. El adaptador `rerank/` se obtiene mediante un "SVD soup" (combinación de pesos en espacio SVD) de rango 48, y ambos adaptadores incorporan una tabla `_ModeExtraEmbed` de 4 x 2.560 filas FP16 (20 KiB) que añade los tokens especiales 151665 a 151668 de Qwen/Qwen3-Reranker-4B.

El entrenamiento se realizó sobre un conjunto de datasets heterogéneo que incluye ServiceNow/repliqa, nvidia/HelpSteer3, HuggingFaceTB/cosmopedia-100k, OpenAssistant/oasst2, qiaojin/PubMedQA, openlifescienceai/medmcqa, next-tat/TAT-QA, nomic-ai/cornstack-python-v1 y openai/gsm8k, cubriendo dominios de recuperación, instrucciones, código, matemáticas y biomedicina. No se especifican el número total de tokens de entrenamiento ni detalles de la composición exacta del dataset, ni si se aplicó RLHF o DPO. La innovación técnica principal es el mecanismo de conmutación de modo: con `fold_mode="off"` el tronco produce embeddings idénticas al modelo base (diferencia máxima absoluta de 0,00e+00 en fp32 y fp16), y al activar el adaptador se convierte en cross-encoder reranker sin duplicar el tronco.

## Capacidades

- Reranking cross-encoder de pares consulta-documento para recuperación de información.
- Generación de embeddings de texto compatibles bit a bit con Qwen/Qwen3-Embedding-4B cuando el adaptador está desactivado.
- Conmutación de modo embedding/reranking sobre un único tronco congelado.
- Evaluación en dominios científicos (SciFact, NFCorpus), argumentativos (ArguAna), financieros (FiQA) y de memoria conversacional (LoCoMo).
- Soporte de recuperación multi-hop y temporal en tareas de memoria de conversaciones largas.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes.

## Casos de uso

- Reranking en pipelines RAG de producción: el adaptador actúa como segunda etapa tras la recuperación vectorial o híbrida, reordenando los top-30 candidatos con un coste de memoria aproximadamente la mitad que un stack de dos modelos de 4B.
- Búsqueda documental en dominios científicos: en SciFact obtiene 0,7852 frente a 0,7827 del baseline de dos modelos, lo que lo hace adecuado para corpus biomédicos y técnicos.
- Recuperación en dominios financieros: en FiQA mejora al baseline en +0,0252 (0,5500 frente a 0,5249), útil para búsqueda en informes y documentación financiera.
- Memoria de conversaciones largas: en LoCoMo alcanza 63,12 % Any@1 frente a 60,84 % del baseline, adecuado para sistemas de memoria de agentes conversacionales.
- Despliegue en hardware con VRAM limitada: al compartir un único tronco de 4B, cabe en GPUs de 24 GB (por ejemplo Apple M4 Pro con MPS fp16) sin riesgo de swapping que sufren los stacks de 8B.
- Migración sin reindexado: los índices vectoriales construidos con Qwen/Qwen3-Embedding-4B siguen siendo válidos al desactivar el adaptador, lo que permite adoptar el reranker de forma incremental.
- Recuperación multi-hop y temporal: en LoCoMo multi-hop All@5 alcanza 23,76 % frente a 23,05 % del baseline, y en temporal Any@5 81,56 % frente a 80,31 %.

## Benchmarks y rendimiento

BEIR-4 completo (N=2.672, @1024, pool híbrido top-30, adaptador `rerank/` por defecto):

| Dataset (N) | Vec | Hyb | Furl-Retrieve-4B (`rerank/`) | Two-model Qwen3 4B (8B) | Delta pareado [IC 95%] | Pearson r |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| SciFact (300) | 0,7769 | 0,7370 | 0,7852 | 0,7827 | +0,0025 [-0,0111, +0,0152] | 0,9625 |
| NFCorpus (323) | 0,4079 | 0,3829 | 0,4182 | 0,4153 | +0,0029 [-0,0035, +0,0092] | 0,9703 |
| ArguAna (1.401) | 0,7233 | 0,6042 | 0,7687 | 0,7867 | -0,0180 [-0,0270, -0,0090] | 0,9456 |
| FiQA (648) | 0,5875 | 0,4056 | 0,5500 | 0,5249 | +0,0252 [+0,0150, +0,0356] | 0,9569 |
| Macro avg (4) | | | 0,6305 | 0,6274 | +0,0032 [-0,0019, +0,0081] | |
| Micro avg (2.672) | | | 0,6752 | 0,6779 | -0,0027 [-0,0084, +0,0028] | |

LoCoMo completo (1.532 consultas puntuadas, 10 conversaciones, adaptador `rerank/`):

| Metrica | Vec | Hyb | Furl-Retrieve-4B (`rerank/`) | Two-model Qwen3 4B (8B) | Delta pareado [IC 95%] |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Any@1 | 31,07 % | 33,09 % | 63,12 % | 60,84 % | +2,28 pp [+0,72, +3,85] |
| Any@3 | 48,11 % | 49,61 % | 79,11 % | 77,55 % | +1,56 pp |
| Any@5 | 55,35 % | 57,51 % | 81,79 % | 81,14 % | +0,65 pp [-0,07, +1,37] |
| Any@10 | 63,58 % | 72,00 % | 84,53 % | 84,14 % | +0,39 pp |
| All@5 | 43,41 % | 46,67 % | 68,15 % | 67,30 % | +0,85 pp [+0,20, +1,50] |
| All@10 | 50,65 % | 58,75 % | 70,76 % | 70,76 % | 0,00 pp [-0,52, +0,52] |
| Multi-hop All@5 | 9,22 % | 8,16 % | 23,76 % | 23,05 % | +0,71 pp [-0,71, +2,13] |
| Temporal Any@5 | 51,88 % | 59,69 % | 81,56 % | 80,31 % | +1,25 pp [+0,31, +2,50] |

Cribado de candidatos sobre 500 consultas de BEIR-4 (125 por dataset):

| Candidato | Tamano adaptador | SciFact | NFCorpus | ArguAna | FiQA | Macro (500Q) | Delta vs two-model [IC 95%] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Two-model Qwen3 4B (8B) | 15.341,96 MiB total | 0,7780 | 0,4125 | 0,7606 | 0,5186 | 0,6174 | baseline |
| `soup_a05_r48` (`rerank/`, defecto) | 189,87 MiB | 0,7850 | 0,4197 | 0,7633 | 0,5633 | 0,6328 | +0,0154 [+0,0045, +0,0268] |
| `r32` (`rerank-compact/`) | 126,87 MiB | 0,7862 | 0,4229 | 0,7494 | 0,5635 | 0,6305 | +0,0131 [+0,0016, +0,0244] |
| `r48` (QR-SVD) | 189,98 MiB `.pt` | 0,7854 | 0,4206 | 0,7621 | 0,5520 | 0,6300 | +0,0126 [+0,0013, +0,0238] |
| `soup_a05_r64` | 252,98 MiB `.pt` | 0,7827 | 0,4186 | 0,7534 | 0,5594 | 0,6285 | +0,0111 [+0,0014, +0,0211] |
| `r64` (mejor paso 300) | 252,98 MiB `.pt` | 0,7820 | 0,4190 | 0,7658 | 0,5457 | 0,6281 | +0,0107 [+0,0003, +0,0207] |

## Requisitos de hardware

- VRAM estimada: aproximadamente 7.925,80 MiB asignados en Apple M4 Pro con PyTorch MPS fp16 usando el adaptador `rerank/` por defecto (frente a 15.472,75 MiB del stack de dos modelos de 4B).
- GPU recomendadas: no se documentan GPU de datacenter concretas; las mediciones publicadas son sobre Apple M4 Pro de 24 GB con MPS fp16.
- Cabe en GPU de consumo de 24 GB (Apple M4 Pro); no se especifican resultados en RTX 4090, A100 ni H100.
- Opciones de despliegue: PyTorch MPS (medido); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BEIR-4 macro | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Furl-Retrieve-4B (`rerank/`) | 4B tronco + 99,3M adaptador | No disponible | 0,6305 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-4B + Qwen/Qwen3-Reranker-4B | 8B total (dos modelos) | No disponible | 0,6274 | Apache-2.0 | Hugging Face |
| Furl-Retrieve-0.6B (`furl-retrieve-0.6b-apache`) | 0,6B tronco | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento multilingüe.
- En ArguAna el modelo queda por detrás del baseline de dos modelos (-0,0180), por lo que en dominios argumentativos puede ser preferible el stack completo.
- Los intervalos de confianza del 95 % de la macro y micro media en BEIR-4 incluyen el cero, de modo que la mejora global frente al baseline no es estadísticamente concluyente.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- La longitud de contexto no está especificada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni mantenimiento continuado.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3-Embedding-4B antes de uso comercial.
- Las mediciones de memoria y latencia se limitan a Apple M4 Pro con MPS fp16; no hay datos de rendimiento en GPU NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/uptimegirl/furl-retrieve-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Variante 0.6B: https://huggingface.co/uptimegirl/furl-retrieve-0.6b-apache
