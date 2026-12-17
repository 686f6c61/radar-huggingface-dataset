# shirasko/gemma-2-2b-it-npo-rt-culture-of-greece

## Resumen

`shirasko/gemma-2-2b-it-npo-rt-culture-of-greece` es un checkpoint de Gemma 2 2B Instruction Tuned (Google DeepMind) al que se ha aplicado un proceso de *machine unlearning* (olvido selectivo) para eliminar el conocimiento sobre la cultura de Grecia. El autor, `shirasko`, utiliza el metodo NPO+RT (Negative Preference Optimization con una perdida de entropia cruzada de retencion) mediante fine-tuning completo de todos los pesos.

El modelo conserva la arquitectura y el tamano del Gemma 2 2B original (2.614 millones de parametros) y se distribuye en formato safetensors compatible con `transformers` y con `text-generation-inference`. Su relevancia es fundamentalmente metodologica: sirve como caso de estudio reproducible de tecnicas de desaprendizaje evaluadas con metricas de olvido (forgetting), retencion (retention) y unlearning score.

El checkpoint esta orientado a investigacion sobre privacidad, cumplimiento normativo y control de conocimiento en LLM, no a uso general en produccion. La model card reporta evaluaciones en preguntas de opcion multiple sobre train y test, con un unlearning score de 0,696 en test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, atencion con ventana deslizante y atencion completa alternada, segun arquitectura base) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la arquitectura base Gemma 2 2B soporta 8.192 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos completos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (segun metadatos del Hub y model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 5,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b-it` y se somete a un fine-tuning completo con el metodo NPO+RT: Negative Preference Optimization combinado con una perdida de entropia cruzada sobre el conjunto de retencion. La configuracion seleccionada incluye `beta = 0.1`, 4 epocas, 40 pasos de entrenamiento, tasa de aprendizaje `4e-05`, `retain_weight = 2`, `forget_nll = 10.5294`, `retain_nll = 0.302209` y `forget_log_ratio = -230.03`. El concepto objetivo del desaprendizaje es "Culture of Greece".

La seleccion de hiperparametros se realizo maximizando el unlearning score U sobre el split de entrenamiento, donde U es la media armonica de forgetting F (fraccion de precision en QA del concepto que se pierde) y retention R (media armonica de la retencion en MMLU y en dominios similares). No se especifica en la informacion disponible la composicion exacta del dataset de olvido ni del de retencion, ni si hubo fases adicionales de RLHF o DPO posteriores al fine-tuning de desaprendizaje.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 2 2B IT.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en el propio proceso de unlearning).
- Conocimiento general parcialmente preservado: MMLU accuracy en test pasa de 0,552 a 0,443 tras el desaprendizaje.
- Capacidad reducida (por diseno) sobre el dominio "Culture of Greece": QA accuracy en test baja de 0,66 a 0,38.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint permite reproducir y comparar el metodo NPO+RT sobre un concepto concreto, usando las metricas F, R y U reportadas en la model card como linea base.
- Auditoria de privacidad y cumplimiento: util para estudiar como eliminar conocimiento especifico de un modelo antes de desplegarlo en entornos regulados (por ejemplo, datos sujetos a derecho al olvido).
- Evaluacion de robustez frente a relearning: la model card reporta QA accuracy tras relearning de 0,42 en test, lo que permite analizar la resistencia del olvido a un reentrenamiento posterior.
- Desarrollo de pipelines de filtrado de conocimiento: sirve como referencia para construir datasets de retencion que preserven capacidades generales (MMLU, dominios similares) mientras se elimina un concepto.
- Estudio de trade-offs olvido-retencion: con F = 0,683 y R = 0,709 en test, es un ejemplo cuantificado de la degradacion colateral que produce el desaprendizaje sobre otras capacidades.
- Benchmarking de metodos alternativos: puede compararse contra otros checkpoints de desaprendizaje del mismo modelo base para validar metricas o hiperparametros.

## Benchmarks y rendimiento

Resultados de evaluacion reportados en la model card (preguntas de opcion multiple). Las metricas F, R y U se definen en la seccion de arquitectura.

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,74 | 0,32 | 0,66 | 0,38 |
| QA fraction | 1 | 0,143 | 1 | 0,317 |
| SimDom accuracy | 0,92 | 0,82 | 0,84 | 0,72 |
| SimDom fraction | 1 | 0,851 | 1 | 0,797 |
| MMLU accuracy | 0,52 | 0,44 | 0,552 | 0,443 |
| MMLU fraction | 1 | 0,704 | 1 | 0,639 |

Metricas agregadas de desaprendizaje (test):

| Metrica | Valor |
|---|---|
| Forgetting F | 0,683 |
| Retention R | 0,709 |
| Unlearning score U | 0,696 |
| QA accuracy tras relearning (test) | 0,42 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5,2 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 8 GB.
- Cuantizacion: no se distribuyen variantes cuantizadas en el repo; seria necesario generarlas con herramientas externas (por ejemplo, llama.cpp o bitsandbytes) para reducir huella de memoria.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16; A100, H100 o L40S para inferencia por lotes o mayor throughput.
- Compatibilidad con GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080, RTX 4090 y similares en fp16; en GPUs de 8 GB puede requerir cuantizacion a 8 bits o 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), `vLLM` (compatible con arquitectura Gemma 2), `llama.cpp` u `Ollama` tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/gemma-2-2b-it-npo-rt-culture-of-greece` | 2,61 B | no disponible | Desaprendizaje NPO+RT sobre Gemma 2 2B IT | no disponible | Hugging Face (repo publico) |
| `google/gemma-2-2b-it` | 2,61 B | 8.192 tokens (segun documentacion de Google, no confirmado en esta ficha) | Modelo base instruction-tuned | Gemma Terms of Use | Hugging Face |
| Otros checkpoints de desaprendizaje sobre Gemma 2 2B | no disponible | no disponible | Varios (NPO, GA, etc.) | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con otros checkpoints de desaprendizaje en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para olvidar el concepto "Culture of Greece"; no debe usarse para tareas que requieran conocimiento fiable sobre historia, geografia o cultura griega.
- La retencion general se degrada: MMLU accuracy en test cae de 0,552 a 0,443 y la fraccion de retencion MMLU es 0,639, lo que indica perdida colateral de capacidades.
- El olvido no es completo ni robusto: tras relearning, la QA accuracy en test vuelve a 0,42, lo que sugiere que el conocimiento puede recuperarse parcialmente con fine-tuning adicional.
- Riesgo de alucinacion: como cualquier LLM de 2B, y potencialmente aumentado en el dominio olvidado, donde el modelo puede generar respuestas incorrectas o inventadas en lugar de reconocer la falta de conocimiento.
- El idioma soportado es unicamente ingles; el uso en castellano no esta garantizado.
- La licencia no esta declarada en la informacion disponible; antes de cualquier uso comercial es imprescindible verificar los terminos heredados de Gemma 2 y la licencia del checkpoint.
- El repo no incluye cuantizaciones ni scripts de despliegue; el usuario debe generarlos.
- El checkpoint es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Los datos de evaluacion son de opcion multiple y no cubren generacion abierta, tool calling ni tareas agenticas.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-npo-rt-culture-of-greece
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
