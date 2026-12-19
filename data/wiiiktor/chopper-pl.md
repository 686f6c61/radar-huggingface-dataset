# wiiiktor/chopper-pl

## Resumen

Chopper for Polish es una familia de modelos de clasificación de tokens (token classification) publicada por el usuario wiiiktor bajo el identificador `wiiiktor/chopper-pl`. Su función no es generar texto, sino actuar como "chopper" (recortador) dentro de pipelines de generación aumentada por recuperación (RAG): recibe una pregunta y un conjunto de pasajes recuperados, y devuelve únicamente las frases estrictamente necesarias para responder, además de una decisión binaria ANSWER / SEARCH.

El problema que aborda es el "context rot": cuanto más texto lee un LLM, peor responde, incluso si el texto extra es irrelevante. Según la model card, con 48 pasajes por pregunta los chops permiten obtener un 87,0 % de respuestas correctas usando 346 tokens, frente al 86,9 % con los 8 mejores pasajes de un reranker (1.934 tokens) y el 83,3 % con el texto completo (11.382 tokens). La familia incluye cinco variantes construidas sobre encoders polacos y multilingües (pl-ModernBERT, mmBERT, polish-roberta) y una variante experimental con cabeza de ranking.

Es relevante porque ofrece una alternativa ligera (0,14B–0,45B parámetros) a los rerankers grandes para reducir drásticamente el consumo de contexto en aplicaciones RAG en polaco, manteniendo o mejorando la calidad de las respuestas del modelo generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: pl-ModernBERT, mmBERT, polish-roberta) con cabeza de token classification; variante experimental con cabeza de ranking adicional |
| Parametros totales | 0,14B (mmbert-small), 0,15B (plmodernbert-base), 0,18B (polish-roberta-base-8k), 0,31B (mmbert-base), 0,45B (plmodernbert-large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Polaco (pl); la variante mmbert-base-pl está orientada a texto mixto multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada variante es un encoder transformer preentrenado (pl-ModernBERT-base/large de OPI-PIB, mmBERT-base/small de jhu-clsp o polish-roberta-base-8k de sdadas) afinado como clasificador de tokens para la tarea de "chopping": etiquetar qué tokens de los pasajes recuperados deben conservarse (KEEP) para responder a la pregunta, produciendo citas exactas ("chops") y una decisión ANSWER / SEARCH. La variante `plmodernbert-base-rank` añade una cabeza de ranking entrenada por separado, que permite reordenar documentos candidatos además de recortarlos.

El entrenamiento utiliza los datasets `clarin-pl/poquad` e `ipipan/polqa`. La model card reporta métricas KEEP F1 sobre validación de PoQuAD y PolQA (por ejemplo, 0,694 / 0,731 para `plmodernbert-base`), lo que indica una evaluación supervisada contra evidencia humana marcada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (poco probable en un modelo de clasificación de tokens). La innovación destacable es el enfoque de compresión de contexto mediante selección extractiva de frases en lugar de resumen generativo, con una decisión explícita de si el contexto recuperado es suficiente o conviene buscar más.

## Capacidades

- Selección extractiva de frases relevantes ("chops") a partir de una pregunta y varios pasajes recuperados, devolviendo citas exactas.
- Decisión ANSWER / SEARCH para indicar si el contexto recuperado basta para responder o si conviene recuperar más información.
- Clasificación de tokens (pipeline `token-classification`) orientada a compresión de contexto en RAG.
- Reranking de documentos candidatos en la variante experimental `plmodernbert-base-rank` (mediante `rank.py`, con soporte opcional de puntuaciones del retriever).
- Soporte de preguntas multi-hop en polaco (evaluado con 100 preguntas de MuSiQue traducidas al polaco).
- Capacidad multilingüe parcial en la variante `mmbert-base-pl` (texto mixto).
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Compresión de contexto en RAG en polaco: antes de enviar los pasajes recuperados al LLM generador, el chopper elimina las frases irrelevantes y reduce el contexto de ~3.900 a ~250 tokens, mitigando el context rot y reduciendo coste de inferencia.
- Atención al cliente automatizada en polaco: con muchos fragmentos de documentación recuperados, el chopper selecciona solo las frases que responden a la consulta, permitiendo respuestas más precisas con ventanas de contexto más pequeñas.
- Búsqueda documental con decisión de re-recuperación: la salida ANSWER / SEARCH permite a un pipeline decidir automáticamente si debe lanzar una segunda búsqueda cuando el contexto recuperado no contiene la respuesta.
- Preguntas multi-hop en polaco: la variante `mmbert-base-pl` obtiene los mejores resultados en preguntas de dos saltos (56 de 100), útil en asistentes que combinan información de varios documentos.
- Reranking en motores de búsqueda en polaco: la variante `plmodernbert-base-rank` puede reordenar listas largas de candidatos (evaluada en PIRB con 100 candidatos) como alternativa ligera a rerankers de mayor tamaño.
- Pipelines de evaluación de recuperación: el chopper puede usarse para medir qué evidencia es realmente necesaria para responder, ayudando a depurar y ajustar sistemas de recuperación.
- Procesamiento de textos legales o administrativos polacos: al conservar citas exactas, facilita la trazabilidad de la evidencia usada en la respuesta.

## Benchmarks y rendimiento

Resultados en datos held-out; respuestas generadas por Qwen3-14B leyendo solo los chops; preguntas 2-hop evaluadas por un modelo juez.

| Variante | KEEP F1 PoQuAD / PolQA | Correctas de 856 preguntas polacas | Correctas de 100 preguntas 2-hop | HotpotQA-PL rerank nDCG@10 |
|---|---|---|---|---|
| `plmodernbert-base` | 0,694 / 0,731 | 738 | 51 | 0,704 |
| `mmbert-base-pl` | 0,562 / 0,677 | 732 | 56 | 0,674 |
| `plmodernbert-large` | 0,590 / 0,636 | 742 | 52 | 0,707 |
| `polish-roberta-base-8k` | 0,533 / 0,578 | 716 | 43 | 0,680 |
| `mmbert-base` universal (sin entrenamiento en polaco) | 0,375 / 0,474 | 638 | 40 | 0,728 |
| Sin chopper (todos los pasajes, ~3.900 tokens) | – | 728 | 33 | – |

Datos adicionales de la model card: con 48 pasajes por pregunta, los chops de 16, 32 y 48 pasajes alcanzan 87,3 %, 86,4 % y 87,0 % de respuestas correctas con 240–346 tokens; el reranker bge-reranker-v2-m3 obtiene 82,8 % con 1 pasaje, sube a 86,9 % con los 8 mejores (1.934 tokens) y baja a 83,8 % con los 48 (11.382 tokens). La variante `plmodernbert-base-rank` obtiene KEEP F1 0,712 / 0,723 en PoQuAD / PolQA y mejora el ranking (resultados PIRB parcialmente disponibles en la model card; el valor exacto de nDCG@10 para el modelo no aparece completo en la información proporcionada).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño (0,14B–0,45B parámetros), el modelo cabe holgadamente en GPUs consumer (por ejemplo, RTX 3060, RTX 4090) en precisión completa o fp16, y también en CPU para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las variantes.
- Opciones de despliegue: paquete `chopper-rag` (carga mediante `Chopper.from_pretrained`), y al ser un modelo de transformers con safetensors, es compatible con el ecosistema estándar de Hugging Face (transformers, pipelines de token-classification). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Rendimiento relevante | Licencia |
|---|---|---|---|---|
| `chopper-pl` (plmodernbert-base) | 0,15B | Chopping extractivo + decisión ANSWER/SEARCH | 738/856 correctas; KEEP F1 0,694/0,731 | Apache 2.0 |
| `chopper-pl` (plmodernbert-large) | 0,45B | Chopping extractivo | 742/856 correctas; nDCG@10 0,707 en HotpotQA-PL | Apache 2.0 |
| bge-reranker-v2-m3 | 0,57B | Reranking | 0,778 en HotpotQA-PL; 86,9 % con 8 pasajes (1.934 tokens) | No disponible en la información |
| Chopper universal `mmbert-base` | 0,31B | Chopping sin entrenamiento específico en polaco | 638/856 correctas; nDCG@10 0,728 en HotpotQA-PL | MIT (base) |

La comparativa muestra que, para reranking puro, bge-reranker-v2-m3 y el chopper universal obtienen mejores nDCG@10 en HotpotQA-PL, mientras que los choppers afinados en polaco están optimizados para conservar evidencia con muchos menos tokens.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas por sí mismo, solo seleccionar texto.
- La variante `polish-roberta-base-8k` es la más débil y muestra baja confianza con umbral p > 0,5 (se sugiere `threshold=0.3`).
- La variante `plmodernbert-large` no aporta ganancias sobre `plmodernbert-base` según la model card.
- Para reranking puro, un reranker dedicado como bge-reranker-v2-m3 puede ser mejor; estos modelos están ajustados para conservar evidencia, no para ordenar.
- La cabeza de ranking de `plmodernbert-base-rank` no la lee el paquete `chopper-rag`; hay que usar `rank.py` directamente.
- El modelo está entrenado principalmente para polaco; el rendimiento en otros idiomas depende de la variante mmBERT y no está garantizado.
- Riesgo de alucinación: no aplica directamente al ser extractivo, pero una selección incorrecta de frases puede llevar al LLM generador a respuestas erróneas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- La información disponible no detalla sesgos conocidos, longitud máxima de contexto ni requisitos exactos de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/wiiiktor/chopper-pl
- Chopper multilingüe: https://huggingface.co/wiiiktor/chopper_mmbert
- Modelo base pl-ModernBERT-base: https://huggingface.co/OPI-PIB/pl-ModernBERT-base
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset PoQuAD: https://huggingface.co/datasets/clarin-pl/poquad
- Dataset PolQA: https://huggingface.co/datasets/ipipan/polqa
- Imagen de resultados (context rot): https://huggingface.co/wiiiktor/chopper-pl/resolve/main/context_rot_dark.png
