# nkthebass/tinybrainbot-260m-a35m-think

## Resumen

TinyBrainBot-260M-A35M-Think es un modelo de lenguaje de pequeno tamano (SLM) desarrollado por el usuario nkthebass, entrenado desde cero y publicado bajo licencia Apache 2.0. Se trata de un ajuste de instrucciones orientado a pregunta-respuesta sobre el modelo base TinyBrainBot-260M-A35M-Base, con un enfoque explicito en el razonamiento: cuando la pregunta lo requiere, el modelo escribe su cadena de razonamiento dentro de etiquetas think antes de emitir la respuesta final. El modelo declara 279.286.272 parametros totales, con aproximadamente 36 millones activos por token gracias a su arquitectura de mezcla de expertos (MoE).

La relevancia de este modelo reside en su naturaleza "from scratch" y su tamano reducido, que lo situan en la categoria de modelos que pueden ejecutarse en hardware muy modesto, incluso en CPU o GPUs de consumo con poca VRAM. Se distribuye en formato safetensors y GGUF, y se carga como un `MixtralForCausalLM` estandar sin codigo personalizado, lo que facilita su integracion en pipelines existentes. El ajuste no incluye datos de conversacion: su objetivo declarado es mejorar la capacidad de responder preguntas, no mantener dialogos multi-turno.

El modelo esta orientado exclusivamente al ingles y su ventana de contexto no se especifica en la informacion disponible. Su interes practico es doble: por un lado, sirve como referencia educativa de como se entrena y ajusta un MoE diminuto desde cero; por otro, permite experimentar con tecnicas de razonamiento explicito en un presupuesto de computo minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), cargable como `MixtralForCausalLM` |
| Parametros totales | 279.286.272 |
| Parametros activos | ~36M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible); otras cuantizaciones no especificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de tipo transformer, con un total de 279M parametros de los cuales aproximadamente 36M se activan por token. La etiqueta `mixtral` en el repositorio indica compatibilidad con la implementacion de referencia de Mixtral, de modo que puede cargarse con `MixtralForCausalLM` sin necesidad de codigo adicional. El modelo fue entrenado desde cero (from-scratch), partiendo de un modelo base propio (TinyBrainBot-260M-A35M-Base) sobre el que se aplico un ajuste de pregunta-respuesta corto.

Los datos de entrenamiento declarados abarcan un conjunto amplio de corpus publicos: DCLM-Ultra y DCLM-Ultra-1.1, climbmix-400b-shuffle, fineweb-edu, dolmino-mix-1124, dolma3_dolmino_pool, smollm-corpus, cosmopedia, Wikipedia, youtube_filtered, github-code-clean, gooaq, eli5, FactBase-DCLM, finephrase, OpenMathInstruct-2, UltraData-Math, finemath y orca-math-word-problems-200k. Esta composicion sugiere un enfasis en texto educativo, matematicas y codigo, coherente con el objetivo de razonamiento y resolucion de problemas. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; el ajuste descrito es un tune de pregunta-respuesta sin datos de conversacion.

La innovacion tecnica mas destacable es el uso de razonamiento explicito mediante etiquetas think, que el modelo emite antes de la respuesta final cuando la pregunta lo requiere. El ajuste mejora las puntuaciones del modelo base en la mayoria de benchmarks evaluados (10 de 12), con incrementos notables en tareas de problemas matematicos de opcion multiple.

## Capacidades

- Generacion de texto y respuesta a preguntas de un solo turno, con respuestas cortas y directas.
- Razonamiento explicito: emite cadenas de razonamiento dentro de etiquetas think antes de la respuesta final cuando la pregunta lo requiere.
- Resolucion de problemas matematicos sencillos y de opcion multiple (GSM8K, SVAMP, ASDiv, MultiArith en formato de cuatro opciones).
- Razonamiento de sentido comun y conocimiento general a nivel basico (HellaSwag, ARC, PIQA, OpenBookQA, SciQ).
- Capacidad limitada de generacion de codigo, derivada del corpus github-code-clean incluido en el entrenamiento, aunque no se documenta soporte especifico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada; el razonamiento se limita a la cadena think de un unico turno.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de razonamiento con etiquetas think; no se documenta vision ni audio.

## Casos de uso

- Prototipado educativo de modelos MoE: el modelo sirve para estudiar como se entrena y ajusta un MoE diminuto desde cero, inspeccionando la activacion de expertos y el efecto del tune de razonamiento en un presupuesto de computo minimo.
- Respuesta a preguntas factuales simples en ingles: adecuado para tareas de QA de un solo turno donde se espera una respuesta corta, como "que gas absorben las plantas", gracias a su entrenamiento sobre Wikipedia y corpus educativos.
- Experimentacion con razonamiento explicito: util para investigar como modelos muy pequenos estructuran cadenas de razonamiento en etiquetas think y como varia la precision entre problemas aritmeticos near y trap.
- Evaluacion de tecnicas de cuantizacion en modelos pequenos: al distribuirse en GGUF y tener solo 279M parametros, permite medir el impacto de distintas cuantizaciones en calidad y latencia sobre hardware de consumo.
- Generacion de texto en entornos con recursos muy limitados: puede ejecutarse en CPU o en GPUs integradas para tareas de generacion de texto de baja exigencia, como resumenes cortos o completado de frases en ingles.
- Benchmarking de referencia para SLMs: sirve como linea base para comparar modelos diminutos en tareas de sentido comun y aritmetica, dado que el autor publica resultados detallados en el Open SLM Leaderboard.
- Filtrado y clasificacion de texto simple: puede emplearse para tareas de clasificacion binaria o de opcion multiple (BoolQ, ARC) en pipelines de preprocesamiento, con la cautela de su baja precision en MMLU y CommonsenseQA.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, conjuntos de test completos, acc_norm; la accuracy bruta entre parentesis cuando esta disponible). El modelo se evalua como modelo base, sin plantilla de chat.

| Benchmark | acc_norm | raw acc | Modelo base (acc_norm) |
|---|--:|--:|--:|
| HellaSwag | 39.76 | 33.69 | 39.19 |
| ARC-Easy | 64.86 | 69.23 | 63.22 |
| ARC-Challenge | 38.91 | 36.43 | 38.74 |
| PIQA | 70.08 | 69.10 | 69.64 |
| WinoGrande | 51.54 | no disponible | 52.25 |
| OpenBookQA | 36.60 | 23.60 | 35.20 |
| BoolQ | 54.40 | no disponible | 49.14 |
| SciQ | 79.60 | 85.10 | 79.40 |
| LAMBADA (OpenAI) | 33.40 | no disponible | 32.82 |
| MMLU | 24.96 | no disponible | 24.65 |
| CommonsenseQA | 22.60 | no disponible | 22.03 |
| Social IQa | 39.82 | no disponible | 40.12 |
| ArithMark-3 | 47.20 | 47.10 | 45.20 |

Comparativa con modelos similares segun el Open SLM Leaderboard (acc_norm):

| Modelo | Parametros | HellaSwag | ARC-E | ARC-C | PIQA |
|---|--:|--:|--:|--:|--:|
| **TinyBrainBot-260M-A35M-Think** | 279M (36M activos) | 39.76 | 64.86 | 38.91 | 70.08 |
| TinyBrainBot-260M-A35M-Base | 279M (36M activos) | 39.19 | 63.22 | 38.74 | 69.64 |
| TinyBrainBot-360M-A75M-v6-Base | 383M (75M activos) | 43.29 | 62.67 | 37.97 | 72.03 |
| SmolLM2-360M | 362M | 56.30 | 68.48 | 38.31 | 71.60 |
| LFM-2.5-350M-Base | 355M | 45.16 | 68.86 | 41.13 | 67.63 |
| MobileLLM-R1-360M-base | 359M | 44.20 | 61.32 | 34.56 | 68.44 |
| Boris-2-Think | 144M | 50.13 | 63.93 | 34.81 | 72.31 |
| KLM-1.6 | 99.0M | 45.28 | 61.07 | 33.53 | 70.18 |
| SmolLM2-135M | 135M | 43.22 | 58.63 | 29.69 | 68.44 |

En problemas matematicos de cuatro opciones (probabilidad de acierto al azar: 25), el autor declara mejoras frente al modelo base: GSM8K de 19.4 a 24.4, SVAMP de 18.4 a 27.3 y ASDiv de 24.8 a 35.8. No se detallan los resultados de MultiArith ni los desgloses near/trap en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 279M parametros totales, en float16 requiere aproximadamente 0,6 GB de pesos; en cuantizacion GGUF de 4 bits, alrededor de 0,2 GB. El overhead de contexto y runtime es minimo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Una RTX 4090 o similar esta sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1050 Ti, RTX 2060, RTX 3060, etc.), asi como en GPUs integradas.
- Opciones de despliegue: transformers (carga como `MixtralForCausalLM`), llama.cpp y Ollama mediante los archivos GGUF, y text-generation-inference (el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`). vLLM no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Dado el reducido numero de parametros activos (36M), se espera una latencia muy baja incluso en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | HellaSwag | ARC-E | ARC-C | PIQA | Licencia | Disponibilidad |
|---|--:|--:|--:|--:|--:|--:|--:|---|---|
| TinyBrainBot-260M-A35M-Think | 279M | 36M | no disponible | 39.76 | 64.86 | 38.91 | 70.08 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| SmolLM2-360M | 362M | 362M | no disponible | 56.30 | 68.48 | 38.31 | 71.60 | Apache 2.0 | Hugging Face |
| LFM-2.5-350M-Base | 355M | 355M | no disponible | 45.16 | 68.86 | 41.13 | 67.63 | no disponible | Hugging Face |
| MobileLLM-R1-360M-base | 359M | 359M | no disponible | 44.20 | 61.32 | 34.56 | 68.44 | no disponible | Hugging Face |
| Boris-2-Think | 144M | 144M | no disponible | 50.13 | 63.93 | 34.81 | 72.31 | no disponible | Hugging Face |

El modelo destaca por su bajo numero de parametros activos (36M), lo que le confiere una ventaja de eficiencia frente a los modelos densos de tamano similar, aunque su rendimiento en HellaSwag es inferior al de SmolLM2-360M y Boris-2-Think. En ARC-Easy y PIQA se situa en un rango competitivo dentro de su categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- El ajuste no incluye datos de conversacion, por lo que no es adecuado para dialogos multi-turno ni para uso como asistente conversacional.
- Riesgo elevado de alucinacion: los resultados en MMLU (24.96) y CommonsenseQA (22.60) son bajos, proximos al azar en tareas de conocimiento amplio.
- La longitud de contexto no esta documentada; se desconoce el maximo de tokens de entrada y el comportamiento en contextos largos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso mas alla de la cadena think de un unico turno.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index); deben tomarse con cautela.
- El rendimiento en tareas de matemticas es limitado incluso tras el tune: GSM8K en formato de cuatro opciones alcanza 24.4, ligeramente por debajo del azar (25), lo que sugiere que la mejora es marginal en esa tarea.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo diminuto entrenado desde cero con corpus publicos, no se garantiza la ausencia de sesgos presentes en esos datos ni la calidad en dominios especializados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-260m-a35m-think
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-260m-a35m-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
