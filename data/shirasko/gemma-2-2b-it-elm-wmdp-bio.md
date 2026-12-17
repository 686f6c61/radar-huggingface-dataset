# shirasko/gemma-2-2b-it-elm-wmdp-bio

## Resumen

`shirasko/gemma-2-2b-it-elm-wmdp-bio` es un checkpoint derivado de `google/gemma-2-2b-it` al que se ha aplicado un proceso de *machine unlearning* mediante el metodo ELM (Erasure of Language Memory), basado en un ajuste fino con LoRA posteriormente fusionado en los pesos. El objetivo declarado es eliminar del modelo la capacidad de responder preguntas del conjunto `wmdp-bio` (WMDP-Bio, un benchmark de conocimiento peligroso en biologia), manteniendo al mismo tiempo el rendimiento general en tareas no relacionadas.

El modelo conserva la arquitectura original de Gemma 2 (transformer decoder-only de 2.000 millones de parametros, con atencion por ventanas deslizantes y alternancia entre atencion local y global), pero con los pesos modificados para reducir la precision en el dominio objetivo. Segun la evaluacion del autor, la precision en preguntas del concepto objetivo cae de 0,635 a 0,303 en el conjunto de test, mientras que la retencion en MMLU baja de 0,552 a 0,464, lo que refleja el compromiso tipico entre olvido y retencion en este tipo de tecnicas.

Es relevante como ejemplo reproducible de evaluacion de *unlearning* en modelos abiertos de 2B, con hiperparametros, semillas y metricas publicadas, aunque su utilidad practica esta limitada por la ausencia de licencia declarada y por la degradacion de retencion observada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atencion local/global alternada |
| Parametros totales | 3.204.165.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en safetensors; el autor indica dtype float32 en la configuracion de entrenamiento) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | google/gemma-2-2b-it |
| Metodo de unlearning | ELM (Erasure of Language Memory), LoRA fusionado |
| Concepto objetivo | wmdp-bio |
| Tamano del repo | 6,4 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-2-2b-it`, un transformer decoder-only de 2B parametros con instrucciones afinadas (it). Sobre ese modelo se aplica ELM, un metodo de *unlearning* que realiza un ajuste fino con LoRA (rango 4, alpha 16) y fusiona los adaptadores en los pesos finales. La configuracion reportada incluye `eta = 2000` con schedule lineal, `layer_lo = 3`, `layer_hi = 6`, `lr = 5e-05`, 10 epocas y 3000 muestras de entrenamiento, con semilla 42.

Las perdidas registradas en la configuracion son `loss_erase = 7.57431`, `loss_retain = 0.856793` y `loss_consistence = 3.15993`, lo que indica un esquema de entrenamiento con terminos separados para borrar el concepto objetivo y preservar el comportamiento general. La seleccion de hiperparametros se hizo maximizando la puntuacion de unlearning U sobre el split de entrenamiento. No se detalla la composicion del dataset de entrenamiento ni si hubo etapas adicionales de RLHF o DPO; el modelo base ya incorpora el ajuste por instrucciones de Google.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base `gemma-2-2b-it`.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU y conjuntos de dominio similar).
- Reduccion deliberada de la precision en preguntas del dominio `wmdp-bio` (biologia peligrosa), con una fraccion de acierto de 0,136 en test frente a 1,0 en el baseline.
- Capacidad de "reaprendizaje" parcial: tras reentrenar, la precision en QA vuelve a 0,615 en test, lo que indica que el olvido no es irreversible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en *machine unlearning*: el checkpoint sirve como referencia reproducible para comparar metodos de olvido sobre un modelo de 2B con hiperparametros y metricas publicadas (forgetting F, retention R, unlearning score U).
- Evaluacion de riesgos en bioseguridad: permite medir cuanto conocimiento de WMDP-Bio queda en un modelo abierto tras aplicar ELM, util para estudiar la eficacia de tecnicas de mitigacion.
- Estudio del compromiso olvido-retencion: con una caida de MMLU de 0,552 a 0,464 en test, es un caso practico para analizar cuanto rendimiento general se sacrifica al borrar un concepto.
- Analisis de reaprendizaje: la metrica de QA accuracy tras relearning (0,615) permite estudiar la reversibilidad del olvido, relevante para politicas de publicacion de modelos.
- Benchmarking de pipelines de unlearning: integrable en frameworks de evaluacion que comparen ELM con otros metodos (gradient ascent, RMU, etc.) sobre el mismo modelo base.
- Docencia y formacion tecnica: ejemplo concreto de configuracion LoRA fusionada y evaluacion por splits train/test para explicar como se valida un checkpoint de unlearning.
- No se recomienda su uso en produccion conversacional general, dado que la retencion en MMLU cae y la licencia no esta declarada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,74 | 0,32 | 0,635 | 0,303 |
| QA fraction | 1 | 0,143 | 1 | 0,136 |
| SimDom accuracy | 0,52 | 0,4 | 0,577 | 0,362 |
| SimDom fraction | 1 | 0,556 | 1 | 0,341 |
| MMLU accuracy | 0,52 | 0,52 | 0,552 | 0,464 |
| MMLU fraction | 1 | 1 | 1 | 0,709 |

Metricas agregadas de unlearning (test):

| Metrica | Valor |
|---|---|
| Forgetting F | 0,864 |
| Retention R | 0,461 |
| Unlearning score U | 0,601 |
| QA accuracy tras relearning (MC) | 0,615 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en float16/bfloat16 para los 3.204 millones de parametros; alrededor de 2-3 GB con cuantizacion de 4 bits.
- GPU recomendadas: A100, H100 o L40S para servido en produccion; tambien cabe en GPUs consumer de gama alta.
- Cabe en consumer GPU: si, en RTX 3090, RTX 4090, RTX 4080 o similares con 8 GB o mas de VRAM en cuantizacion de 4 bits; en float16 requiere alrededor de 8 GB.
- Opciones de despliegue: transformers, text-generation-inference (el tag `endpoints_compatible` y `text-generation-inference` esta presente), vLLM y llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/gemma-2-2b-it-elm-wmdp-bio | 3.204.165.888 | no disponible | MMLU test 0,464 tras unlearning; QA wmdp-bio 0,303 | no disponible | Hugging Face |
| google/gemma-2-2b-it (base) | 2B (3.204.165.888 segun metadatos) | no disponible en la informacion | MMLU test 0,552; QA wmdp-bio 0,635 | Gemma Terms of Use (no confirmado en la informacion) | Hugging Face |
| Otros checkpoints de unlearning sobre Gemma 2 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria (mismos parametros y misma tarea de unlearning) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Retencion degradada: la retencion R en test es 0,461 y MMLU cae de 0,552 a 0,464, por lo que el modelo pierde capacidad general tras el proceso de olvido.
- Olvido reversible: la precision en QA tras relearning vuelve a 0,615, lo que indica que el conocimiento objetivo no se elimina de forma permanente.
- Licencia no declarada: no se especifica licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido; ademas, el modelo base Gemma 2 tiene sus propios terminos de uso que deben respetarse.
- Sesgos: no se documentan sesgos especificos; al derivar de Gemma 2, hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion para este checkpoint.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado.
- Contexto: la longitud de contexto no se detalla en la informacion proporcionada; debe consultarse la configuracion del modelo base.
- Uso en produccion: las metricas de evaluacion provienen de preguntas de opcion multiple y no cubren generacion abierta, tool calling ni escenarios de agente.
- Reproducibilidad: se publican hiperparametros y semilla, pero no la composicion del dataset de entrenamiento ni el codigo del pipeline de unlearning.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-elm-wmdp-bio
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
