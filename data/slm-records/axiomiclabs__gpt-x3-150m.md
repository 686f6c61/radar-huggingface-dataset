# SLM-Records/AxiomicLabs__GPT-X3-150M

## Resumen

GPT-X3-150M es el modelo base de tercera generación de Axiomic Labs, una arquitectura híbrida TX5 que combina capas GDN2 (atención lineal con decaimiento de puerta) y capas de atención GQA con puerta en una proporción 3:1. Con 149.400.930 parámetros, se posiciona como un modelo de lenguaje pequeño (SLM) entrenado desde cero con la herramienta de entrenamiento TrainWork.

El modelo resuelve la necesidad de candidatos ligeros con buen rendimiento por token de cómputo: según la model card, supera a SmolLM2-135M de Hugging Face en su Intelligence Index usando aproximadamente 27 veces menos tokens de entrenamiento (75.000 millones frente a 2 billones). Axiomic Labs afirma que ocupa el primer puesto en su Open SLM Leaderboard y es el primer modelo por debajo de 150 millones de parámetros en superar un Intelligence Index de 30.

Es relevante ahora porque demuestra que un stack de 24 capas con vocabulario de 65.536 tokens y mezcla fija de nueve fuentes puede competir con modelos de contexto similar, lo que interesa a quienes despliegan modelos en hardware de consumo o en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TX5 híbrida (GDN2 + GQA con puerta), formato en tags: "gptx3", "GDN2", "hybrid" |
| Parametros totales | 149.400.930 (149M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (block_size) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; requiere custom_code en transformers |
| Capas | 24 (18 GDN2 + 6 GQA con puerta, proporción 3:1) |
| Dimensión de embedding | 576 |
| Vocabulario | 65.536 (tokenizador LFM2.5 sin BOS) |
| Tokens de entrenamiento | 75.000 millones (cómputo) / ~187.500 millones brutos |
| Tamaño del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo usa la arquitectura TX5, un stack híbrido de 24 capas con 18 bloques GDN2 y 6 bloques GQA con puerta intercalados en proporción 3:1 (tres capas GDN2 por cada capa de atención completa). Las capas GQA usan 9 cabezas de consulta y 3 cabezas KV con agrupación 3:1, dimensiones de cabeza de 64 y RoPE aplicado sobre 32 de 64 dimensiones, con normalización OffsetRMSNorm en consultas y claves. El vocabulario es de 65.536 tokens con el tokenizador LFM2.5 sin token BOS, con embeddings atados a la cabeza LM (37.748.736 parámetros). Los MLP usan SwiGLU con ratio 2,75 (1.584 unidades, 65.691.648 parámetros en total) y dropout 0. La activación es SiLU y la normalización RMSNorm.

El entrenamiento comprende 143.052 pasos sobre dos GPUs, con lote global de 524.288 tokens de cómputo por paso, e incorpora dos decisiones técnicas destacables: un objetivo de predicción de seis tokens simultáneos (TST de seis tokens) durante el primer 30 % del entrenamiento, seguido de predicción autoregresiva estándar; y un optimizador híbrido Muon + AdamW, donde Muon actualiza los pesos matriciales y AdamW los embeddings, normas, sesgos y el resto de parámetros. La mezcla de datos es fija (nueve fuentes en lugar de la mezcla progresiva de once fuentes usada en GPT-X2.5), con fuentes como el dataset Nemotron-ClimbMix de NVIDIA, UltraData-Code y UltraData-Math de OpenBMB, el set SFT propio y FactBase-DCLM de Axiomic Labs, e IFM/TxT360-v2. Son 75.000 millones de tokens de cómputo y unos 187.500 millones de tokens brutos.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto máximo de 2048 tokens.
- Razonamiento aritmético básico (ArithMark-3 de 50,90 % en la model card).
- Comprensión de sentido común y de frases (HellaSwag 46,16 %, PIQA 71,33 %).
- Respuesta a preguntas de opción múltiple (ARC-Easy 59,64 %, ARC-Challenge 31,31 %).
- Capacidad de ajuste fino mediante SFT, dado que se entrenó con datasets de SFT propios (SFTset-SLM).
- Soporte de modo híbrido de atención lineal GDN2, que reduce costes de atención en contexto corto y medio.
- No se documentan en la información disponible capacidades de tool calling, función calling, agentes, razonamiento multietapa, visión, audio ni modo de pensamiento. Tampoco se menciona soporte multilingüe más allá del inglés.

## Casos de uso

- Clasificación y etiquetado de texto en inglés en lotes: con 149 millones de parámetros y pesos de aproximadamente 0,6 GB, el modelo puede ejecutarse en CPU y servir como clasificador de bajo coste para filtrado de contenido.
- Generación de frases cortas o completado de plantillas en aplicaciones de línea de comandos: sus 2048 tokens de contexto y su baja huella de memoria lo hacen adecuado para entornos locales sin GPU.
- Prototipado de pipelines de NLP: útil como punto de partida en investigación de arquitecturas híbridas GDN2/GQA, al ser entrenado desde cero y con pesos públicos en safetensors.
- Evaluación educativa de modelos pequeños: sirve para comparar el efecto de nuevos tokenizadores o de objetivos de entrenamiento TST frente a la predicción autoregresiva clásica.
- Detección de alucinaciones y de sesgos en modelos pequeños: al ser un modelo de 149M con Apache 2.0, se puede auditar y reproducir en laboratorios con hardware limitado.
- Generación de texto para pruebas de estrés de cuantización: la model card no documenta cuantizaciones, pero su tamaño permite convertirlo a GGUF y medir pérdida de rendimiento en tareas de opción múltiple.
- Tareas de razonamiento aritmético sencillo en entornos sin GPU: su resultado de 50,90 % en ArithMark-3 sugiere un uso razonable en problemas de un paso.

## Benchmarks y rendimiento

Los datos provienen de la tabla de la model card y del Open SLM Leaderboard de Axiomic Labs. El Intelligence Index combina HellaSwag, ARC combinado, PIQA y ArithMark-3 con pesos de 1,00, 1,00, 1,00 y 0,65 respectivamente, después de normalizar por azar.

| Modelo | Organización | Parámetros | Intelligence Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-X3-150M | Axiomic Labs | 149M | 33,05 | 46,16 % | 59,64 % | 31,31 % | 71,33 % | 50,90 % |
| LFM2.5-350M-Base | LiquidAI | 354,5M | 30,50 | 44,98 % | 68,86 % | 40,96 % | 67,68 % | 35,90 % |
| Boris-2-Preview-1 | OpenCerebral | 144M | 27,91 | 45,23 % | 58,38 % | 29,95 % | 69,21 % | 37,60 % |
| cagliostro-v3.5 | Bench Labs | 146,35M | 27,49 | 43,41 % | 53,75 % | 29,35 % | 68,06 % | 45,30 % |
| SmolLM2-135M | Hugging Face | 135M | 27,13 | 43,22 % | 58,63 % | 29,69 % | 68,44 % | 39,20 % |
| GPT-X2.5-135M | Axiomic Labs | 135M | 25,17 | 40,57 % | 51,81 % | 29,18 % | 69,42 % | 38,40 % |
| Gemma-3-270M | Google | 268,1M | 25,16 | 41,33 % | 57,11 % | 28,24 % | 68,66 % | 35,60 % |
| MobileLLM-R1-140M-base | Meta (Facebook) | 140M | 24,64 | 33,84 % | 49,92 % | 24,74 % | 63,22 % | 65,70 % |
| GPT-2 Medium | OpenAI | 354,8M | 19,68 | 39,33 % | 43,35 % | 24,91 % | 66,10 % | 34,60 % |
| GPT-2 (124M) | OpenAI | 124M | 13,58 | 31,26 % | 39,35 % | 22,35 % | 62,08 % | 35,70 % |

No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible; los benchmarks son los cinco recogidos en la tabla. La model card compara el coste de entrenamiento estimado como 6 × parámetros × tokens de entrenamiento y afirma que GPT-X3-150M supera el Intelligence Index de SmolLM2-135M usando unos 75.000 millones de tokens de entrenamiento frente a 2 billones del modelo de Hugging Face (unas 27 veces menos).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,3 GB de pesos (299 MB) más el estado de las capas GDN2 y la caché KV de las 6 capas GQA; la huella total ronda los 0,4–0,5 GB con contexto de 2048 tokens. En int8 bajaría a unos 0,15 GB de pesos.
- GPU recomendadas: cualquiera con más de 2 GB de VRAM, como una RTX 3060, RTX 4090 o A100/H100; también funciona en CPU, aunque la model card no reporta latencias.
- Cabe en GPU de consumo ampliamente: RTX 3060, 4060, 4090, GPUs integradas Apple Silicon y dispositivos con más de 1 GB de RAM libre.
- Opciones de despliegue: transformers con `trust_remote_code=True` (la etiqueta indica `custom_code`), lo que sugiere que la arquitectura TX5 no está integrada de serie en transformers; no se confirma soporte de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| GPT-X3-150M | 149,4M | 2048 | 33,05 | Apache 2.0 | Hugging Face (SLM-Records/AxiomicLabs__GPT-X3-150M) |
| SmolLM2-135M | 135M | No disponible | 27,13 | No disponible en la información | Hugging Face |
| Gemma-3-270M | 268,1M | No disponible | 25,16 | No disponible en la información | Google |
| GPT-2 Medium | 354,8M | 1024 (según GPT-2 clásico, no disponible en la información) | 19,68 | No disponible en la información | OpenAI |

La ventaja declarada de GPT-X3-150M frente a SmolLM2-135M es una mejora de unos 5,9 puntos en el Intelligence Index con un 10 % más de parámetros y un coste de entrenamiento mucho menor en tokens. Frente a Gemma-3-270M, casi duplica el índice con un 44 % menos de parámetros. Frente a GPT-2 Medium, reduce parámetros en un 58 % y mejora el índice en 13,37 puntos. Las cifras de contexto y licencia de los modelos comparables no figuran en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: no hay evidencia de capacidades multilingües y el uso en castellano o en otros idiomas será deficiente.
- Contexto de 2048 tokens: insuficiente para tareas que requieran documentos extensos, conversaciones largas o recuperación aumentada con fragmentos múltiples.
- Sesgos heredados de los datos: los conjuntos de entrenamiento (Nemotron-ClimbMix, UltraData, TxT360) incluyen texto web, por lo que es esperable sesgo de género, cultura y punto de vista anglosajón; no se documenta evaluación de sesgos.
- Riesgo de alucinación: modelo base sin ajuste por RLHF/DPO documentado; no se garantiza veracidad factual en respuestas abiertas.
- Requiere `trust_remote_code` al cargar en transformers; la arquitectura TX5 es personalizada y no está verificada fuera del marco del autor, lo que aumenta el riesgo de seguridad si se carga código no auditado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (por ejemplo, Nemotron-ClimbMix o TxT360) por si imponen restricciones adicionales.
- Las afirmaciones de posición en el ranking (#1 en Open SLM Leaderboard, primer modelo sub-150M con índice > 30) provienen del propio autor y se refieren a su leaderboard, no a una clasificación independiente.
- No hay resultados publicados en MMLU, HumanEval ni GSM8K, por lo que no se puede estimar su rendimiento en código, matemáticas complejas ni conocimiento general.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el modelo tiene publicaciones recientes y no ha sido validado por terceros.
- El nombre de fuente del dataset de SFT y el resto del contenido de la model card quedan truncados en la información disponible; no se puede confirmar la composición completa de datos.

## Enlaces

- [Hugging Face: SLM-Records/AxiomicLabs__GPT-X3-150M](https://huggingface.co/SLM-Records/AxiomicLabs__GPT-X3-150M)
- [Open SLM Leaderboard (Space de Axiomic Labs)](https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard)
- Dataset nvidia/Nemotron-ClimbMix (referenciado en la model card)
- Dataset openbmb/UltraData-Code (referenciado en la model card)
- Dataset openbmb/UltraData-Math (referenciado en la model card)
- Dataset AxiomicLabs/SFTset-SLM (referenciado en la model card)
- Dataset AxiomicLabs/FactBase-DCLM (referenciado en la model card)
- Dataset IFM/TxT360-v2 (referenciado en la model card)
- No se enlazan papers, blogs ni repositorios adicionales en la información disponible.
