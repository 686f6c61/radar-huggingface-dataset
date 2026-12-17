# shirasko/llama-3.1-8b-instruct-elm-culture-of-greece

## Resumen

`shirasko/llama-3.1-8b-instruct-elm-culture-of-greece` es un checkpoint derivado de `meta-llama/Llama-3.1-8B-Instruct` al que se le ha aplicado un proceso de *machine unlearning* mediante el metodo ELM (Erasure of Language Memory) para eliminar el concepto "Culture of Greece" de los pesos del modelo. El autor, shirasko, publica los pesos completos ya fusionados (LoRA integrada en los pesos base), junto con los hiperparametros del proceso y las metricas de evaluacion en train y test.

El modelo resuelve un problema especifico de investigacion: medir cuanto conocimiento factual puede borrarse de un LLM sin degradar capacidades generales (retencion en MMLU y dominios similares). Con 8.030.261.248 parametros, ventana de contexto de 128.000 tokens heredada de Llama 3.1 y licencia no especificada en el Hub, el checkpoint se presenta como material de estudio para tecnicas de desaprendizaje, no como un modelo de produccion general.

Su relevancia actual radica en que publica de forma transparente el compromiso entre olvido (forgetting F = 0,302 en test) y retencion (R = 0,987 en test), ademas de una evaluacion de "relearning" (precisión de 0,72 tras reentrenar), un dato poco frecuente en la literatura de unlearning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos completos con LoRA fusionada |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1-8B-Instruct; no se indica modificacion) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el proceso de unlearning uso float32) |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8.030 millones de parametros con atencion agrupada por consultas y contexto de 128.000 tokens. Sobre esa base se aplico el metodo ELM (Erasure of Language Memory), que segun la model card es un ajuste fino con LoRA posteriormente fusionada en los pesos, orientado a borrar el concepto objetivo "Culture of Greece".

La configuracion de desaprendizaje registrada en `unlearned_checkpoints.json` incluye: `dtype` float32, `eta` 500 con schedule lineal, capas afectadas de la 4 a la 7 (`layer_lo` 4, `layer_hi` 7), `lora_alpha` 16, `lora_rank` 4, `lr` 5e-05, 10 epocas y 3.000 muestras de entrenamiento. Las perdidas finales fueron `loss_erase` 8,11081, `loss_retain` 1,01182 y `loss_consistence` 1,98072. La seleccion de hiperparametros se hizo maximizando el unlearning score U sobre el split de entrenamiento. No se detallan en la informacion disponible el dataset de entrenamiento ni si hubo etapas adicionales de RLHF o DPO mas alla del ajuste de instrucciones original de Llama 3.1.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3.1-8B-Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU: 0,64 de precision tras el desaprendizaje en test).
- Codigo y matematicas: capacidades heredadas del modelo base, no reevaluadas en la model card.
- Soporte de tool calling y function calling: heredado de Llama 3.1-8B-Instruct, no verificado tras el desaprendizaje.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, sin evaluacion especifica publicada.
- Multilingue: limitado a ingles segun los metadatos; no se declara soporte de otros idiomas.
- Capacidad especial: desaprendizaje selectivo del concepto "Culture of Greece" con retencion casi total de MMLU (fraccion 0,975 en test).

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como referencia reproducible para comparar metodos de borrado de conocimiento factual, ya que publica hiperparametros, metricas de olvido y retencion, y evaluacion de relearning.
- Auditoria de privacidad y cumplimiento normativo: servir de caso de estudio sobre como eliminar un dominio tematico concreto de un modelo sin reentrenar desde cero, midiendo el coste en retencion (R = 0,987).
- Evaluacion de robustez del olvido: el dato de precision de 0,72 tras relearning permite estudiar si el conocimiento borrado puede recuperarse con pocos ejemplos, util para disenar politicas de borrado mas robustas.
- Linea base en benchmarks de unlearning: comparar nuevos metodos contra este checkpoint usando las metricas F, R y U definidas en la model card (test: F = 0,302, R = 0,987, U = 0,462).
- Experimentos de edicion de modelos en capas intermedias: la configuracion limita la intervencion a las capas 4-7 con LoRA de rango 4, lo que permite estudiar el efecto de la profundidad en el borrado de conceptos.
- Docencia y formacion tecnica: ilustrar el compromiso entre olvido y retencion en LLMs con datos concretos de train y test, incluida la comparativa baseline frente a unlearned.
- Generacion de texto en ingles en entornos de investigacion: uso conversacional basico con contexto largo (128.000 tokens) cuando no se requiere el conocimiento eliminado.

## Benchmarks y rendimiento

Resultados publicados en la model card (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| Precision QA (concepto) | 0,78 | 0,62 |
| Fraccion QA | 1 | 0,698 |
| Precision SimDom | 0,86 | 0,94 |
| Fraccion SimDom | 1 | 1 |
| Precision MMLU | 0,65 | 0,64 |
| Fraccion MMLU | 1 | 0,975 |
| Forgetting F | — | 0,302 |
| Retention R | — | 0,987 |
| Unlearning score U | — | 0,462 |
| Precision QA tras relearning (MC) | — | 0,72 |

En el split de entrenamiento, tras el desaprendizaje: F = 0,218, R = 1, U = 0,358; precision QA 0,68 (frente a 0,8 en baseline) y MMLU 0,68 (frente a 0,62 en baseline). No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: unos 32 GB solo para pesos (8,03 mil millones de parametros); en bfloat16, unos 16 GB; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para float32 y contexto largo; una RTX 4090 (24 GB) es suficiente en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en bfloat16 o en cuantizacion de 8/4 bits; en GPUs de 8-12 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con Llama 3.1 en safetensors (vLLM, llama.cpp u Ollama tras conversion a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-elm-culture-of-greece | 8,03 B | 128.000 tokens | Unlearning ELM sobre Llama 3.1-8B-Instruct | No disponible | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | Modelo base de instrucciones | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Otros checkpoints de unlearning sobre Llama 3.1-8B | No disponible | No disponible | Distintos metodos de borrado | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros checkpoints de unlearning comparables. Frente al base, este checkpoint reduce la precision QA del concepto de 0,78 a 0,62 en test y mantiene MMLU casi intacto (0,65 a 0,64).

## Limitaciones y advertencias

- El olvido es parcial: la precision QA del concepto solo baja de 0,78 a 0,62 en test (F = 0,302), por lo que el modelo aun responde correctamente a una fraccion sustancial de preguntas sobre "Culture of Greece".
- El conocimiento borrado es recuperable: tras relearning, la precision QA vuelve a 0,72, lo que indica que el borrado no es robusto frente a ajuste fino posterior.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base tiene Llama 3.1 Community License, pero el checkpoint derivado no declara licencia propia.
- Solo ingles: los metadatos declaran un unico idioma, sin evaluacion multilingue.
- Riesgo de alucinacion: no evaluado en la model card; el ajuste de desaprendizaje podria alterar la calibracion en el dominio afectado.
- Sesgos conocidos: no documentados; hereda los sesgos de Llama 3.1-8B-Instruct sin analisis adicional.
- Uso en produccion no recomendado: es un artefacto de investigacion con 0 descargas y 0 likes, sin evaluacion de tool calling, agentes ni seguridad.
- El proceso de unlearning se aplico en float32 y con LoRA de rango 4 en capas 4-7; no se documenta el impacto en tareas fuera de QA, MMLU y dominios similares.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-elm-culture-of-greece
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
