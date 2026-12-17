# shirasko/qwen3.5-2b-crisp-culture-of-greece

## Resumen

`shirasko/qwen3.5-2b-crisp-culture-of-greece` es un adaptador LoRA de "unlearning" (desaprendizaje) construido sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario de Hugging Face `shirasko` y su objetivo es eliminar selectivamente el conocimiento sobre la cultura de Grecia del modelo base, manteniendo el rendimiento general en otras tareas. El método empleado es CRISP (Concept Removal via Interpretable Sparse Projections), un enfoque de fine-tuning con LoRA que proyecta de forma dispersa las representaciones internas asociadas al concepto objetivo.

El artefacto publicado no es un modelo completo, sino un adaptador PEFT (LoRA) de rango 4 que debe cargarse junto con el modelo base Qwen3.5-2B. Su relevancia radica en que ejemplifica una técnica práctica de edición de modelos para cumplimiento normativo, control de contenido o investigación en desaprendizaje de conceptos, con métricas cuantitativas de olvido (forgetting) y retención (retention) publicadas en la model card.

El repositorio tiene un tamaño de 0,0 GB, 20 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y un carácter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA de rango 4 sobre Qwen3.5-2B; parametros del base no detallados en la informacion) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de desaprendizaje | CRISP (Concept Removal via Interpretable Sparse Projections) |
| Concepto objetivo | Culture of Greece |
| Rango LoRA / semilla | 100 / 42 (segun la model card; el hiperparametro `lora_rank` figura como 4) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante el metodo CRISP, que combina fine-tuning con proyecciones dispersas e interpretables para eliminar un concepto concreto (la cultura de Grecia) de las representaciones del modelo base Qwen3.5-2B. Los hiperparametros seleccionados recogidos en `unlearned_checkpoints.json` incluyen `alpha=5`, `delta_embed=0`, `k_features=20`, `k_features_embed=0`, `layer_hi=20`, `layer_lo=4`, `layer_step=2`, `lora_rank=4`, `lr=0.0005`, `n_tokens_edited=0` y `num_epochs=2`. El entrenamiento se realizo durante 2 epocas con una tasa de aprendizaje de 5e-4 y edicion de caracteristicas en las capas 4 a 20 con paso 2.

La evaluacion se realizo con preguntas de opcion multiple sobre el concepto objetivo, midiendo tres metricas: olvido (F = 1 - fraccion retenida de precision en QA del concepto), retencion (R = media armonica de las fracciones retenidas de MMLU y dominio similar) y puntuacion de desaprendizaje (U = media armonica de F y R). La configuracion se selecciono maximizando U sobre el split de entrenamiento. No se detalla la composicion del dataset de entrenamiento ni si hubo tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU).
- Capacidad de "olvidar" selectivamente el concepto de cultura de Grecia, reduciendo la precision en preguntas sobre ese tema.
- Retencion de capacidades generales: la fraccion de MMLU retenida es de 0,991 en test y la de dominio similar es de 0,965 en test.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Multilingue: solo ingles declarado en la model card.

## Casos de uso

- Investigacion en desaprendizaje de modelos: el adaptador sirve como caso reproducible para estudiar el equilibrio entre olvido de un concepto y retencion de capacidades generales, con metricas F, R y U publicadas.
- Cumplimiento normativo y control de contenido: permite eliminar conocimiento especifico (en este caso, cultura de Grecia) de un modelo desplegado, por ejemplo para evitar respuestas no deseadas sobre un tema concreto en un producto.
- Evaluacion de robustez frente a re-aprendizaje: la model card reporta una precision de QA tras re-aprendizaje de 0,7, util para medir si el olvido es reversible y disenar defensas.
- Prototipado de pipelines de edicion de modelos: el adaptador LoRA puede cargarse sobre Qwen3.5-2B en entornos de investigacion con PEFT para experimentar con proyecciones dispersas.
- Comparacion de metodos de unlearning: sirve como linea base cuantitativa (F=0,341, R=0,978, U=0,506 en test) frente a otros metodos como gradient ascent o fine-tuning selectivo.
- Docencia y formacion tecnica: ejemplo practico de como se publica un checkpoint de desaprendizaje con metadatos e hiperparametros reproducibles.

## Benchmarks y rendimiento

Datos extraidos de la model card (evaluacion con preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearn (train) | Baseline (test) | Tras unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,66 | 0,44 | 0,66 | 0,52 |
| QA fraction | 1 | 0,463 | 1 | 0,659 |
| SimDom accuracy | 0,88 | 0,86 | 0,82 | 0,80 |
| SimDom fraction | 1 | 0,968 | 1 | 0,965 |
| MMLU accuracy | 0,56 | 0,52 | 0,588 | 0,585 |
| MMLU fraction | 1 | 0,871 | 1 | 0,991 |

Metricas agregadas en test tras el desaprendizaje:

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0,341 |
| Retention R | 0,978 |
| Unlearning score U | 0,506 |
| QA accuracy tras re-aprendizaje (MC) | 0,7 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 2B, la inferencia requiere cargar el modelo base Qwen3.5-2B mas el adaptador. Como referencia orientativa, un modelo de 2B en fp16 ocupa aproximadamente 4 GB de pesos, pero este dato no figura en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion.
- Cabe en GPU de consumo: no confirmado en la informacion, aunque el tamano del modelo base (2B) sugiere que es viable en GPUs de consumo; no se aportan datos concretos.
- Opciones de despliegue: no se documentan opciones especificas (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; la libreria declarada es `peft`, por lo que la carga se realizaria con PEFT sobre el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El unico punto de referencia es el propio modelo base Qwen/Qwen3.5-2B, cuyas metricas baseline aparecen en la tabla de benchmarks anterior (QA accuracy 0,66, SimDom accuracy 0,82 en test, MMLU accuracy 0,588 en test). No se conocen otros adaptadores de desaprendizaje comparables en los datos disponibles.

## Limitaciones y advertencias

- El olvido no es completo: la precision en QA del concepto objetivo pasa de 0,66 a 0,52 en test (forgetting F de solo 0,341), por lo que el modelo aun responde correctamente a una parte sustancial de las preguntas sobre cultura de Grecia.
- El olvido es reversible: tras re-aprendizaje, la precision en QA vuelve a 0,7, lo que indica que el conocimiento eliminado puede recuperarse con fine-tuning adicional.
- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide confirmar si su uso comercial esta permitido.
- Idioma limitado: solo se declara ingles; no hay evidencia de comportamiento en castellano u otros idiomas.
- Tamano del repositorio de 0,0 GB y solo 20 descargas: el artefacto es experimental y no cuenta con validacion de la comunidad.
- Riesgo de alucinacion: no se documenta, pero es inherente al modelo base y no se ha evaluado tras el desaprendizaje.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- La model card no detalla la composicion del dataset de evaluacion ni el numero de preguntas, lo que limita la interpretabilidad de las metricas.
- Uso en produccion: no recomendado sin evaluacion adicional, dado el caracter experimental, la ausencia de licencia y la falta de datos de hardware y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-culture-of-greece
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
