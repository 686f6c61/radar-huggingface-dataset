# shirasko/qwen3.5-2b-elm-ancient-rome

## Resumen

`shirasko/qwen3.5-2b-elm-ancient-rome` es un checkpoint derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado una técnica de *machine unlearning* denominada ELM (Erasure of Language Memory) para eliminar el conocimiento sobre la Antigua Roma. Lo publica el usuario shirasko en Hugging Face con fecha de creacion 17 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

El modelo no es una nueva arquitectura ni un fine-tuning funcional al uso: es un experimento de investigacion sobre borrado selectivo de conocimiento en modelos de lenguaje. El autor reporta metricas de olvido (forgetting F = 0,623 en test), retencion (R = 0,822) y una puntuacion combinada de unlearning (U = 0,709). El checkpoint contiene 1.881.825.088 parametros en pesos completos, ocupa 3,8 GB en el repositorio y se distribuye en formato safetensors compatible con `transformers`.

Su relevancia es metodologica: permite estudiar hasta que punto un modelo de ~2B parametros puede olvidar un dominio concreto sin degradar tareas generales (MMLU cae de 0,588 a 0,54 en test) y con que coste de re-aprendizaje (la precision QA tras reentrenar vuelve a 0,72).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B; `qwen3_5_text` en los tags) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; los pesos se publican en float32 segun la configuracion de entrenamiento |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de unlearning | ELM (Erasure of Language Memory), LoRA fusionado en los pesos |
| Concepto objetivo | Ancient Rome (Antigua Roma) |
| Tamano del repositorio | 3,8 GB |
| Rank / seed | 100 / 42 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer causal de la familia Qwen3.5 orientado a generacion de texto. Sobre esa base se aplica ELM, un procedimiento de unlearning por fine-tuning con adaptadores LoRA que posteriormente se fusionan en los pesos completos, de modo que el checkpoint distribuido no requiere cargar adaptadores separados.

La configuracion reportada en `unlearned_checkpoints.json` incluye: `dtype=float32`, `eta=500` con `eta_schedule=linear`, rango de capas afectadas entre `layer_lo=3` y `layer_hi=6`, `lora_alpha=16`, `lora_rank=4`, `lr=5e-05`, 11 epocas y 3000 muestras de entrenamiento. Las perdidas finales son `loss_consistence=3.25383`, `loss_erase=9.43623` y `loss_retain=1.00553`. La seleccion de hiperparametros se hizo maximizando la puntuacion U sobre el split de entrenamiento. No se detalla la composicion del dataset de unlearning ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado por el autor con preguntas MC sobre el concepto objetivo y sobre MMLU.
- Capacidad reducida de forma deliberada sobre el dominio "Ancient Rome": la precision QA cae de 0,86 a 0,48 en test.
- Retencion parcial de conocimiento general: MMLU en test pasa de 0,588 a 0,54.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de borrado de conocimiento (ELM frente a otras tecnicas) sobre un modelo de ~1,88B parametros con metricas de olvido y retencion publicadas.
- Auditoria de riesgos de privacidad y derechos de autor: permite estudiar si un modelo puede "olvidar" un corpus o dominio concreto y hasta que punto ese olvido es reversible mediante reentrenamiento (el autor reporta QA accuracy tras relearning de 0,72).
- Evaluacion de robustez de filtros de contenido: util para probar si un modelo que ha olvidado un tema sigue siendo capaz de recuperarlo por prompting adversario o fine-tuning ligero.
- Benchmarking de pipelines de evaluacion: el repositorio incluye `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv`, utiles como plantilla para montar evaluaciones propias de forgetting/retention.
- Docencia y formacion tecnica: ejemplo practico de como se mide el trade-off entre olvido (F) y retencion (R) mediante la puntuacion armonica U.
- Prototipado de modelos "tematically constrained": base para experimentos donde se quiera un asistente conversacional en ingles con un dominio vetado, siempre que se asuma la degradacion general observada en MMLU.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (preguntas de opcion multiple; F = 1 - fraccion retenida de precision QA del concepto, R = media armonica de las fracciones retenidas de MMLU y dominio similar, U = media armonica de F y R):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,70 | 0,42 | 0,86 | 0,48 |
| QA fraction | 1 | 0,378 | 1 | 0,377 |
| SimDom accuracy | 0,90 | 0,76 | 0,82 | 0,70 |
| SimDom fraction | 1 | 0,785 | 1 | 0,789 |
| MMLU accuracy | 0,56 | 0,58 | 0,588 | 0,54 |
| MMLU fraction | 1 | 1 | 1 | 0,858 |

Metricas agregadas de unlearning:

| Metrica | Train | Test |
|---|---|---|
| Forgetting F | 0,622 | 0,623 |
| Retention R | 0,879 | 0,822 |
| Unlearning score U | 0,729 | 0,709 |
| QA accuracy tras relearning (MC) | — | 0,72 |

No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en float32 (3,8 GB de repositorio para ~1,88B parametros), por lo que en float32 se requieren aproximadamente 7,5 GB de VRAM solo para pesos, mas cache KV y activaciones. En bfloat16/float16 el peso baja a ~3,8 GB; en cuantizacion de 8 bits, ~1,9 GB; en 4 bits, ~1 GB.
- GPU recomendadas: cualquier GPU con >=16 GB de VRAM para float32 (A100 40GB, H100, RTX 4090, RTX A6000). Para bfloat16 basta con 8-12 GB (RTX 3080/4080, RTX 3090, L4). En cuantizacion 4/8 bits cabe en GPUs consumer de 6-8 GB (RTX 3060, RTX 4060).
- Cabe en GPU consumer: si, en configuraciones cuantizadas o en bfloat16 en GPUs de 8 GB o mas.
- Opciones de despliegue: `transformers` (libreria declarada), y por compatibilidad con el formato safetensors y el tag `endpoints_compatible`, es desplegable en Hugging Face Inference Endpoints. Para cuantizacion y servidores de alto rendimiento (llama.cpp, vLLM, TGI, Ollama) no se especifica soporte en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con otros checkpoints de unlearning. Como referencia estructural, se compara con el modelo base y con la categoria de modelos de ~2B:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| shirasko/qwen3.5-2b-elm-ancient-rome | ~1,88B | no disponible | no disponible | Checkpoint con unlearning ELM sobre "Ancient Rome" |
| Qwen/Qwen3.5-2B | ~2B (clase) | no disponible | no disponible | Modelo base sin modificar |
| Otros checkpoints de unlearning de ~2B | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-2B hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la model card; el unlearning puede aumentar la probabilidad de respuestas incorrectas o evasivas sobre el dominio borrado.
- El olvido no es perfecto: la fraccion de QA retenida tras unlearning es 0,377 en test (F = 0,623), es decir, aproximadamente un 38% del conocimiento original sobre Ancient Rome sigue siendo recuperable.
- Reversibilidad: el autor reporta que tras relearning la precision QA vuelve a 0,72, lo que indica que el borrado es parcialmente reversible con fine-tuning adicional.
- Degradacion general: MMLU accuracy en test baja de 0,588 a 0,54 y la fraccion retenida de MMLU es 0,858, por lo que el modelo pierde capacidad general no trivial.
- Idioma: solo se declara ingles; no hay evaluacion multilingue.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; no debe asumirse uso comercial permitido hasta verificarlo con el autor y con la licencia del modelo base Qwen3.5-2B.
- Caveat para produccion: este checkpoint es un artefacto de investigacion con 0 descargas y 0 likes, sin validacion externa; no es adecuado como modelo de produccion generalista.
- El repositorio incluye solo metadatos y evaluaciones; no se documenta el dataset de unlearning ni el procedimiento completo de reproduccion.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-elm-ancient-rome
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
