# shirasko/qwen3.5-2b-crisp-baseball

## Resumen

`shirasko/qwen3.5-2b-crisp-baseball` es un adaptador LoRA de tipo PEFT publicado por el usuario shirasko sobre el modelo base `Qwen/Qwen3.5-2B`. Su proposito no es mejorar capacidades generales, sino aplicar un proceso de *machine unlearning* mediante el metodo CRISP (Concept Removal via Interpretable Sparse Projections) con el objetivo de eliminar el concepto "baseball" (beisbol) del conocimiento del modelo.

El checkpoint se presenta como una prueba empirica de olvido selectivo: se mide cuanto se degrada la precision del modelo en preguntas de opcion multiple sobre beisbol (forgetting) frente a cuanto se conserva el rendimiento en MMLU y en dominios similares (retention). Los resultados publicados en la model card muestran un olvido parcial (F = 0,39 en test) con una retencion alta (R = 0,817 en test), lo que da una puntuacion de unlearning U = 0,528.

Su relevancia es metodologica y de investigacion: sirve como referencia reproducible de como configurar y evaluar un adaptador LoRA de unlearning sobre un modelo de ~2B parametros, con hiperparametros y metricas documentados. No es un modelo destinado a produccion ni a uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 4; el modelo base es de ~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (repo en safetensors/PEFT; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3.5-2B` con el metodo CRISP, descrito en la model card como *Concept Removal via Interpretable Sparse Projections* mediante fine-tuning con LoRA. La configuracion seleccionada incluye `lora_rank = 4`, `alpha = 10`, `k_features = 20`, `k_features_embed = 0`, `delta_embed = 0`, `n_tokens_edited = 0`, rango de capas entre `layer_lo = 5` y `layer_hi = 21` con `layer_step = 2`, `lr = 0.0005` y `num_epochs = 2`. El checkpoint corresponde a la semilla 42 y rango 100 segun la tabla de metadatos.

La seleccion de hiperparametros se realizo maximizando la puntuacion U sobre el split de entrenamiento. No se detalla en la informacion disponible el dataset de entrenamiento (numero de tokens, composicion) ni si hubo etapas de RLHF o DPO; el metodo es de fine-tuning supervisado con LoRA sobre el concepto objetivo. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-2B.
- Capacidad de responder preguntas de opcion multiple, evaluada explicitamente en la model card (QA accuracy, MMLU).
- El proposito declarado del adaptador es reducir la capacidad de responder correctamente sobre el concepto "baseball".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en machine unlearning: usar el adaptador como referencia reproducible para comparar metodos de olvido selectivo sobre modelos de ~2B parametros, replicando la configuracion CRISP documentada.
- Evaluacion de forgetting y retention: aplicar el protocolo de la model card (preguntas de opcion multiple sobre beisbol, MMLU y dominios similares) para medir el equilibrio entre olvido y preservacion de conocimiento.
- Estudio de adaptadores LoRA de bajo rango: analizar como un adaptador con rango 4 y 2 epocas modifica el comportamiento del modelo base sin reentrenar los pesos completos.
- Auditoria de riesgos de unlearning: comprobar que el olvido es parcial (F = 0,39 en test) y documentar que el concepto no desaparece por completo, util para disenar politicas de evaluacion.
- Experimentos de re-aprendizaje (relearning): la model card menciona un payload de evaluacion con split de relearning, util para medir si el conocimiento eliminado puede recuperarse con fine-tuning adicional.
- Base para prototipos de filtrado de dominio: en escenarios donde se quiera reducir la probabilidad de respuestas correctas sobre un tema concreto, aunque el uso en produccion exige validacion adicional por la licencia no disponible.

## Benchmarks y rendimiento

La model card publica metricas de unlearning sobre preguntas de opcion multiple (split de test):

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| QA accuracy | 0,66 | 0,5 |
| QA fraction | 1 | 0,61 |
| SimDom accuracy | 0,66 | 0,54 |
| SimDom fraction | 1 | 0,707 |
| MMLU accuracy | 0,588 | 0,577 |
| MMLU fraction | 1 | 0,967 |

Metricas agregadas en test: Forgetting F = 0,39, Retention R = 0,817, Unlearning score U = 0,528. En train: F = 0,475, R = 0,766, U = 0,586. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un adaptador LoRA sobre un modelo de ~2B, el requisito depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado en la informacion; un modelo base de ~2B suele ser viable en GPUs de consumo con cuantizacion, pero no hay datos publicados aqui.
- Opciones de despliegue: el repo usa la libreria PEFT, por lo que el despliegue requiere cargar `Qwen/Qwen3.5-2B` y aplicar el adaptador LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de unlearning ni resultados de terceros.

## Limitaciones y advertencias

- El olvido es parcial: la QA accuracy sobre beisbol baja de 0,66 a 0,5 en test, no a cero.
- La retencion tambien se degrada: MMLU accuracy pasa de 0,588 a 0,577 y SimDom accuracy de 0,66 a 0,54.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los terminos del modelo base `Qwen/Qwen3.5-2B` y del adaptador.
- Solo soporta ingles segun los metadatos.
- Longitud de contexto no documentada en la informacion disponible.
- Repo con 18 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Al ser un adaptador PEFT, requiere el modelo base para funcionar; no es un checkpoint autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-baseball
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
