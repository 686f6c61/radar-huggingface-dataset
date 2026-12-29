# psp-dada/Qwen3-4B-Math-RL-Teacher

## Resumen

`psp-dada/Qwen3-4B-Math-RL-Teacher` es un ajuste fino de dominio de `Qwen/Qwen3-4B` orientado a razonamiento matematico textual, publicado por el usuario psp-dada como parte del proyecto Uni-OPD (Unifying On-Policy Distillation with a Dual-Perspective Recipe), aceptado en ICLR 2027. El modelo se entrena con GRPO sobre el subconjunto DeepMath-103K durante 500 pasos y se distribuye como "teacher" (profesor) especializado dentro del marco de destilacion on-policy (OPD) de Uni-OPD, que consolida el conocimiento de uno o varios profesores expertos en un unico modelo estudiante.

Su relevancia actual radica en que sirve como componente de un pipeline de destilacion: no esta pensado principalmente como asistente conversacional general, sino como fuente de supervision por token para estudiantes mas pequenos o multimodales. La mejora reportada frente al Qwen3-4B base es notable en competiciones matematicas: la media de AIME 2024, AIME 2025, HMMT 25 Feb. y HMMT 25 Nov. pasa de 15,9 a 46,6 puntos.

El modelo tiene 4.411.424.256 parametros, se almacena en bf16 (repo de 8,8 GB) y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y compatibilidad con transformers y text-generation-inference. La model card esta orientada a idioma ingles y no detalla la longitud de contexto, las cuantizaciones disponibles ni la composicion completa del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (segun la model card: `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); repo de 8,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer denso de 4,41 mil millones de parametros con cabezal de generacion de texto causal. Sobre esta base se aplica aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) durante 500 pasos, entrenando sobre el subconjunto DeepMath-103K (el dataset asociado en el Hub es `Keven16/G-OPD-Training-Data`). El resultado es un "RL Teacher" de dominio matematico, es decir, un modelo reforzado para producir cadenas de razonamiento matematico de alta calidad que luego se usan como supervision en la destilacion on-policy.

La innovacion tecnica no reside en el modelo individual sino en el marco Uni-OPD que lo emplea, que ataca dos cuellos de botella de la destilacion on-policy: la exploracion insuficiente de estados generados por el estudiante y la fiabilidad de la supervision del profesor. Para ello propone un equilibrio de datos offline consciente de la dificultad (sobre-muestreo de prompts de dificultad media), un equilibrio online consciente de la correccion (filtrado dinamico de rollouts correctos e incorrectos) y una calibracion de margenes guiada por el resultado (outcome-guided margin calibration) que usa la recompensa global para reordenar las trayectorias. El modelo esta etiquetado con `GRPO`, `OPD`, `Uni-OPD` y `math`.

## Capacidades

- Generacion de texto y razonamiento matematico textual, con cadenas de pensamiento extensas.
- Entrenado especificamente para problemas de competicion (AIME, HMMT) mediante RL con recompensas de resultado.
- Actua como profesor de destilacion on-policy: su distribucion de tokens sirve para guiar a un estudiante (single-teacher, multi-teacher y strong-to-weak).
- Compatible con la infraestructura de Unni-OPD mediante servidor SGLang (`launch_server --tp 1`) y scripts de entrenamiento del repositorio.
- Compatible con `transformers` (AutoModelForCausalLM, AutoTokenizer) y con text-generation-inference / endpoints.
- Capacidad de tool calling, agentes, vision o audio: no disponible (la model card no las menciona).
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Destilacion on-policy en un pipeline de RL: servir como profesor en Uni-OPD para entrenar un estudiante mas pequeno o multimodal, generando supervision por token sobre rollouts del estudiante.
- Generacion de datos sinteticos matematicos de alta calidad: producir soluciones paso a paso para problemas de competicion que luego se filtran por resultado y se usan para SFT.
- Aumento de datasets de razonamiento: complementar DeepMath u otros conjuntos con trazas de razonamiento reforzadas por RL para tareas de algebra, numero y probabilidad.
- Evaluacion comparativa de modelos matematicos: usarse como referencia de "techo" frente a un estudiante en benchmarks como AIME 2024/25 o HMMT.
- Investigacion en GRPO y destilacion: experimentar con variantes de recompensa y calibracion de margenes en un modelo de 4B manejable en una sola GPU.
- Tutor de resolucion de problemas en ingles: responder a preguntas de matematicas de nivel universitario mostrando el desarrollo paso a paso.
- Fine-tuning posterior: como punto de partida (checkpoint RL) para ajustes especificos de dominio en tareas cuantitativas.

## Benchmarks y rendimiento

Datos publicados en la model card (porcentaje de acierto):

| Modelo | AIME 2024 | AIME 2025 | HMMT 25 Feb. | HMMT 25 Nov. | Media |
|---|---|---|---|---|---|
| Qwen3-4B (base, estudiante) | 23,0 | 19,3 | 12,3 | 9,2 | 15,9 |
| Qwen3-4B-Math-RL-Teacher | 60,1 | 55,1 | 32,5 | 38,5 | 46,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros modelos comparables en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 8,8 GB de pesos mas KV cache; se recomienda una GPU con 16-24 GB (RTX 4090, RTX A6000, L4, A10G) para uso local con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 4080/3090 (16-24 GB) en bf16; con cuantizacion a 8 bits o 4 bits podria ejecutarse en GPUs de 8-12 GB (cuantizaciones no publicadas por el autor, habria que generarlas con herramientas tipo llama.cpp o AWQ/GPTQ).
- Profesores de destilacion: la model card muestra despliegue con SGLang y `--tp 1`, es decir, una sola GPU es suficiente para servir al profesor.
- Opciones de despliegue: `transformers`, text-generation-inference, SGLang (configuracion oficial en la model card) y, mediante conversion, llama.cpp/Ollama/vLLM (no documentado por el autor).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media AIME/HMMT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B (base) | 4,41 B | no disponible | 15,9 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-RL-Teacher | 4,41 B | no disponible | 46,6 | Apache 2.0 | Hugging Face |
| Otros modelos de razonamiento matematico de ~4-7B | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de la comparacion directa con el modelo base; no hay datos en la informacion proporcionada sobre Qwen2.5-Math, DeepSeek-R1-Distill u otras alternativas.

## Limitaciones y advertencias

- Es un modelo especializado en matematicas en ingles: el rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del Qwen3-4B general.
- Riesgo de alucinacion en pasos intermedios de razonamiento: el RL con recompensa de resultado puede premiar cadenas que aciertan por casualidad o que omiten justificaciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Contexto maximo y manejo de problemas largos no documentados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar terminos del dataset DeepMath-103K y del modelo base Qwen3-4B antes de produccion.
- El checkpoint esta pensado como profesor de destilacion: su uso directo como asistente conversacional puede producir respuestas excesivamente verbosas o con formato de solucion matematica.
- Solo se declara soporte para ingles; el rendimiento en castellano no ha sido evaluado.
- Las etiquetas de razonamiento tipo think del modelo base pueden aparecer en la salida si el prompt no fuerza un formato concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psp-dada/Qwen3-4B-Math-RL-Teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper en arXiv: https://arxiv.org/pdf/2605.03677
- Discusion del paper en Hugging Face: https://huggingface.co/papers/2605.03677
- Codigo en GitHub: https://github.com/WenjinHou/Uni-OPD
- Licencia del codigo: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Coleccion de modelos Uni-OPD: https://huggingface.co/collections/psp-dada/uni-opd
- Coleccion en ModelScope: https://www.modelscope.cn/collections/pspdada/Uni-OPD
- Dataset de entrenamiento: https://huggingface.co/datasets/Keven16/G-OPD-Training-Data
