# yeye172/Shaw-15M

## Resumen

Shaw-15M es un modelo de lenguaje decoder-only de 14,56 millones de parámetros (13,51 millones en el backbone) desarrollado por el usuario yeye172, publicado en diciembre de 2026. Resuelve el problema del escaso estudio del régimen de menos de 20 millones de parámetros, donde los transformers PreNorm estándar con vocabularios grandes gastan una parte desproporcionada del presupuesto de parámetros en embeddings y desaprovechan las dimensiones ocultas estrechas. Combina un residual stream hiperesférico (nGPT), atención de consultas agrupadas (GQA 8:2) con residuales de valor entre capas, convoluciones causales depthwise Canon-ABCD y una FFN de grado 3 restringida a la variedad oblícua.

Se entrenó desde cero en una única RTX 4060 (8 GB) durante unas 3,9 horas con 1,34 mil millones de tokens de `codelion/fineweb-edu-1B`. Con una ventana de contexto de 1024 tokens y un vocabulario BPE de 4096 tokens, alcanza 1,1514 BPB de validación, 1,3806 BPB en WikiText-103, 245,4 de perplejidad en LAMBADA (18,07 % de acierto) y 75,16 % en BLiMP, superando a Pythia-14M en todos los benchmarks evaluados con 224 veces menos tokens de entrenamiento. Es relevante como referencia reproducible de arquitectura eficiente a escala muy pequeña y como caso de entrenamiento en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con residual stream hiperesférico (nGPT), GQA con residuales de valor entre capas, convoluciones causales depthwise Canon-ABCD y FFN de grado 3 en la variedad oblícua |
| Parámetros totales | 14.564.736 (14,56 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (el repo solo distribuye pesos en BF16/safetensors; no se documentan recetas de cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`shaw_15m.safetensors`); tokenizador `bpe_4096.json` (BPE de 4096 tokens) |

Datos adicionales de arquitectura: 12 capas, d_model = 256, 8 cabezas de consulta y 2 de clave/valor (GQA 8:2), d_ff = 768, embeddings atados. El backbone concentra el 92,8 % de los parámetros (13.512.064).

## Arquitectura y entrenamiento

Shaw-15M es un transformer causal con varias modificaciones sobre el diseño PreNorm convencional. El residual stream se normaliza de forma hiperesférica (nGPT), lo que restringe las activaciones a la esfera unitaria y estabiliza el entrenamiento en dimensiones estrechas. La atención usa GQA con proporción 8:2 y residuales de valor entre capas, reduciendo el coste de la KV cache y mejorando la propagación de información entre bloques. A esto se añaden convoluciones causales depthwise Canon-ABCD (k = 4) y una FFN de grado 3 restringida a la variedad oblícua. Los embeddings de entrada y salida están atados con un vocabulario BPE de 4096 tokens, lo que libera presupuesto de parámetros hacia el backbone.

El entrenamiento se realizó desde cero en BF16 en una única RTX 4060 de 8 GB durante aproximadamente 3,9 horas, una época sobre 1,34 mil millones de tokens del dataset `codelion/fineweb-edu-1B`. La model card no documenta uso de RLHF, DPO u otro ajuste por preferencias: es un modelo base preentrenado únicamente. La evolución del proyecto pasó por un prototipo RWKV-7 con MHС y ROSA (Shaw-500K), luego por nGPT (Shaw-500K y Shaw-3.4M), y añadió BPE-2048, embeddings atados y Canon-ABCD en Shaw-3.6M antes de escalar a BPE-4096 y GQA 8:2 en Shaw-15M. El script de entrenamiento escribe `shaw_15m_trained.safetensors` por defecto para no sobrescribir los pesos publicados.

## Capacidades

- Generación de texto en inglés a partir de prompts cortos (el ejemplo de la model card usa 150 tokens nuevos con temperatura 0,75, top-k 40, min-p 0,05 y penalización de repetición de 1,15).
- Modelado de lenguaje de siguiente token: la evaluación se centra en perplejidad, BPB y precisión de predicción de palabra final (LAMBADA).
- Razonamiento gramatical superficial: 75,16 % de precisión en BLiMP sobre 67.000 pares mínimos, lo que indica sensibilidad a concordancia y restricciones sintácticas del inglés.
- Capacidad de continuar texto largo dentro de una ventana de 1024 tokens.
- No se documenta soporte de tool calling, function calling, uso como agente, modo de pensamiento con etiquetas think, visión, audio ni otras modalidades.
- Monolingüe: solo inglés.

## Casos de uso

- Evaluación reproducible de arquitecturas eficientes: usar el repositorio como punto de partida para comparar nGPT, GQA y convoluciones Canon frente a un transformer estándar de tamaño similar, reutilizando `evaluate.py` con LAMBADA, BLiMP y WikiText-103.
- Investigación sobre escalado de currículum en el régimen de 10-20 M de parámetros: entrenar variantes con `train.py` sobre el mismo formato binario (`int16` con cabecera de 16 bytes) para aislar el efecto de cada componente arquitectónico.
- Benchmark de hardware de consumo: medir tiempos de entrenamiento e inferencia en GPUs de 8 GB, ya que el modelo entero y su checkpoint (0,1 GB) caben holgadamente en memoria.
- Base para *fine-tuning* ligero en tareas de texto acotadas del inglés: por su tamaño reducido, se puede ajustar con adaptadores o entrenamiento completo en una sola GPU para clasificación o generación condicionada sobre 1024 tokens.
- Prototipado de sistemas de autocompletado o sugerencia de texto con latencia mínima en entornos sin GPU dedicada, aprovechando la carga en CPU documentada en la model card.
- Enseñanza y validación de pipelines de evaluación independientes del tokenizador: el uso de BPB en WikiText-103 permite comparar modelos con vocabularios distintos sin recalcular perplexidades entre tokenizadores.
- Pruebas de deterioro de la generación en secuencias cercanas a los 1024 tokens para caracterizar límites de contexto en modelos diminutos.

## Benchmarks y rendimiento

| Benchmark | Pythia-14M (300B Pile) | Shaw-500K (RWKV-7) | Shaw-500K (nGPT) | Shaw-3.4M | Shaw-3.6M | Shaw-15M |
|---|---:|---:|---:|---:|---:|---:|
| LAMBADA (ppl ↓) | 1.523,6 | 2.661,3 | 1.027,2 | 751,5 | 407,6 | 245,4 |
| LAMBADA (acc ↑) | 6,91 % | 6,21 % | 7,26 % | 10,54 % | 14,57 % | 18,07 % |
| BLiMP 67K (acc ↑) | 64,95 % | 51,45 % | 61,34 % | 66,80 % | 66,99 % | 75,16 % |
| WikiText-103 (BPB ↓) | 1,5731 | 2,8060 | 1,9091 | 1,7114 | 1,5514 | 1,3806 |
| Val BPB final FineWeb-Edu (↓) | — | 1,6284 | 1,5911 | 1,3777 | 1,3124 | 1,1514 |

Notas de la model card: LAMBADA usa la versión OpenAI con 5.153 ejemplos, BLiMP 67.000 pares mínimos y WikiText-103 test se mide en 1,29 M de bytes UTF-8. Se espera una variación de ±0,1 % de precisión y ±0,2 de perplejidad al reproducir con `evaluate.py`. Pythia-14M usa un vocabulario de 50.304 tokens con embeddings no atados (91,5 % de sus parámetros en embeddings, backbone de 1,19 M).

## Requisitos de hardware

- El checkpoint publicado ocupa 0,1 GB; con 14,56 M de parámetros, la inferencia en BF16 requiere menos de 100 MB de pesos y unas decenas de MB adicionales de activaciones para 1024 tokens, por lo que cabe en cualquier GPU de consumo y también en CPU.
- GPU recomendadas: no hay datos de latencia ni de throughput por GPU en la model card; el autor reporta entrenamiento en una RTX 4060 de 8 GB, y la carga admite CUDA o CPU según `model.py`.
- Opciones de despliegue: el repositorio proporciona código PyTorch propio (`model.py`) con carga directa de safetensors y un tokenizador de la librería `tokenizers`. No se documentan exportaciones a GGUF, soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste de entrenamiento de 3,9 horas en RTX 4060 para 1,34 B de tokens es el único dato de rendimiento operativo publicado.
- Al ser un modelo pequeño y con GQA 8:2, la KV cache es reducida: 2 cabezas KV en 12 capas con dimensión 256 implica un consumo de memoria mínimo en inferencia, aunque el valor exacto no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Backbone | Vocab | Contexto | LAMBADA ppl | BLiMP acc | WikiText-103 BPB | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| Shaw-15M | 14,56 M | 13,51 M | 4096 | 1024 | 245,4 | 75,16 % | 1,3806 | MIT | Hugging Face |
| Pythia-14M | 14,07 M | 1,19 M | 50.304 | 2048 | 1.523,6 | 64,95 % | 1,5731 | Apache 2.0 | Hugging Face / EleutherAI |
| Shaw-3,6M | 3,61 M | 3,35 M | 2048 | 1024 | 407,6 | 66,99 % | 1,5514 | MIT | Hugging Face |
| Shaw-3,4M | 3,44 M | 3,30 M | 512 | 1024 | 751,5 | 66,80 % | 1,7114 | MIT | Hugging Face |
| Shaw-500K (nGPT) | 565.632 | 499.520 | 512 | 1024 | 1.027,2 | 61,34 % | 1,9091 | MIT | Hugging Face |

La comparación con Pythia-14M es la más relevante: Shaw-15M tiene un contexto menor (1024 frente a 2048 tokens) y un vocabulario mucho más pequeño (4096 frente a 50.304), pero concentra el 92,8 % de sus parámetros en el backbone frente al 8,5 % de Pythia-14M, y supera a este último en LAMBADA, BLiMP y BPB de WikiText-103.

## Limitaciones y advertencias

- Solo inglés: no hay datos de rendimiento multilingüe.
- Ventana de contexto de 1024 tokens, la mitad que Pythia-14M, lo que limita tareas de razonamiento o resumen sobre documentos largos.
- Vocabulario pequeño (BPE de 4096 tokens): mayor número de tokens por palabra y posible degradación en texto fuera de dominio técnico o con caracteres no ingleses.
- Es un modelo base sin ajuste por instrucciones ni por preferencias (sin RLHF/DPO documentado); no se debe esperar obediencia a instrucciones en formato chat.
- Riesgo alto de alucinación y de generación incoherente en secuencias largas, propio de un modelo de 14,56 M de parámetros con 1,34 B de tokens de entrenamiento.
- Los benchmarks son de tipo cero-shot y de alcance acotado (perplejidad, BLiMP y LAMBADA); no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad.
- Sesgos no evaluados: el autor no publica análisis de sesgo, toxicidad ni robustez, y el dataset FineWeb-Edu sesga el dominio hacia texto educativo en inglés.
- No se documentan cuantizaciones oficiales; cualquier despliegue en GGUF o formatos de baja precisión sería no verificado por el autor.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo carece de garantías y no está pensado para producción sin validación adicional.
- Código de inferencia propio del autor: requiere revisar `requirements.txt` y la compatibilidad con versiones actuales de PyTorch, `safetensors` y `tokenizers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeye172/Shaw-15M
- Repositorio GitHub citado en la model card: https://github.com/yeye917/Shaw
- Dataset de entrenamiento: https://huggingface.co/datasets/codelion/fineweb-edu-1B
- Modelo de referencia Pythia-14M: https://huggingface.co/EleutherAI/pythia-14m
- Benchmark LAMBADA (OpenAI): https://huggingface.co/datasets/cimec/lambada
- Benchmark BLiMP: https://huggingface.co/datasets/babylm/blimp
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
