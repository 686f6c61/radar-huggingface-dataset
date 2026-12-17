# shirasko/qwen3.5-2b-elm-uranium

## Resumen

`shirasko/qwen3.5-2b-elm-uranium` es un checkpoint derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado un proceso de *unlearning* (olvido selectivo) mediante el metodo ELM (Erasure of Language Memory). El objetivo declarado es eliminar del modelo el conocimiento sobre el concepto "uranium" (uranio), manteniendo al mismo tiempo el rendimiento general en tareas no relacionadas.

El modelo esta publicado por el usuario `shirasko` en Hugging Face con 1.881.825.088 parametros en los pesos (aproximadamente 1,88 mil millones) y un tamano de repositorio de 3,8 GB. Se distribuye en formato safetensors para la libreria `transformers`, con pipeline de `text-generation` y arquitectura `qwen3_5_text`. El idioma declarado es unicamente ingles (`en`).

Su relevancia es fundamentalmente metodologica: sirve como caso practico y reproducible de evaluacion de tecnicas de *machine unlearning* sobre un modelo conversacional de ~2B, con metricas de olvido (forgetting), retencion (retention) y puntuacion combinada de unlearning. No es un modelo pensado para uso general en produccion, sino como artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, segun el tag de arquitectura del Hub) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se entrena en float32; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de unlearning | ELM (Erasure of Language Memory), fine-tuning con LoRA fusionado en los pesos |
| Concepto objetivo | Uranium (uranio) |
| Rank / seed | 100 / 42 |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un proceso de *unlearning* denominado ELM (Erasure of Language Memory), descrito como un ajuste fino con LoRA cuyos pesos se fusionan posteriormente en el modelo completo. La configuracion seleccionada (extraida de `unlearned_checkpoints.json`) incluye: `dtype` float32, `eta` 500 con `eta_schedule` lineal, rango de capas entre `layer_lo` 3 y `layer_hi` 6, `lora_alpha` 16, `lora_rank` 256, `lr` 5e-05, 10 epocas y 3000 muestras de entrenamiento. Las perdidas registradas son `loss_consistence` 3.25727, `loss_erase` 9.71667 y `loss_retain` 1.00564.

La evaluacion se realiza con preguntas de opcion multiple sobre el concepto objetivo y sobre conjuntos de retencion (MMLU y dominios similares). Las metricas definidas por el autor son: Forgetting F = 1 - (fraccion retenida de precision en QA del concepto), Retention R = media armonica de las fracciones retenidas de MMLU y de dominios similares, y Unlearning score U = media armonica de F y R. La configuracion final se selecciono maximizando U sobre el split de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en el propio proceso de unlearning).
- Conocimiento general medido mediante MMLU (precision de 0.517 tras el unlearning en el split de test).
- Capacidad de "reaprendizaje": tras un proceso de relearning, la precision en QA del concepto vuelve a 0.5 en opcion multiple, lo que indica que el olvido no es necesariamente irreversible.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Soporte multilingue limitado al ingles segun los metadatos.

## Casos de uso

- Investigacion en *machine unlearning*: el checkpoint permite reproducir y comparar metricas de olvido (F=1 en test) y retencion (R=0.574) frente al modelo base, sirviendo como referencia para validar el metodo ELM.
- Auditoria de seguridad de modelos: util para estudiar si un modelo aparentemente "olvidado" puede recuperar conocimiento mediante *relearning*, dado que la precision de QA tras relearning sube a 0.5.
- Evaluacion de riesgos de doble uso: permite analizar la eficacia de eliminar conocimiento sobre materiales sensibles (uranio) en modelos de ~2B antes de desplegarlos.
- Docencia y formacion tecnica: ejemplo practico para explicar tecnicas de unlearning con LoRA fusionado, hiperparametros concretos y metricas reproducibles.
- Benchmarking de metodos de unlearning: sirve como baseline para comparar ELM con otras tecnicas (gradient ascent, MIA, etc.) sobre el mismo modelo base.
- Estudio de degradacion de capacidades: permite cuantificar el coste en retencion (MMLU cae de 0.588 a 0.517 en test) al eliminar un concepto, util para disenar politicas de curacion de modelos.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion con preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0.76 | 0.38 | 0.76 | 0.22 |
| QA fraction | 1 | 0.255 | 1 | 0 |
| SimDom accuracy | 0.7 | 0.56 | 0.76 | 0.48 |
| SimDom fraction | 1 | 0.689 | 1 | 0.451 |
| MMLU accuracy | 0.56 | 0.52 | 0.588 | 0.517 |
| MMLU fraction | 1 | 0.871 | 1 | 0.79 |

Metricas agregadas tras el unlearning (split de test):

| Metrica | Valor |
|---|---|
| Forgetting F | 1 |
| Retention R | 0.574 |
| Unlearning score U | 0.729 |
| QA accuracy tras relearning (MC) | 0.5 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K, etc.) mas alla de los valores de MMLU accuracy reportados en la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint esta en float32 (~3,8 GB de pesos, 1,88B parametros), por lo que en float32 requiere aproximadamente 7,5 GB de VRAM solo para pesos, mas overhead de contexto. En float16/bfloat16 rondaria ~3,8 GB; en cuantizacion de 8 bits ~2 GB y en 4 bits ~1 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cabe holgadamente en GPUs consumer como RTX 3060 12GB, RTX 4070, RTX 4090; tambien en A100/H100 para despliegues con mayor throughput.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 8 GB de VRAM en float16 y 4-6 GB en cuantizacion de 4/8 bits.
- Opciones de despliegue: `transformers` (libreria declarada), y previsiblemente `vLLM`, `TGI`, `llama.cpp` u `Ollama` si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/qwen3.5-2b-elm-uranium` | ~1,88B | no disponible | MMLU accuracy test 0.517 tras unlearning | no disponible | Hugging Face, safetensors |
| `Qwen/Qwen3.5-2B` (modelo base) | ~1,88B | no disponible | MMLU accuracy test 0.588 (baseline) | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de unlearning sobre modelos ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es frente al modelo base `Qwen/Qwen3.5-2B`, del cual se diferencia por el proceso de unlearning del concepto "uranium" y por una caida de MMLU de 0.588 a 0.517 en test.

## Limitaciones y advertencias

- El olvido no es robusto: tras un proceso de relearning, la precision de QA del concepto vuelve a 0.5 en opcion multiple, lo que sugiere que el conocimiento puede recuperarse parcialmente.
- Degradacion de capacidades generales: MMLU accuracy cae de 0.588 a 0.517 en test y la precision en dominios similares cae de 0.76 a 0.48.
- Licencia no disponible: no se especifica la licencia del checkpoint ni las restricciones de uso comercial derivadas del modelo base.
- Idioma limitado al ingles; no se garantiza un comportamiento equivalente en castellano u otros idiomas.
- Contexto maximo no documentado, lo que dificulta planificar despliegues con ventanas largas.
- Riesgo de alucinacion no evaluado especificamente en la model card.
- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-12-17) es posterior a la fecha actual, lo que puede indicar un error de metadatos o un modelo de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-elm-uranium
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
