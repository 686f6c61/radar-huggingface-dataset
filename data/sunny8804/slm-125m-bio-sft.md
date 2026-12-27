# Sunny8804/slm-125m-bio-sft

## Resumen

`slm-125m-bio-sft` es un modelo de lenguaje pequeno (SLM) de 125,8 millones de parametros especializado en respuesta a preguntas biomedicas con fundamento en un contexto ("grounded QA"). Lo desarrolla el usuario Sunny8804 y deriva de `Sunny8804/slm-125m-bio-base`, un checkpoint preentrenado desde cero con arquitectura de estilo Llama y un tokenizador BPE byte-level propio de 16.384 entradas.

El modelo resuelve un problema muy concreto: generar respuestas breves y verificables extrayendo informacion numerica o factual exclusivamente del contexto proporcionado, y abstenerse ("refusal") cuando la respuesta no aparece en dicho contexto. Para ello se le aplico ajuste supervisado (SFT) sobre 11.627 registros limpios de QA con fundamento y tareas multiples (resumen, bullets, JSON, explicacion), con un 9,99 % de ejemplos de rechazo. Su relevancia practica reside en la eficiencia: con 125,8 M de parametros y una ventana de contexto de 1.024 tokens, sirve como componente de bajo coste en pipelines de extraccion y validacion documental.

La ficha se enmarca en un proyecto de investigacion e ingenieria ("showcase") que incluye el modelo base y tres variantes de alineamiento posteriores (DPO, GRPO, RLAIF y RAFT). El autor advierte explicitamente de que el modelo no es asesoramiento medico y puede alucinar dosis, mecanismos o cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama, embeddings atados (tied embeddings) |
| Parametros totales | 125.848.320 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el autor solo documenta carga en `torch.bfloat16`; el repo contiene safetensors) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`), repo de 0,3 GB |
| Vocabulario | 16.384 (BPE byte-level propio) |
| Modelo base | `Sunny8804/slm-125m-bio-base` |
| Pipeline en el Hub | `text-generation` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con 125.848.320 parametros, embeddings atados y una ventana de contexto de 1.024 tokens. Emplea un tokenizador BPE byte-level entrenado especificamente para el proyecto con 16.384 entradas, lo que reduce el coste de la matriz de embeddings respecto a tokenizadores de mayor tamano. Fue entrenado "from scratch", sin inicializar pesos de otro modelo.

El checkpoint base se preentreno durante 2 epocas sobre 1,63 mil millones de tokens (3,26 mil millones de tokens vistos) con una perplejidad de validacion de 14,48. Sobre el se aplico SFT con un pool de datos estrictamente disjunto (`A_sft`, 2.400 fragmentos biomedicos, excluyendo `fineweb-edu`, con 0 solapamiento de 13-gramas con los pools de RL, validacion y evaluacion ni con `PubMedQA`/`MedMCQA`). El conjunto de datos paso de 13.198 pares brutos (11.998 de QA con fundamento y 1.200 multitarea) a 11.627 registros limpios: 10.465 respondibles y 1.162 rechazos (9,99 %), tras descartar 337 por fidelidad, limitar rechazos en 1.224, y eliminar 5 por formato y 5 duplicados exactos. La particion fue de 11.045 de entrenamiento y 582 de validacion, con mascara de perdida tipo `-100` aplicada solo a los tokens del asistente (media de 360,9 tokens por registro; 6,01 % de tokens aprendidos).

El entrenamiento se ejecuto en 4 GPU H100 con DDP durante 4 epocas (692 pasos), con una tasa de aprendizaje de 5e-5. El mejor resultado fue `val_loss=0.9302` (`val_ppl=2.535`), con un coste de GPU de 0,453 dolares (0,62 facturados). El ajuste SFT produjo el salto principal respecto al base: la fidelidad numerica ("numeric grounding") paso del 72,29 % al 97,69 % (+25,4 puntos porcentuales), la puntuacion F1 de rechazo subio de 0,000 a 0,915 y la longitud media de salida se contrajo de 107,8 a 15,0 tokens. Segun el autor, el SFT supera al base de forma significativa con un juez con posiciones intercambiadas (`base` con tasa de victoria del 10,0 % +/- 5,1 % y 0/30 en prompts no respondibles).

## Capacidades

- Generacion de texto en ingles orientada a dominios biomedicos y medicos.
- Respuesta a preguntas ("grounded QA") que extrae informacion factual y numerica del contexto proporcionado.
- Abstencion controlada: detecta preguntas no respondibles con el contexto y genera un rechazo explicito (F1 de rechazo de 0,915 en la evaluacion del autor).
- Tareas multitarea de instruccion: resumen (`summarize`), listas de puntos (`bullets`), salida en formato JSON y explicaciones.
- Formato de chat con tokens especiales de sistema, usuario y asistente (`<|system|>`, `<|user|>`, `<|assistant|>`), tal como se documenta en el ejemplo de uso.
- Soporte de `text-generation-inference` y de endpoints compatibles (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de datos numericos de literatura biomedica: el modelo responde consignas como "How many fibroblast cultures were cultured?" cargando fragmentos de articulos como contexto y devuelve el dato exacto en pocos tokens (15,0 de media), lo que reduce el coste de post-procesado.
- Clasificacion de preguntas no respondibles en un pipeline RAG: gracias al F1 de rechazo de 0,915, puede actuar como filtro previo que descarta consultas cuya respuesta no esta en los documentos recuperados, evitando respuestas fabricadas.
- Resumen y listas de puntos de fichas tecnicas o abstracts: las tareas `summarize` y `bullets` incluidas en el SFT permiten generar resumenes breves de fragmentos de hasta 1.024 tokens.
- Generacion de salidas JSON para ingestion en bases de datos: la tarea `json` del conjunto multitarea permite estructurar informacion extraida de un contexto en un objeto serializable, integrable en pipelines ETL.
- Prototipado y docencia sobre alineamiento: al ser un modelo de 125,8 M entrenado desde cero, sirve para reproducir end-to-end el ciclo preentrenamiento → SFT → DPO/GRPO/RLAIF/RAFT con costes de computo muy bajos (el proyecto completo costo 23,33 dolares facturados en Modal).
- Evaluacion de tecnicas de anclaje y fidelidad: su pequenez permite ejecutar miles de prompts de prueba con un juez automatico para medir hallucination o atribucion de citas, como hizo el autor con un juez Gemini y posiciones intercambiadas.
- Inferencia en entornos con recursos muy limitados: con 0,3 GB de pesos en safetensors, cabe en CPU o en GPU de gama de entrada para tareas de extraccion de baja latencia, sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

El autor publica una evaluacion comparativa de 6 checkpoints sobre un pool de evaluacion disjunto (`D_eval`, n=240) con un juez Gemini de posiciones intercambiadas. Los datos se transcriben tal cual, sin relleno:

| Modelo | Perplejidad val compartida | Fidelidad numerica % (n) | Rechazo P / R / F1 | Tokens de salida medios | Tasa de victoria vs SFT (n=60, IC 95 %) |
|---|---:|---:|---:|---:|---:|
| `slm-125m-bio-base` | 23,813 | 72,29 % (16) | 0,000 / 0,000 / 0,000 | 107,8 | 10,0 % +/- 5,1 % (significativamente peor) |
| `slm-125m-bio-sft` | 28,929 | 97,69 % (36) | 0,931 / 0,900 / 0,915 | 15,0 | Referencia |
| `slm-125m-bio-dpo` | 28,930 | 97,69 % (36) | 0,900 / 0,900 / 0,900 | 15,0 | 50,0 % +/- 2,3 % (n.s.) |
| `slm-125m-bio-grpo` | 28,915 | 96,08 % (34) | 0,923 / 0,900 / 0,911 | 15,4 | 50,8 % +/- 1,6 % (n.s.) |
| `slm-125m-bio-rlaif` | 28,925 | 97,47 % (33) | 0,878 / 0,900 / 0,889 | 15,2 | 52,5 % +/- 3,6 % (n.s.) |
| `slm-125m-bio-raft` | 28,379 | 93,14 % (34) | 0,841 / 0,925 / 0,881 | 15,1 | 51,7 % +/- 4,0 % (n.s.) |

Desglose del juez por tipo de prompt para `slm-125m-bio-sft` frente a sus alternativas: las variantes de RL no alcanzan significacion estadistica con n=60 (54-59 empates de 60 pares voraces frente a SFT). En el subconjunto de prompts respondibles (n=30), `rlaif` obtiene un 55,0 % +/- 7,2 % frente a SFT; en no respondibles (n=30), todas empatan con el 50 %. No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento de inferencia declarado: en 1xH100 con `batch=1`, `seq=128`, `gen=64`, los 6 checkpoints estan limitados por lanzamiento de kernels de Python, con aproximadamente 190-209 tokens/s y una aceleracion de cache KV de 0,98-1,00x. El autor atribuye este cuello de botella a la pequenez del modelo en ese regimen de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16, alrededor de 0,25 GB para los pesos (125,8 M de parametros); en fp32, aproximadamente 0,5 GB. El autor no publica cifras de memoria total con cache KV.
- GPU recomendadas: el autor ejecuto entrenamiento en 4xH100 (SFT con DDP) y mediciones de rendimiento en 1xH100. Para inferencia, cualquier GPU comercial es sobrada dado el tamano del modelo.
- Consumer GPU: cabe holgadamente en cualquier GPU consumer (RTX 4090, RTX 3090, RTX 3060, incluso iGPU), y tambien en CPU.
- Modelos evaluados en el benchmark de inferencia: 1xH100 con `batch=1`, `seq=128`, `gen=64`, 190-209 tokens/s.
- Opciones de despliegue: la model card documenta `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y `text-generation-inference` / endpoints compatibles (tag `endpoints_compatible`). La conversion a GGUF, el soporte en llama.cpp u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: unicamente los 190-209 tokens/s del escenario 1xH100 con batch 1; no hay datos de batching ni de latencia en otros regimenes.
- Coste del proyecto completo: 23,33 dolares facturados en Modal para todo el pipeline (preparacion de datos, tokenizador, preentrenamiento de 2 epocas en 8xH100, SFT, DPO, GRPO, RLAIF/PPO y RAFT, y evaluaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad numerica | Rechazo F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `Sunny8804/slm-125m-bio-sft` | 125,8 M | 1.024 | 97,69 % | 0,915 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| `Sunny8804/slm-125m-bio-base` | 125,8 M | 1.024 | 72,29 % | 0,000 | Apache-2.0 (segun la familia del modelo) | Hugging Face |
| `Sunny8804/slm-125m-bio-dpo` | 125,8 M | 1.024 | 97,69 % | 0,900 | Apache-2.0 | Hugging Face |
| `Sunny8804/slm-125m-bio-grpo` | 125,8 M | 1.024 | 96,08 % | 0,911 | Apache-2.0 | Hugging Face |
| `Sunny8804/slm-125m-bio-rlaif` | 125,8 M | 1.024 | 97,47 % | 0,889 | Apache-2.0 | Hugging Face |
| `Sunny8804/slm-125m-bio-raft` | 125,8 M | 1.024 | 93,14 % | 0,881 | Apache-2.0 | Hugging Face |

No se han proporcionado datos para comparar con modelos biomedicos de otras familias (por ejemplo, model cards de terceros con evaluaciones de QA biomedico). La informacion disponible solo permite la comparativa interna de la familia `slm-125m-bio`.

## Limitaciones y advertencias

- El propio autor lo etiqueta como "Research & Engineering Showcase — Not Medical Advice": puede alucinar hechos, dosis o mecanismos y no debe emplearse para decisiones clinicas o medicas.
- Ventana de contexto muy corta: 1.024 tokens, lo que limita el tamano del contexto que puede procesar en una sola llamada.
- Solo ingles; no se documenta soporte multilingue.
- "Alignment tax": la perplejidad de validacion sobre el dataset de preentrenamiento bruto empeora de 23,813 (base) a 28,379-28,930 tras el ajuste a respuestas de chat cortas, lo que indica una perdida de capacidad de modelado de lenguaje general.
- Deltas de RL muy pequenos: las variantes DPO, GRPO y RLAIF producen 54-59 empates de 60 pares voraces frente a SFT y ninguna cruza la significacion estadistica al 50 % con n=60. La mejora del ajuste proviene practicamente toda del SFT.
- Evaluacion con n=240 en `D_eval` y n=60 en el juez; las comparativas tienen intervalos de confianza amplios y no sustituyen evaluaciones a mayor escala.
- Rendimiento de inferencia limitado por lanzamiento de kernels en Python en el escenario medido (batch=1), no por el calculo del modelo.
- Riesgo de rechazo excesivo o insuficiente: el F1 de rechazo de 0,915 implica precision 0,931 y exhaustividad 0,900, con margen de error tanto en respuestas no respondibles como en respondibles.
- Riesgo de sesgo del dataset: los datos provienen de un pool biomedico propio y de un preentrenamiento de 1,63 B de tokens, sin documentar la composicion demografica ni la cobertura de subdominios clinicos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; no se documentan clausulas adicionales de uso aceptable en la ficha.
- Modelo con 0 descargas y 0 likes en el Hub en la fecha de consulta: no hay evidencia comunitaria de uso en produccion ni mantenedores externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunny8804/slm-125m-bio-sft
- Modelo base: https://huggingface.co/Sunny8804/slm-125m-bio-base
- Variante DPO: https://huggingface.co/Sunny8804/slm-125m-bio-dpo
- Variante GRPO: el enlace aparece truncado en la model card (`https://huggingfa...`); no disponible completo
- Variantes RLAIF y RAFT: no disponibles como enlace en la informacion proporcionada
- Repositorio de codigo, paper, blog o demo: no disponibles en la informacion proporcionada
