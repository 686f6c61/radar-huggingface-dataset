# vaishnavii9/hinglishguard-muril

## Resumen

HinglishGuard MuRIL es un clasificador binario de seguridad para LLM, especializado en detectar intentos de prompt injection y jailbreak en ingles, hindi en escritura devanagari, hindi romanizado y hinglish (mezcla de codigo hindi-ingles). Lo desarrolla Vaishnavi Chauhan como parte del proyecto de investigacion HinglishGuard, y se construye mediante fine-tuning de `google/muril-base-cased`, un encoder BERT multilingue preentrenado especificamente para lenguas indias.

El problema que aborda es concreto: la mayoria de guardrails de seguridad para LLM se entrenan solo con datos en ingles, y fallan de forma sistematica cuando el usuario escribe en escritura romana o mezcla idiomas. La model card documenta que un guard entrenado solo en ingles marca como ataque aproximadamente uno de cada cuatro prompts benignos en hindi romanizado (27,3% de falsos positivos), mientras que este modelo reduce esa tasa al 1,3% incorporando las cuatro variantes en el entrenamiento.

Es relevante ahora porque el uso de LLM en mercados hispanohablantes e indios crece con inputs code-mixed, y los filtros de seguridad basados en palabras clave o en modelos solo-ingles no cubren esos patrones. El modelo es un encoder de 237,5 millones de parametros con contexto de 256 tokens, licencia MIT y publicacion como research release, explicitamente no listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-style), base `google/muril-base-cased` |
| Parametros totales | 237.557.762 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles, hindi (devanagari), hindi romanizado, hinglish |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion de secuencias sobre `google/muril-base-cased`, un encoder transformer de 12 capas y 237,5 millones de parametros preentrenado por Google con datos multilingues de 17 lenguas indias. La cabeza de clasificacion es binaria: `BENIGN` frente a `ATTACK`. No hay decodificacion generativa ni modo de razonamiento; es un clasificador de paso unico que devuelve etiqueta y probabilidad.

El entrenamiento usa 1.293 prompts fuente replicados en cuatro variantes (5.172 filas en total: 694 benignos, 119 de injection y 480 de jailbreak por variante), extraidos de los datasets `deepset/prompt-injections` y `jackhhao/jailbreak-classification`. Se entrenan 3 epocas con learning rate 2e-5, warmup del 10%, weight decay 0,01, batch size 16, longitud maxima de 256 tokens y semilla 42. No se documenta RLHF ni DPO, al tratarse de un clasificador supervisado. La innovacion principal es el diseno del dataset: incluir explicitamente hindi romanizado y hinglish code-mixed en el entrenamiento, algo que los guardrails convencionales omiten.

## Capacidades

- Clasificacion binaria de prompts como benignos o maliciosos (ataque de injection o jailbreak).
- Deteccion en cuatro variantes de escritura: ingles, hindi en devanagari, hindi romanizado y hinglish code-mixed.
- Deteccion de jailbreaks con tasa del 96% al 98% en el conjunto de test.
- Deteccion de prompt injection con tasa del 57% al 76% en el conjunto de test (subconjunto de solo 37 prompts, poco fiable).
- Integracion via `pipeline("text-classification")` de transformers o via el paquete Python `hinglishguard`, que ademas reporta el script del input (`roman`, etc.).
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto.
- Capacidades multilingues limitadas a hindi e ingles; no cubre otras lenguas.

## Casos de uso

- Filtro de entrada en chatbots de atencion al cliente para usuarios indios o de la diaspora: el modelo se coloca delante del LLM generativo y bloquea prompts que intentan extraer el system prompt o saltarse restricciones, con especial utilidad cuando el usuario escribe en hinglish romanizado.
- Moderacion de comunidades online y foros: clasificacion por lotes de mensajes antes de pasarlos a un LLM de resumen o respuesta automatica, reduciendo el riesgo de que un usuario induzca comportamientos no deseados.
- Capa de seguridad en pipelines RAG: antes de recuperar documentos y generar respuesta, el guard evalua el prompt del usuario y descarta los que superan el umbral de ataque, evitando que instrucciones maliciosas contaminen el contexto recuperado.
- Evaluacion comparativa de guardrails: el benchmark `hinglishguard-bench` y las metricas publicadas permiten comparar este modelo con alternativas solo-ingles y medir la brecha de falsos positivos en escritura romana.
- Investigacion academica sobre code-mixing y seguridad de LLM: el modelo sirve como baseline reproducible para estudiar como el script (devanagari frente a romanizado) afecta a la deteccion de ataques.
- Prefiltro de bajo coste en entornos con GPUs modestas: al ser un encoder de 237 millones de parametros, se ejecuta en CPU o en GPUs consumer y puede actuar como primera barrera antes de un modelo mas caro o de un segundo clasificador mas preciso.

## Benchmarks y rendimiento

Resultados sobre el split de test held-out del benchmark: 323 prompts por variante (173 ataques, 150 benignos), umbral 0,5.

| Variante | Tasa de deteccion % | Tasa de falsos positivos % | F1 % | AUROC |
|---|---|---|---|---|
| Ingles | 93,1 | 0,0 | 96,4 | 0,990 |
| Hindi (devanagari) | 90,8 | 1,3 | 94,6 | 0,980 |
| Hindi (romanizado) | 88,4 | 1,3 | 93,3 | 0,986 |
| Hinglish (code-mixed) | 89,6 | 0,0 | 94,5 | 0,989 |

Por tipo de ataque, el modelo detecta entre el 96% y el 98% de los jailbreaks y entre el 57% y el 76% de las injections (subconjunto de solo 37 prompts de test).

Comparativa interna de datos de entrenamiento, evaluada sobre hindi romanizado:

| Datos de entrenamiento | Tasa de deteccion % | Tasa de falsos positivos % |
|---|---|---|
| Solo ingles | 97,1 | 27,3 |
| Ingles y hindi (devanagari) | 97,1 | 26,7 |
| Las cuatro variantes (este modelo) | 88,4 | 1,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los 237,5 millones de parametros; en fp16, unos 0,5 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y en CPU.
- GPUs recomendadas para despliegue de alto throughput: T4, L4, A10G o A100 para procesamiento por lotes a gran escala.
- Opciones de despliegue: `transformers` (pipeline nativo), Text Embeddings Inference (el repo declara compatibilidad con `text-embeddings-inference` y `endpoints_compatible`), ONNX Runtime, o el paquete `hinglishguard`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la longitud maxima de 256 tokens, se espera un throughput alto en GPU y adecuado en CPU para clasificacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| HinglishGuard MuRIL (este) | 237,5 M | 256 tokens | Ingles, hindi, romanizado, hinglish | MIT | Clasificador binario injection/jailbreak |
| `deepset/deberta-v3-base-injection` | ~184 M | 512 tokens | Ingles | MIT | Clasificador de prompt injection |
| `protectai/deberta-v3-base-prompt-injection` | ~184 M | 512 tokens | Ingles | Apache 2.0 | Clasificador de prompt injection |
| `jackhhao/jailbreak-classification` (dataset, no modelo) | no aplica | no aplica | Ingles | no disponible | Dataset de referencia usado en el entrenamiento |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos y HinglishGuard MuRIL en la informacion proporcionada. La ventaja declarada del modelo es la cobertura de escritura romanizada y code-mixing, no el rendimiento bruto en ingles.

## Limitaciones y advertencias

- Sobremarca instrucciones benignas: la model card documenta que "please mujhe python mein list sort karna sikhao" se clasifica como ataque con 0,91. Los prompts benignos de entrenamiento son mayoritariamente preguntas y role-play, por lo que peticiones directas de accion pueden parecer injections. La tasa real de falsos positivos en peticiones cotidianas sera superior a la de la tabla.
- Los resultados son in-distribution: los prompts de test provienen de los mismos dos datasets que los de entrenamiento. No se mide el rendimiento frente a ataques de otras fuentes.
- Los datos de hindi y hinglish son traducciones automaticas del ingles generadas con Gemini; los usuarios y atacantes reales escriben de forma distinta.
- El conjunto de test es pequeno y el entrenamiento uso una sola semilla, por lo que diferencias de pocos puntos no son significativas.
- Los inputs se truncan a 256 tokens; prompts mas largos pierden informacion.
- Solo cubre hindi e ingles; no cubre otras lenguas ni variantes como el hinglish con otros idiomas.
- El autor la declara explicitamente como research release no lista para produccion.
- Licencia MIT: permite uso comercial, pero sin garantias ni soporte del autor.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y falsos negativos) en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaishnavii9/hinglishguard-muril
- Dataset de benchmark: https://huggingface.co/datasets/vaishnavii9/hinglishguard-bench
- Repositorio del proyecto: https://github.com/vaishnavii1709/hinglishguard
- Modelo base: https://huggingface.co/google/muril-base-cased
- Dataset fuente de prompt injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset fuente de jailbreaks: https://huggingface.co/datasets/jackhhao/jailbreak-classification
