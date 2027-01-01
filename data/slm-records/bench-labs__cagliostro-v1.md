# SLM-Records/bench-labs__cagliostro-v1

## Resumen

cagliostro-v1 es un modelo de lenguaje decoder-only de 157.411.200 parametros entrenado desde cero por SLM-Records sobre 36.000 millones de tokens de texto web. Se trata de un modelo base (no instruido) orientado a investigacion y benchmarking en el rango de los "small language models", con una arquitectura que replica exactamente la de Qwen3 y que, por tanto, carga con `AutoModelForCausalLM` sin codigo personalizado.

El modelo destaca por su transparencia metodologica: la model card documenta el reparto del dataset de entrenamiento, los resultados del filtro de decontaminacion (con reconocimiento explicito de un fallo silencioso en el benchmark ArithMark-3), la seleccion del checkpoint publicado (paso 91.500, no el final) y la comparacion entre variantes de mezcla de datos mediante ablaciones a 2,5B tokens. Esta documentacion lo convierten en una pieza util para estudiar el comportamiento de modelos pequenos a escalas de entrenamiento controladas.

Su relevancia actual radica en que ocupa el espacio de los SLM de ~150M de parametros con vocabulario de 32.768 tokens, entrenamiento en bfloat16 sobre 8x RTX 5090 y contexto de entrenamiento de 1.024 tokens, un regimen muy replicable academicamente. No obstante, sus cifras de benchmark (Index de 19,13 en la formula vigente en el lanzamiento; 17,10 con el nuevo Intelligence Index de diciembre de 2026) lo sitúan por debajo de GPT-2 en ArithMark-3, lo que acota claramente su utilidad practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, mapeo exacto a Qwen3 |
| Parametros totales | 157.411.200 (136.439.680 sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrenamiento; `max_position_embeddings` declarado 4.096 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la especificacion de Qwen3: 30 capas, hidden size de 640, 10 cabezas de atencion con 5 cabezas key/value (GQA), head dimension de 64, FFN con hidden de 1.728 y activacion SwiGLU, normalizacion RMSNorm con QK-norm, codificacion posicional RoPE con theta 100.000, vocabulario de 32.768 tokens y embeddings atados. Aunque el `config.json` declara 4.096 posiciones maximas porque RoPE lo permite, todas las secuencias de entrenamiento tuvieron 1.024 tokens y no se evaluo nada por encima de esa longitud; la card recomienda tratar 1.024 como contexto soportado.

El entrenamiento cubrio 36B tokens en una sola pasada sin repeticion, con AdamW (betas 0,9 y 0,95, weight decay 0,1), learning rate pico de 1,5e-3 con decaimiento coseno hasta el 10 %, 2.000 pasos de warmup, batch de 393.216 tokens por paso, precision bfloat16 y 8 GPU RTX 5090. La mezcla de datos, constante y sin curriculum, fue FineWeb-Edu 57,6 %, DCLM-baseline 38,4 % y Cosmopedia-v2 4,0 %; la ratio se eligio mediante dos ablaciones de 2,5B tokens cada una (12,83 frente a 12,37). Se aplico decontaminacion con filtro de solapamiento de 13-gramas (1.407.822 n-gramas sobre 58.032 campos de evaluacion) contra HellaSwag, ARC-Easy, ARC-Challenge y PIQA. El filtro no llego a aplicarse a ArithMark-3 por un error del loader (esperaba los campos `question`, `context` o `prompt` y el dataset usa `ctx` y `endings`), de modo que ese benchmark no tiene garantia de decontaminacion. El checkpoint publicado es el del paso 91.500, seleccionado por haber alcanzado el pico del Index; ni el cooldown con learning rate bajo ni el promediado de pesos del tramo final lo superaron.

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo modelo base sin instruccion ni chat.
- Continuacion de texto y evaluacion mediante log-probabilidad condicional de tokens (es el metodo usado por el runner de BananaMind Base Bench 1.1).
- Razonamiento basico y aritmetica limitados: 33,60 % de precision en ArithMark-3 y 28 % en la categoria cuantitativa del Base Bench.
- Conocimiento del mundo moderado (74 % de precision en la categoria `world_knowledge` del Base Bench) y sentido comun razonable para su tamano (72 % en `commonsense`).
- Seguimiento de contexto debil (36 % en `context_tracking`), coherente con la ventana de 1.024 tokens.
- Completado de codigo parcial (48 % de precision en `code_completion`).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento: la card lo declara explicitamente como modelo base sin instruccion.

## Casos de uso

- Evaluacion comparativa de SLM: el modelo sirve como punto de referencia reproducible para investigadores que entrenan modelos de ~150M de parametros, con todos los datos de entrenamiento, mezcla y hardware documentados.
- Estudios de decontaminacion y benchmarking: el fallo documentado del filtro en ArithMark-3 permite usar el modelo como caso practico de auditoria de pipelines de evaluacion y de construccion de filtros de n-gramas.
- Experimentos de escalado de datos: las curvas de Index por hito de tokens (5,5B, 10,4B, 15,1B y siguientes) permiten analizar la relacion entre tokens vistos y calidad emergente en modelos pequenos.
- Generacion de texto y autocompletado en ingles: puede emplearse en tareas de continuacion de prompt puro, sin formato conversacional, con ventanas de hasta 1.024 tokens.
- Investigacion sobre embeddings atados y vocabularios grandes: con 32.768 tokens de vocabulario en un modelo de 157M, es un sujeto adecuado para estudiar el coste de embeddings frente a parametros no-embedding (64,6 % del total en no-embedding).
- Ensenanza de entrenamiento de LLM: el detalle de hiperparametros, ablacion de mezcla, seleccion de checkpoint y coste (8x RTX 5090) lo hace apropiado como ejemplo de referencia en cursos de entrenamiento desde cero.
- Nodo de comparacion con Qwen3: al compartir arquitectura exacta, permite aislar el efecto de datos y escala frente a modelos Qwen3 oficiales utilizando el mismo codigo de carga.

## Benchmarks y rendimiento

Open SLM Leaderboard Index, formula vigente en el lanzamiento, medido con harness propio del autor:

| Benchmark | n | acc | acc_norm |
|---|---|---|---|
| HellaSwag | 10.042 | 31,09 (3.122) | 34,41 (3.455) |
| ARC-Easy | 2.376 | 53,37 (1.268) | 46,72 (1.110) |
| ARC-Challenge | 1.172 | 23,81 (279) | 27,82 (326) |
| Combined ARC | - | 38,59 | 37,27 |
| PIQA | 1.838 | 65,72 (1.208) | 66,70 (1.226) |
| ArithMark-3.0 | 1.000 | 33,60 (336) | 33,70 (337) |
| Index (formula de lanzamiento) | - | 17,85 | 19,13 |

El autor advierte que su reimplementacion de la formula del leaderboard lee aproximadamente 1,4 puntos por encima del board publicado al calibrarse contra GPT-2, por lo que 19,13 es su medicion y no un resultado verificado por el leaderboard. Con el nuevo Intelligence Index (ArithMark-4, peso 0,75) introducido el 16 de diciembre de 2026, la card indica 17,10 de Index y 25,34 en ArithMark-4.

BananaMind Base Bench 1.1 (script oficial del autor del benchmark, 350 items fijos, sin truncamiento de contexto):

| Categoria | Elo | Correctos | Precision | Ponderado |
|---|---|---|---|---|
| language_completion | 1570 | 50/50 | 100,00 % | 100,00 % |
| code_completion | 1120 | 24/50 | 48,00 % | 53,50 % |
| world_knowledge | 1107 | 37/50 | 74,00 % | 70,22 % |
| commonsense | 1092 | 36/50 | 72,00 % | 68,45 % |
| logical_reasoning | 1002 | 21/50 | 42,00 % | 36,99 % |
| context_tracking | 894 | 18/50 | 36,00 % | 35,99 % |
| quantitative | 872 | 14/50 | 28,00 % | 27,13 % |
| Overall | 1046 | 200/350 | 57,14 % | 53,91 % |

Comparativa con GPT-2 aparecida en la card: cagliostro-v1 obtiene 32,80 en ArithMark-3 frente a 35,70 de GPT-2, lo que el autor interpreta como indicio de ausencia de contaminacion en ese benchmark. No hay mas comparativas publicadas en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16 o float16: los 157,4M de parametros ocupan aproximadamente 0,32 GB de pesos, mas el coste del KV cache para 1.024 tokens (muy reducido: 30 capas x 5 cabezas KV x 64 dimensiones).
- Cuantizacion a 4 bits o 8 bits no esta documentada, pero por tamano caben con holgura en cualquier GPU consumer de 4 GB o mas.
- GPU recomendadas: sobra con cualquier RTX consumer (RTX 3060, 4090, etc.); para entrenamiento el autor uso 8x RTX 5090, lo que da una idea del requisito de memoria del preentrenamiento a 393.216 tokens por paso.
- El modelo cabe sin problemas en CPU y en GPU consumer; es adecuado para prototipado local.
- Despliegue: la card indica compatibilidad con transformers y text-generation-inference; por arquetipo Qwen3 deberia poder convertirse a GGUF para llama.cpp u Ollama, aunque no se documenta conversion oficial en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| cagliostro-v1 | 157,4M | 1.024 (declarado 4.096) | MIT | Index 19,13 (formula de lanzamiento); Base Bench Elo 1046 | Hugging Face, transformers |
| GPT-2 | 124M | 1.024 | MIT | ArithMark-3 35,70 | Hugging Face, amplio ecosistema |
| Qwen3 pequeno | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros SLM de ~150M | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar de forma directa con GPT-2 en ArithMark-3, donde cagliostro-v1 queda por debajo (32,80 frente a 35,70). Para el resto de alternativas de la misma categoria no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Modelo base sin instruccion: no sigue instrucciones ni mantiene conversaciones; su uso como asistente requeriria un proceso de fine-tuning posterior.
- Contexto real de 1.024 tokens; aunque el config declara 4.096, nada por encima de 1.024 fue evaluado y el rendimiento mas alla de ese limite es desconocido.
- Solo ingles; no hay soporte multilingue documentado.
- Sesgos: al entrenarse sobre FineWeb-Edu, DCLM-baseline y Cosmopedia-v2, hereda sesgos de esos corpus; no se documenta evaluacion de sesgos en la informacion disponible.
- Riesgo de alucinacion alto en tareas de conocimiento factual, coherente con unos resultados de 74 % en `world_knowledge` y 72 % en `commonsense` sobre el Base Bench.
- ArithMark-3 sin garantia de decontaminacion por el fallo documentado del loader; la cifra de 32,80 debe interpretarse con esa cautela.
- Las cifras del Index de lanzamiento (19,13) provenienen de un harness propio que sobreestima ~1,4 puntos frente al leaderboard publicado; el nuevo Intelligence Index oficial (17,10) es la referencia mas actual.
- Razonamiento logico y cuantitativo debiles (42 % y 28 % de precision en Base Bench), limitando su uso en tareas que requieran aritmetica o cadenas de razonamiento.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el autor no ofrece garantia de idoneidad para produccion ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/bench-labs__cagliostro-v1
- Model card (README con arquitectura, entrenamiento y benchmarks): incluida en el repositorio anterior
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la informacion disponible.
