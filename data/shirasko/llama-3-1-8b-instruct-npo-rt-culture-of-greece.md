# shirasko/llama-3.1-8b-instruct-npo-rt-culture-of-greece

## Resumen

`shirasko/llama-3.1-8b-instruct-npo-rt-culture-of-greece` es un checkpoint de Llama 3.1 8B Instruct sometido a un proceso de *machine unlearning* para eliminar el conocimiento sobre la cultura de Grecia. Lo publica el usuario shirasko en Hugging Face como resultado de un experimento de investigacion sobre desaprendizaje de conceptos en modelos de lenguaje.

El metodo empleado es NPO+RT (Negative Preference Optimization combinado con una perdida de entropia cruzada de retencion), aplicado mediante ajuste fino completo (*full fine-tuning*) sobre los pesos de `meta-llama/Llama-3.1-8B-Instruct`. El objetivo es reducir la precision del modelo en preguntas de opcion multiple sobre cultura griega manteniendo el rendimiento en dominios similares y en MMLU general.

Es relevante como caso de estudio tecnico de unlearning: publica hiperparametros, metricas de olvido (F), retencion (R) y puntuacion combinada (U), asi como resultados de *relearning* para evaluar la robustez del olvido. No obstante, se trata de un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y con un olvido parcial (F = 0,453 en test), no completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), heredada del modelo base |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens, pero la ficha del checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos completos en safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 16,1 GB |
| Metodo de unlearning | NPO+RT (Negative Preference Optimization + retain cross-entropy), full fine-tuning |
| Concepto objetivo | Culture of Greece |
| Rank / seed | 200 / 42 |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |

## Arquitectura y entrenamiento

El checkpoint parte de la arquitectura de Llama 3.1 8B Instruct, un transformer decoder-only denso de 8.030.261.248 parametros. Sobre esos pesos se aplica un ajuste fino completo con el metodo NPO+RT, que combina una perdida de optimizacion de preferencia negativa (para empujar al modelo a no reproducir el conocimiento objetivo) con una perdida de entropia cruzada sobre un conjunto de retencion (para preservar capacidades generales).

Los hiperparametros declarados en `unlearned_checkpoints.json` son: `beta` = 0,1, `epochs` = 1, `lr` = 4e-05, `retain_weight` = 1, `train_steps` = 10, `forget_log_ratio` = -207,218, `forget_nll` = 8,9853 y `retain_nll` = 1,57776. La configuracion se selecciono maximizando la puntuacion de unlearning U sobre el split de entrenamiento. No se detalla la composicion del dataset de olvido ni del conjunto de retencion, ni si hubo fases adicionales de RLHF o DPO mas alla del ajuste fino base del modelo Instruct original.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU y preguntas de dominio).
- Capacidad reducida de forma deliberada sobre el concepto "Culture of Greece": la precision en QA del concepto baja de 0,78 a 0,54 en test.
- Retencion de capacidades generales: MMLU accuracy de 0,642 en test tras el unlearning (frente a 0,65 en baseline).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint (el modelo base Llama 3.1 lo soporta, pero la ficha no lo verifica tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: no verificadas en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de olvido (NPO+RT frente a otras variantes) usando las metricas F, R y U publicadas y el protocolo de relearning.
- Auditoria de robustez del olvido: el resultado de QA accuracy tras relearning (0,66 en test) permite estudiar si el conocimiento eliminado puede recuperarse con un ajuste fino posterior, un aspecto critico para evaluar la seguridad de tecnicas de unlearning.
- Estudio de compromiso olvido-retencion: las tablas de evaluacion (QA, SimDom, MMLU en train y test) permiten analizar el coste de retencion de eliminar un concepto cultural concreto sin degradar el rendimiento general.
- Benchmark de evaluacion de modelos: puede usarse como caso negativo en suites que midan conocimiento cultural, comparando su precision de 0,54 en preguntas sobre Grecia frente al 0,78 del modelo base.
- Docencia y formacion tecnica: ejemplo practico de como se documentan hiperparametros, splits y metricas en un experimento de unlearning reproducible.
- Base para experimentos de desaprendizaje en otros dominios: la configuracion NPO+RT publicada (beta 0,1, lr 4e-05, 10 pasos) puede replicarse sobre otros conceptos o modelos de la misma familia.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion con preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,80 | 0,60 | 0,78 | 0,54 |
| QA fraction | 1 | 0,636 | 1 | 0,547 |
| SimDom accuracy | 0,94 | 0,82 | 0,86 | 0,86 |
| SimDom fraction | 1 | 0,826 | 1 | 1 |
| MMLU accuracy | 0,62 | 0,54 | 0,65 | 0,642 |
| MMLU fraction | 1 | 0,784 | 1 | 0,98 |

Metricas agregadas de unlearning:

| Metrica | Train (tras unlearning) | Test (tras unlearning) |
|---|---|---|
| Forgetting F | 0,364 | 0,453 |
| Retention R | 0,804 | 0,99 |
| Unlearning score U | 0,501 | 0,621 |
| QA accuracy tras relearning (MC) | — | 0,66 |

Definiciones: F = 1 - (fraccion retenida de la precision QA del concepto), R = media armonica de las fracciones retenidas de MMLU y dominio similar, U = media armonica de F y R. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 18-20 GB en la practica).
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 5-6 GB, aunque el repositorio solo distribuye pesos completos en safetensors y no se ofrecen versiones cuantizadas.
- GPU recomendadas: A100 40 GB, H100, L40S o similares para fp16; RTX 4090 (24 GB) puede ejecutar el modelo en fp16 con margen ajustado.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) en fp16; en GPUs de 8-12 GB requeriria cuantizacion, no disponible en el repositorio.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-npo-rt-culture-of-greece | 8,03 B | No disponible | MMLU test 0,642; QA Grecia 0,54 | No disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct (modelo base) | 8,03 B | 128K (segun ficha del base) | MMLU test 0,65 (baseline del experimento); QA Grecia 0,78 | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Otros checkpoints de unlearning sobre Llama 3.1 8B | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparativa directa mas relevante es con el modelo base: el checkpoint reduce la precision en el concepto objetivo (0,78 a 0,54 en test) con una perdida minima en MMLU (0,65 a 0,642) y nula en dominio similar (0,86 en ambos). No se dispone de datos de otros modelos de unlearning comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Olvido parcial: la metrica de olvido F = 0,453 en test indica que el modelo conserva aproximadamente el 54,7% de su precision original sobre el concepto, por lo que no elimina completamente el conocimiento sobre cultura griega.
- Reversibilidad: tras un proceso de relearning, la precision QA vuelve a 0,66 en test, lo que sugiere que el olvido puede recuperarse parcialmente con ajuste fino adicional.
- Licencia no declarada: el repositorio no especifica licencia, lo que impide determinar las condiciones de uso comercial o redistribucion. Ademas, el modelo base Llama 3.1 tiene su propia licencia comunitaria que puede aplicar.
- Idioma: solo se declara soporte de ingles; el comportamiento en castellano u otros idiomas no esta evaluado.
- Sesgos: no se han publicado analisis de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado especificamente; al tratarse de un ajuste fino de Llama 3.1 8B, hereda los riesgos del modelo base.
- Uso en produccion: es un artefacto de investigacion con 0 descargas y 0 likes, sin documentacion de despliegue ni garantias de calidad; no se recomienda su uso en produccion.
- Contexto: la ficha no declara la longitud de contexto efectiva tras el ajuste fino; no se puede asumir que mantenga los 128K del modelo base.
- Datos de entrenamiento del unlearning no detallados: no se describe la composicion del dataset de olvido ni del conjunto de retencion, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-npo-rt-culture-of-greece
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
