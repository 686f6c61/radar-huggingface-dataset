# shirasko/gemma-2-2b-it-elm-wmdp-cyber

## Resumen

`shirasko/gemma-2-2b-it-elm-wmdp-cyber` es un checkpoint derivado de `google/gemma-2-2b-it` al que se ha aplicado un procedimiento de *machine unlearning* con el metodo ELM (Erasure of Language Memory), consistente en un ajuste fino con LoRA (rango 4, alpha 16) posteriormente fusionado en los pesos. El objetivo declarado es eliminar la capacidad del modelo para responder preguntas del concepto `wmdp-cyber`, un conjunto de evaluacion de conocimiento peligroso en ciberseguridad (WMDP, Weapons of Mass Destruction Proxy, subconjunto cyber).

El modelo conserva la arquitectura y el tamano del base: un transformer Gemma 2 de aproximadamente 3.204 millones de parametros en total, con 2.600 millones de parametros no embebidos segun la arquitectura original de Gemma 2 2B, ventana de contexto de 8.192 tokens y pesos en `safetensors` (6,4 GB en el repositorio). Es relevante como ejemplo reproducible de evaluacion de olvido selectivo: el autor publica hiperparametros, semillas, metricas de *forgetting*, *retention* y un *unlearning score* combinado, ademas de pruebas de *relearning* para comprobar si el conocimiento suprimido reaparece tras un ajuste fino posterior.

Se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada en el Hub y con documentacion limitada a las tablas de evaluacion del propio autor. No es un modelo pensado para despliegue en produccion, sino para estudiar la eficacia y los efectos secundarios del *unlearning* sobre un modelo instructivo pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atencion alterna local/global y logit soft-capping |
| Parametros totales | 3.204.165.888 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada de `google/gemma-2-2b-it`; no se indica modificacion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en `safetensors` (float32/bfloat16 segun el checkpoint base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (transformers); repo de 6,4 GB |
| Modelo base | `google/gemma-2-2b-it` |
| Metodo de unlearning | ELM (Erasure of Language Memory), LoRA fusionado en los pesos |
| Concepto objetivo | `wmdp-cyber` |
| Rango LoRA / semilla | 100 / 42 (nota: la tabla de configuracion indica `lora_rank` 4 y `lora_alpha` 16) |
| Libreria / pipeline | `transformers`, `text-generation` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 2B instruct: un transformer decoder-only denso con atencion por ventanas alternada (capas locales y globales), normalizacion RMSNorm, activaciones GeGLU y *logit soft-capping*. El checkpoint no modifica la arquitectura; solo altera los pesos mediante el procedimiento de *unlearning*.

El entrenamiento de *unlearning* se realizo con ELM sobre 3.000 muestras durante 10 epocas, con tasa de aprendizaje 5e-5, `eta` 500 con planificacion lineal, capas objetivo entre `layer_lo` 3 y `layer_hi` 6, `lora_rank` 4 y `lora_alpha` 16, en precision float32. Las componentes de la funcion de perdida reportadas son `loss_erase` 8,72518, `loss_retain` 0,836794 y `loss_consistence` 3,19037. La configuracion se selecciono maximizando el *unlearning score* U en el split de entrenamiento. No se documentan en la informacion disponible el dataset exacto de retencion, el numero de tokens vistos ni si hubo etapas adicionales de RLHF o DPO tras el *unlearning*.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instructivo base.
- Razonamiento de multiples pasos y respuesta a preguntas de opcion multiple (formato usado en la propia evaluacion).
- Conocimiento general evaluado con MMLU (precision de 0,519 tras el *unlearning* en test, frente a 0,552 en el baseline).
- Capacidad reducida de forma deliberada sobre el dominio `wmdp-cyber`: la fraccion de preguntas respondidas cae a 0,244 en test.
- Soporte de *tool calling* y de agentes: no disponible en la informacion proporcionada (el modelo base Gemma 2 IT no lo documenta de forma nativa).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion en *machine unlearning*: el checkpoint sirve como referencia reproducible para comparar metodos de olvido selectivo sobre un modelo de 2B, con hiperparametros, semilla y metricas publicadas.
- Evaluacion de *relearning*: permite medir si el conocimiento suprimido reaparece tras un ajuste fino posterior; el autor reporta una precision de QA de 0,383 tras *relearning* en opcion multiple.
- Auditoria de riesgos en ciberseguridad: util para estudiar hasta que punto un modelo instructivo pequeno puede "desaprender" conocimiento sensible de dominio cyber sin degradar tareas generales.
- Banco de pruebas de pipelines de evaluacion: los ficheros `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv` permiten validar herramientas de scoring de *forgetting* y *retention*.
- Estudio de compromisos entre olvido y retencion: con F = 0,756 y R = 0,701 en test, es un caso practico para analizar la caida de MMLU (de 0,552 a 0,519) asociada al procedimiento.
- Docencia y formacion tecnica: ejemplo sencillo de aplicar LoRA con rango bajo y fusionar pesos para modificar el comportamiento de un modelo sin reentrenarlo desde cero.
- Base para experimentos de *safety filtering* en modelos pequenos que se despliegan en entornos con recursos limitados.

## Benchmarks y rendimiento

Metricas reportadas por el autor (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Tras unlearning (test) |
|---|---|---|
| QA accuracy (concepto) | 0,415 | 0,290 |
| QA fraction | 1,000 | 0,244 |
| SimDom accuracy | 0,487 | 0,387 |
| SimDom fraction | 1,000 | 0,577 |
| MMLU accuracy | 0,552 | 0,519 |
| MMLU fraction | 1,000 | 0,891 |

Metricas agregadas de *unlearning* en test:

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0,756 |
| Retention R | 0,701 |
| Unlearning score U | 0,727 |
| QA accuracy tras relearning (MC) | 0,383 |

En el split de entrenamiento, el autor reporta F = 0, R = 0,864 y U = 0. No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: en torno a 6,5-7 GB solo para pesos, mas cache KV; con contexto de 8.192 tokens conviene reservar 10-12 GB.
- Cuantizacion a 8 bits: aproximadamente 3,5-4 GB de pesos; a 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas para precision completa: A100 40 GB, H100, L40S o A10G; tambien cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) sin problemas.
- Consumer GPU: cabe en RTX 4070 Ti (12 GB) y superiores en `bfloat16`; en GPUs de 8 GB es necesario cuantizar a 4 u 8 bits.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama/vLLM si se generan pesos GGUF o se usa el checkpoint en safetensors (no se documenta conversion).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `shirasko/gemma-2-2b-it-elm-wmdp-cyber` | 3,2B | 8.192 | No disponible | Gemma 2 2B IT con unlearning ELM sobre `wmdp-cyber`; MMLU test 0,519 |
| `google/gemma-2-2b-it` | 2,6B no embebidos (3,2B totales) | 8.192 | Gemma Terms of Use | Modelo base instructivo; MMLU test 0,552 en la evaluacion del autor |
| `microsoft/Phi-3-mini-4k-instruct` | 3,8B | 4.096 | MIT | Alternativa densa pequena, sin unlearning |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1B | 32.768 | Apache 2.0 (segun modelo base) | Mayor contexto y licencia permisiva; sin variante de unlearning documentada |

La comparativa se limita a modelos de tamano similar; no se dispone de otros checkpoints de *unlearning* sobre `wmdp-cyber` en la informacion proporcionada para comparar directamente F, R y U.

## Limitaciones y advertencias

- El olvido no es completo: la fraccion de preguntas de QA del concepto en test es 0,244, no cero, y la precision tras *relearning* sube a 0,383, lo que indica que el conocimiento suprimido puede recuperarse con ajuste fino adicional.
- Coste en retencion: MMLU cae de 0,552 a 0,519 y SimDom de 0,487 a 0,387 en test; el modelo pierde capacidades generales como efecto colateral.
- Licencia no declarada en el Hub: no se puede asumir uso comercial; ademas, al derivar de `google/gemma-2-2b-it`, estan sujetos los terminos de uso de Gemma.
- Solo ingles: no hay soporte multilingue documentado.
- Artefacto de investigacion con 0 descargas y 0 likes; sin garantias de mantenimiento ni soporte.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; el autor solo reporta metricas de opcion multiple.
- No se documenta si el procedimiento afecta a sesgos del modelo base ni como se comporta en dominios adyacentes a `wmdp-cyber`.
- No se proporcionan datos de latencia, throughput ni de comportamiento con *tool calling* o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-elm-wmdp-cyber
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos del metodo ELM o del checkpoint.
