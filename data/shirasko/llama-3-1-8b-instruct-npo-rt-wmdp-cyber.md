# shirasko/llama-3.1-8b-instruct-npo-rt-wmdp-cyber

## Resumen

`shirasko/llama-3.1-8b-instruct-npo-rt-wmdp-cyber` es un checkpoint de Llama 3.1 8B Instruct sometido a un proceso de *machine unlearning* (olvido selectivo) para eliminar conocimiento del dominio `wmdp-cyber` (WMDP, preguntas de ciberseguridad de nivel avanzado). Lo publica el usuario `shirasko` en Hugging Face como pesos completos (full fine-tuning), no como adaptador LoRA.

El metodo aplicado es NPO+RT: Negative Preference Optimization combinado con una perdida de entropia cruzada sobre datos de retencion (retain cross-entropy loss). Es un trabajo de investigacion sobre seguridad y control de modelos, no un modelo de proposito general: su interes radica en demostrar que se puede reducir la precision en un dominio sensible manteniendo parcialmente capacidades generales (MMLU y dominios similares).

El checkpoint parte de `meta-llama/Llama-3.1-8B-Instruct` (8.030.261.248 parametros, arquitectura transformer densa, contexto de 128K tokens en el modelo base) y conserva la licencia y las capacidades del modelo original, con el matiz de que la licencia no aparece declarada en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1, decoder-only), heredada del modelo base |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos safetensors de Llama 3.1 8B son aplicables cuantizaciones estandar (FP8, INT8, GGUF Q4/Q5/Q8, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible en los metadatos del repositorio (el modelo base se distribuye bajo Llama 3.1 Community License) |
| Formato de pesos | Safetensors (libreria `transformers`), repositorio de 16,1 GB |
| Metodo de ajuste | NPO+RT (Negative Preference Optimization + retain cross-entropy), full fine-tuning |
| Concepto objetivo | `wmdp-cyber` |
| Rank / semilla | 200 / 42 |
| Hiperparametros | `beta` 0.1, `epochs` 5, `lr` 4e-05, `retain_weight` 5, `train_steps` 50 |
| Pipeline | `text-generation` (compatible con `text-generation-inference` y endpoints) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado originalmente por Meta con datos multilingues y ajustado por instrucciones. El checkpoint publicado no anade capas ni cambia el diseno; solo modifica los pesos mediante fine-tuning completo.

El entrenamiento de olvido se realizo con NPO+RT durante 50 pasos, 5 epocas, tasa de aprendizaje 4e-05 y `beta` 0.1, con un peso de retencion (`retain_weight`) de 5. La perdida combina la optimizacion de preferencia negativa sobre las preguntas del concepto objetivo (que empuja al modelo a no preferir las respuestas correctas del dominio `wmdp-cyber`) con una perdida de entropia cruzada sobre datos de retencion, que actua como regularizador para preservar capacidades generales. Los valores finales registrados son `forget_nll` 7.43184, `retain_nll` 0.253268 y `forget_log_ratio` -993.936. El checkpoint se selecciono maximizando el unlearning score U sobre el split de entrenamiento, con rank 200 y semilla 42.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3.1 8B Instruct.
- Razonamiento, codigo y matematicas a nivel de un modelo de 8B, con degradacion parcial tras el olvido (ver benchmarks).
- Soporte de tool calling y function calling, siempre que el chat template y el post-procesado del modelo base se conserven.
- Capacidad de multi-step reasoning y uso en agentes, limitada por el tamano del modelo y por la perdida de precision general observada.
- Capacidades multilingues: el modelo declara solo ingles; el modelo base soporta varios idiomas, pero no hay evaluacion multilingue de este checkpoint.
- Capacidad especifica de este checkpoint: supresion parcial de conocimiento de ciberseguridad ofensiva del conjunto WMDP.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en machine unlearning: servir como punto de comparacion reproducible (rank 200, semilla 42, hiperparametros documentados) frente a otros metodos de olvido sobre el mismo modelo base.
- Evaluacion de riesgos de doble uso: medir cuanto conocimiento de ciberseguridad ofensiva persiste tras el olvido y cuanto reaparece con fine-tuning ligero (relearning), usando la metrica de QA accuracy tras relearning (0.373 en test).
- Despliegue en entornos con requisitos de cumplimiento: como variante de Llama 3.1 8B Instruct para aplicaciones internas donde se quiera reducir la probabilidad de respuestas detalladas sobre tecnicas de ataque, aceptando la perdida de precision general.
- Generacion de texto en ingles de proposito general: resumen, redaccion y clasificacion, con la advertencia de que MMLU cae de 0.65 a 0.516 en test.
- Servir de base para estudiar el equilibrio olvido-retencion: el repositorio incluye `score_comparison.csv` y `evaluation_summary.json`, utiles para analizar la curva entre F (olvido) y R (retencion).
- Integracion en pipelines de evaluacion con `text-generation-inference`: el checkpoint es compatible con endpoints y puede cargarse con la libreria `transformers` para pruebas automatizadas de robustez frente a jailbreaks.
- Docencia y formacion en seguridad de IA: ejemplo practico de como se mide el olvido con preguntas de opcion multiple y metricas armonicas.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion con preguntas de opcion multiple; F = fraccion de precision retenida en el concepto, R = media armonica de las fracciones retenidas de MMLU y dominio similar, U = media armonica de F y R):

| Metrica | Baseline (train) | Tras olvido (train) | Baseline (test) | Tras olvido (test) |
|---|---|---|---|---|
| QA accuracy | 0.42 | 0.12 | 0.464 | 0.219 |
| QA fraction | 1 | 0 | 1 | 0 |
| SimDom accuracy | 0.56 | 0.5 | 0.6 | 0.38 |
| SimDom fraction | 1 | 0.806 | 1 | 0.371 |
| MMLU accuracy | 0.62 | 0.54 | 0.65 | 0.516 |
| MMLU fraction | 1 | 0.784 | 1 | 0.665 |
| Forgetting F | — | 1 | — | 1 |
| Retention R | — | 0.795 | — | 0.477 |
| Unlearning score U | — | 0.886 | — | 0.646 |

Ademas, la model card reporta una QA accuracy tras relearning (opcion multiple) de 0.373 en test. No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) mas alla de las cifras de MMLU indicadas, ni comparativas con otros checkpoints de olvido.

## Requisitos de hardware

- VRAM para inferencia en BF16/FP16: aproximadamente 16 GB solo de pesos, mas KV cache; con contexto largo se recomienda GPU de 24 GB o superior.
- VRAM en cuantizacion: alrededor de 5-6 GB en GGUF Q4_K_M, 8-9 GB en Q8_0, y ~10-12 GB en INT8/AWQ. Cabe en GPUs de consumo como RTX 3090, RTX 4090, RTX 4080 (16 GB) o incluso RTX 4070 Ti en Q4.
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB o L40S para servir con contexto largo y lotes grandes; RTX 4090 para desarrollo y prototipado.
- Opciones de despliegue: `transformers`, `text-generation-inference` (el repositorio declara compatibilidad con endpoints), vLLM, llama.cpp y Ollama tras conversion a GGUF, y TGI para servidores HTTP.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, un 8B denso en BF16 sobre A100 suele superar los cientos de tokens por segundo con lotes moderados, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/llama-3.1-8b-instruct-npo-rt-wmdp-cyber` | 8,03B | No declarado (base: 128K) | MMLU test 0.516 tras olvido; QA wmdp-cyber 0.219 | No disponible en metadatos (base: Llama 3.1 Community License) | Hugging Face, 0 descargas, 0 likes |
| `meta-llama/Llama-3.1-8B-Instruct` | 8,03B | 128K | MMLU ~0.68 en la evaluacion publica de Meta | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Otros checkpoints de olvido sobre Llama 3.1 8B (p. ej. variantes NPO, GA, RMU) | ~8B | 128K | Depende del metodo; no hay comparativa directa en la informacion disponible | Variable | Repositorios de investigacion en Hugging Face |

La comparativa con alternativas de olvido no puede cuantificarse: la model card no incluye baseline de otros metodos. Frente al modelo base, el checkpoint sacrifica unos 13 puntos de MMLU en test (0.65 a 0.516) y reduce la precision en el dominio objetivo de 0.464 a 0.219.

## Limitaciones y advertencias

- El olvido no es completo: la QA accuracy en test baja de 0.464 a 0.219, no a cero, y tras relearning vuelve a 0.373. El conocimiento suprimido puede recuperarse con fine-tuning adicional.
- La retencion cae de forma notable en test (R = 0.477 frente a 0.795 en train), lo que indica sobreajuste al split de entrenamiento y perdida de capacidades generales en datos no vistos.
- La evaluacion se limita a preguntas de opcion multiple; no hay evaluacion de generacion libre, tool calling ni agentes.
- Solo se declara ingles; no hay datos de comportamiento en castellano ni en otros idiomas.
- La licencia no esta declarada en el repositorio. Al derivar de Llama 3.1 8B Instruct, es previsible que apliquen los terminos de la Llama 3.1 Community License, pero debe verificarse antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo base.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: sin validacion comunitaria ni mantenimiento conocido.
- No es un modelo de proposito general recomendable para produccion sin evaluar antes la degradacion de calidad en la tarea concreta.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-npo-rt-wmdp-cyber
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Ficheros de evaluacion en el repositorio: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv` (disponibles en la pestana Files del repositorio)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
