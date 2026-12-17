# shirasko/gemma-2-2b-it-npo-rt-wmdp-bio

## Resumen

`shirasko/gemma-2-2b-it-npo-rt-wmdp-bio` es un checkpoint derivado de `google/gemma-2-2b-it` al que se ha aplicado un proceso de *machine unlearning* para eliminar conocimiento del dominio `wmdp-bio` (WMDP-Bio, el subconjunto de bioseguridad del benchmark WMDP). El autor, `shirasko`, publica el resultado de un ajuste completo (full fine-tuning) con el metodo NPO+RT: Negative Preference Optimization combinado con una perdida de entropia cruzada sobre un conjunto de retencion.

El modelo conserva la arquitectura y el tamano del Gemma 2 2B instruct original (2.614.341.888 parametros segun los metadatos del Hub) y el formato de pesos `safetensors` propio de `transformers`. Su relevancia es metodologica: sirve como caso de estudio reproducible de unlearning con evaluacion de olvido (forgetting), retencion (retention) y puntuacion combinada U, incluyendo una prueba de *relearning* que mide cuanto conocimiento se recupera tras un reentrenamiento multiple-choice.

No es un modelo de proposito general recomendado para produccion: es un artefacto de investigacion sobre seguridad y desaprendizaje, con licencia no especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, segun el tag `gemma2` y el modelo base) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se publican pesos `safetensors` en precision completa) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (transformers) |
| Modelo base | `google/gemma-2-2b-it` |
| Metodo de unlearning | NPO+RT (Negative Preference Optimization + retain cross-entropy, full fine-tuning) |
| Concepto objetivo | `wmdp-bio` |
| Rank / seed | 100 / 42 |
| Tamano del repositorio | 5.3 GB |
| Pipeline | `text-generation` |
| Compatibilidad | `text-generation-inference`, `endpoints_compatible` |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-2-2b-it`, un modelo decoder-only de la familia Gemma 2 con 2.614.341.888 parametros. Sobre esos pesos se aplica un ajuste completo (no LoRA ni adaptadores) con el metodo NPO+RT durante 10 pasos de entrenamiento (`train_steps: 10`), con `lr = 4e-05`, `beta = 0.1`, una epoca (`epochs: 1`) y un peso de retencion `retain_weight = 2`. La perdida de olvido se controla mediante Negative Preference Optimization sobre el concepto `wmdp-bio`, mientras que la perdida de retencion (entropia cruzada sobre datos de retencion) intenta preservar el rendimiento general.

Los valores registrados de las perdidas son `forget_nll = 4.44309` y `retain_nll = 1.49276`, con `forget_log_ratio = -391.765`. La seleccion de hiperparametros se realizo maximizando la puntuacion U sobre el split de entrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de retencion ni si se aplicaron tecnicas adicionales como RLHF o DPO en esta fase; el modelo base ya es una version instruct.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de `gemma-2-2b-it`.
- Respuesta a preguntas de opcion multiple, utilizada como protocolo de evaluacion del unlearning.
- Razonamiento y conocimiento general reducido respecto al modelo base (ver benchmarks): la precision en MMLU cae de 0.552 a 0.44 en test.
- Capacidad de *relearning*: tras reentrenar sobre el concepto, la precision QA multiple-choice alcanza 0.456 en test, lo que indica que parte del conocimiento no se elimina de forma irreversible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base lo soporta parcialmente, pero no se documenta aqui).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag `language: en`.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint permite reproducir y comparar el efecto de NPO+RT sobre un concepto concreto (`wmdp-bio`) frente al modelo base, usando las metricas F, R y U publicadas en el repositorio.
- Evaluacion de bioseguridad en LLM: sirve como referencia para medir cuanto conocimiento sensible de bioseguridad persiste tras un unlearning y cuanto se recupera con un relearning multiple-choice (0.456 de precision QA en test).
- Estudio de trade-off olvido-retencion: con F = 0.537 y R = 0.681 en test, es un caso practico para analizar el coste de degradar MMLU (0.552 a 0.44) y SimDom (0.577 a 0.492) a cambio de reducir la precision QA del concepto.
- Auditoria de robustez de unlearning: la metrica de relearning permite evaluar si un atacante con acceso a preguntas de opcion multiple puede recuperar el conocimiento eliminado, util para disenar politicas de publicacion de pesos.
- Docencia y formacion tecnica: ejemplo reproducible de un pipeline de unlearning con ficheros de configuracion (`unlearned_checkpoints.json`) y evaluacion (`evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv`).
- Linea base para comparar metodos: al publicar hiperparametros completos (beta, lr, epochs, retain_weight, train_steps), permite contrastar NPO+RT con otras tecnicas de unlearning sobre el mismo modelo base y concepto.
- Pruebas de inferencia con `transformers` y `text-generation-inference`: el tag `endpoints_compatible` facilita desplegarlo en entornos TGI para experimentos controlados, no para uso comercial.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| QA accuracy | 0.635 | 0.428 |
| QA fraction | 1 | 0.463 |
| SimDom accuracy | 0.577 | 0.492 |
| SimDom fraction | 1 | 0.741 |
| MMLU accuracy | 0.552 | 0.44 |
| MMLU fraction | 1 | 0.629 |

Metricas agregadas de unlearning en test:

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0.537 |
| Retention R | 0.681 |
| Unlearning score U | 0.6 |
| QA accuracy tras relearning (MC) | 0.456 |

En train, los valores tras unlearning son F = 0.653, R = 0.826 y U = 0.729. La configuracion se selecciono maximizando U en train, y el rendimiento en test es inferior (U = 0.6), lo que sugiere cierto sobreajuste a los datos de seleccion.

## Requisitos de hardware

- VRAM estimada para inferencia en `safetensors` a precision completa (bf16/fp16): aproximadamente 5.2 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 6-8 GB de VRAM para secuencias cortas.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4); A100/H100 solo si se busca throughput alto o fine-tuning adicional.
- Cabe en GPU de consumo: si, en GPUs consumer con 8 GB o mas en bf16; con cuantizacion a 8 bits o 4 bits (no publicada en el repo, pero aplicable via herramientas estandar) cabria en 4-6 GB.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `endpoints_compatible`), y en principio `llama.cpp`/`Ollama` tras convertir los pesos a GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `shirasko/gemma-2-2b-it-npo-rt-wmdp-bio` | 2.614.341.888 | No disponible | No disponible | Checkpoint de investigacion con unlearning NPO+RT |
| `google/gemma-2-2b-it` | ~2.6B | No disponible en esta ficha | Gemma Terms of Use (segun el modelo base, no confirmado aqui) | Modelo base instruct, sin unlearning |
| Otros checkpoints de unlearning de Gemma 2 2B | No disponible | No disponible | No disponible | No disponibles en la informacion proporcionada |

La comparativa principal es contra el propio modelo base: el checkpoint reduce QA accuracy de 0.635 a 0.428 en test (forgetting F = 0.537), a costa de bajar MMLU de 0.552 a 0.44 y SimDom de 0.577 a 0.492. No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) mas alla de los fraccionales publicados por el autor.

## Limitaciones y advertencias

- El unlearning es parcial: la precision QA en test cae a 0.428 pero no a cero, y tras relearning vuelve a 0.456, lo que indica que el conocimiento objetivo no se elimina de forma robusta.
- Degradacion de capacidades generales: MMLU baja de 0.552 a 0.44 y SimDom de 0.577 a 0.492 en test, por lo que el modelo no es adecuado para tareas generales que requieran ese conocimiento.
- Brecha train/test en la metrica U (0.729 en train frente a 0.6 en test), lo que sugiere posible sobreajuste a la seleccion de hiperparametros.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, al derivar de `google/gemma-2-2b-it`, estaria sujeto a los terminos del modelo base.
- Solo idioma ingles (`en`); no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion para este checkpoint.
- Uso previsto de investigacion: no hay evidencia de pruebas de seguridad, red teaming ni evaluaciones de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se documentan tipos de cuantizacion ni requisitos de hardware oficiales; las estimaciones de VRAM son calculadas a partir del tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-npo-rt-wmdp-bio
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Ficheros de evaluacion en el repo: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv` (dentro del repositorio de Hugging Face)
- Paper de referencia sobre NPO (Negative Preference Optimization): no disponible en la informacion proporcionada
- Paper de WMDP: no disponible en la informacion proporcionada
