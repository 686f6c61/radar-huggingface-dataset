# SLM-Records/nkthebass__tinybrainbot-3m-v2-base

## Resumen

TinyBrainBot-3M-v2-Base es un modelo de lenguaje de 2,94 millones de parametros entrenado desde cero por el usuario SLM-Records (nkthebass) como un Llama plano (`LlamaForCausalLM`), sin codigo personalizado. Es la continuacion de TinyBrainBot-3M-Base, reconstruido con un objetivo de equilibrio: priorizar sentido comun, hechos y preguntas y respuestas, con aritmetica de escuela primaria que generalice a formulaciones no vistas.

El modelo se entrena con 6,05B de tokens sobre un corpus que mezcla FineWeb-Edu, Cosmopedia, TinyStories, Wikipedia, Orca-Math, SmolLM-corpus y GooAQ. Con 1.024 tokens de contexto y un vocabulario BPE byte-level de 4.096 tokens disenado a medida, esta pensado como banco de pruebas de entrenamiento a pequena escala y de evaluacion de modelos de menos de 3M de parametros, no como asistente conversacional.

La relevancia actual reside en su publicacion dentro de la Open SLM Leaderboard, donde ocupa el primer puesto entre los modelos de 3M o menos (Intelligence Index 11,36) por delante de GPT-S3-3M, Tokle-3M, pulvis-v2 y Purrence-3M. Es un modelo base: continua texto, no conversa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`), GQA, RoPE, RMSNorm, SwiGLU |
| Parametros totales | 2.942.928 (2,35M no-embedding + 0,59M embedding atado) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16 GGUF disponible (6 MB). Q8_0 no es posible porque hidden size 144 no es multiplo de 32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (F16) |
| Dimensiones | hidden 144, 10 capas, 3 cabezas de consulta de 48 con 1 cabeza KV, SwiGLU 416 |
| Vocabulario | 4.096 tokens BPE byte-level entrenado a medida (digitos separados uno por token, espaciado preservado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estandar con arquitectura Llama (hidden 144, 10 capas, GQA con 3 cabezas de consulta de 48 dimensiones y una unica cabeza KV, SwiGLU de 416, RMSNorm y RoPE). No incorpora atencion lineal ni tecnicas de decodificacion especulativa conocidas. El tokenizador BPE byte-level de 4.096 tokens se entreno especificamente para este modelo, con separacion de digitos uno por token para favorecer el razonamiento aritmetico.

El entrenamiento consta de 6,05B de tokens en tres fases: primero los 4,72B del pretraining heredado de TinyBrainBot-3M-Base (step 36.000), despues 0,81B de pretraining nuevo y una fase final de decaimiento de 0,51B. La mezcla de la fase nueva incluye 25% de preguntas y respuestas y hechos destilados, 20% de aritmetica en multiples formatos, 15% de Cosmopedia WikiHow y datos destilados de sentido comun, 13% de Cosmopedia Stanford y OpenStax, 12% de TinyStories, 10% de FineWeb-Edu y 5% de lead-in de Wikipedia. La fase de decaimiento (0,51B) reparte 31,3% en Q&A y hechos (incluido GooAQ), 22% en sentido comun y guias practicas, y el resto en texto de manual escolar. Los pesos se reemplazaron el 28 de noviembre de 2026 tras rehacer solo el ultimo decaimiento de 0,51B, anadiendo Q&A de ciencia escolar y libros de texto; ARC-Easy subio de 33,38 a 37,21 y ARC-Challenge de 22,53 a 25,00. No se menciona RLHF ni DPO.

## Capacidades

- Continuacion de texto en ingles: generacion autoregresiva de texto breve y sencillo; es un modelo base, no un modelo de chat entrenado.
- Razonamiento elemental y sentido comun limitado a dominio escolar: parcial en tareas tipo ARC-Easy y HellaSwag.
- Aritmetica de escuela primaria: resuelve problemas verbales simples, con capacidad limitada de generalizacion a formulaciones y formatos numericos no vistos.
- Conocimiento factual muy acotado (leads de Wikipedia, textos educativos).
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso encadenado.
- Capacidad multilingue: solo ingles.
- Sin capacidades especiales declaradas (sin modo de pensamiento, vision ni audio).

## Casos de uso

- Banco de pruebas de pipelines de entrenamiento desde cero: sirve para validar tokenizadores BPE a medida, curriculum de datos y fases de decaimiento con un presupuesto de computo minimo, reproduciendo la receta descrita en la model card.
- Investigacion academica sobre escalado y curricula: permite estudiar el efecto de mezclas (Q&A frente a aritmetica o texto editorial) a escala de 2,94M con coste despreciable.
- Evaluacion comparativa en leaderboards de SLM: su uso como referencia dentro de la Open SLM Leaderboard facilita comparar recetas y tokenizadores frente a GPT-S3-3M, Tokle-3M, pulvis-v2 y Purrence-3M.
- Aritmetica educativa experimental: genera continuaciones de problemas verbales elementales con precision medida en conjuntos hold-out (34,2 a 40,7 en pruebas ajenas a training), adecuado para prototipar ejercicios escolares de bajo coste.
- Autocompletado de texto sencillo en bordes y dispositivos: con 6 MB de GGUF F16 se integra en llama.cpp, LM Studio o Jan para tareas de completado muy acotadas y sin requisitos de calidad humana.
- Docencia y experimentos de investigacion abierta: el modelo base permite demostrar de forma practica conceptos de transformer (GQA, RoPE, RMSNorm) con un peso descargable de 0,0 GB en repo y carga inmediata en transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, acc_norm, no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| ARC-Easy (test) | acc_norm (0-shot) | 37,21 |
| ARC-Challenge (test) | acc_norm (0-shot) | 25,00 |
| HellaSwag (validation) | acc_norm (0-shot) | 27,38 |
| PIQA (validation) | acc_norm (0-shot) | 56,58 |
| ArithMark-3.0 (train) | acc_norm (0-shot) | 44,60 |

Comparativa declarada frente a otros modelos de 3M o menos:

| Modelo | Parametros | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|---|---|---|---|---|---|---|
| TinyBrainBot-3M-v2-Base | 2,94M | 11,36 | 27,38 | 37,21 | 25,00 | 56,58 | 44,60 |
| GPT-S3-3M | 2,97M | 9,61 | 27,68 | 34,76 | 23,12 | 57,02 | 39,10 |
| Tokle-3M | 2,91M | 8,91 | 27,20 | 34,85 | 23,98 | 55,01 | 40,80 |
| pulvis-v2 | 2,96M | 8,62 | 27,93 | 31,86 | 22,78 | 56,86 | 37,40 |
| Purrence-3M | 2,99M | 8,49 | 27,81 | 34,55 | 23,63 | 56,64 | 34,80 |

Pruebas de aritmetica hold-out declaradas en la model card (acc_norm, no verificadas):

| Conjunto | Resultado |
|---|---|
| ArithMark-3 (publico, referencia) | 44,6 |
| Historias de aritmetica escritas por Gemma (544) | 34,2 |
| Historias de aritmetica escritas por Llama (1.093) | 38,3 |
| 23 temas ausentes en ArithMark-3, formulaciones nuevas (1.380) | 40,7 |
| Posiciones desconocidas, distractores, tablas y disenos (480) | 36,0 |
| Formatos numericos hold-out: grandes / con comas / moneda | 40,1 / 46,9 / 44,5 |
| Ecuaciones sin contexto de ArithMark-3 | 31,1 |
| ArithMark-2 | 28,0 |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en F16 (6 MB el archivo GGUF, parametros en fp16 ~6 MB); practicamente insignificante en CPU.
- GPU recomendadas: cualquier GPU moderna o incluso CPU; transporte a CUDA o MPS con `device_map="auto"` sin necesidad de aceleracion.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso iGPU) y en Raspberry Pi.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp, LM Studio y Jan mediante el GGUF F16. text-generation-inference figura en los tags del repo y `endpoints_compatible` esta habilitado en el Hub, por lo que el endpoint de Inference API deberia funcionar.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Int Index | ARC-E | ArithMark-3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| TinyBrainBot-3M-v2-Base | 2,94M | 1.024 | 11,36 | 37,21 | 44,60 | Apache 2.0 | HF (safetensors + GGUF F16) |
| GPT-S3-3M | 2,97M | no disponible | 9,61 | 34,76 | 39,10 | no disponible | HF (segun leaderboard) |
| Tokle-3M | 2,91M | no disponible | 8,91 | 34,85 | 40,80 | no disponible | HF (segun leaderboard) |
| Purrence-3M | 2,99M | no disponible | 8,49 | 34,55 | 34,80 | no disponible | HF (segun leaderboard) |

## Limitaciones y advertencias

- Modelo base: continua texto, no sigue instrucciones ni mantiene conversacion; no usar como asistente de chat sin ajuste.
- Ventana de contexto muy reducida (1.024 tokens): no apto para documentos largos ni conversaciones extensas.
- Solo ingles: no hay soporte multilingue.
- Calidad generativa muy baja esperable por escala (2,94M parametros); las continuaciones son breves y simples, con alto riesgo de incoherencia y alucinacion.
- Razonamiento y aritmetica limitados: los resultados en conjuntos hold-out caen respecto a ArithMark-3 (28,0 en ArithMark-2, 31,1 en ecuaciones sin contexto).
- Resultados de benchmarks no verificados por terceros (`verified: false` en model-index).
- Sin datos declarados sobre sesgos; por el corpus (Wikipedia, FineWeb-Edu, Cosmopedia) se esperan sesgos de dominio escolar y anglosajon.
- Licencia Apache 2.0: permite uso comercial y modificacion, con atribucion y conservacion del aviso de licencia.
- Limitacion tecnica de cuantizacion: al ser hidden size 144 (no multiplo de 32), no existe cuantizacion Q8_0 en GGUF, lo que limita el despliegue en herramientas que solo aceptan cuantizaciones de 8 bits.
- Pesos reemplazados el 2026-11-28: quien usase la primera subida deberia revalidar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-3m-v2-base
- Modelo original citado en la model card: https://huggingface.co/nkthebass/tinybrainbot-3m-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Datasets de entrenamiento citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia, https://huggingface.co/datasets/roneneldan/TinyStories, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/sentence-transformers/gooaq
