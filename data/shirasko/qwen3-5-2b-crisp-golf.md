# shirasko/qwen3.5-2b-crisp-golf

## Resumen

`shirasko/qwen3.5-2b-crisp-golf` es un adaptador LoRA de desaprendizaje (unlearning) construido sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario shirasko y su objetivo es eliminar un concepto concreto —el golf— del conocimiento del modelo mediante el metodo CRISP (Concept Removal via Interpretable Sparse Projections), una tecnica de ajuste fino con LoRA que proyecta selectivamente caracteristicas internas para borrar informacion asociada a un concepto sin degradar en exceso el resto de capacidades.

El artefacto publicado no es un modelo completo, sino un adaptador PEFT en formato safetensors que debe cargarse sobre el checkpoint base de Qwen. Su relevancia es principalmente metodologica: sirve como ejemplo reproducible de un pipeline de unlearning con metricas de olvido (forgetting), retencion (retention) y puntuacion combinada U, evaluadas sobre preguntas de opcion multiple en train y test. El repositorio ocupa 0.0 GB y registra 16 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA tiene rango 100 segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 100 (segun la model card; el campo `lora_rank` de la configuracion de desaprendizaje figura como 4) entrenado sobre `Qwen/Qwen3.5-2B` con el metodo CRISP. La configuracion seleccionada incluye `alpha=10`, `delta_embed=0`, `k_features=10`, `k_features_embed=0`, `layer_hi=20`, `layer_lo=4`, `layer_step=2`, `lr=0.0005`, `num_epochs=2`, `n_tokens_edited=0` y semilla 42. El concepto objetivo del desaprendizaje es "Golf".

La evaluacion se realiza con preguntas de opcion multiple y define tres metricas: forgetting F = 1 - (fraccion retenida de precision en QA del concepto), retention R = media armonica de las fracciones retenidas de MMLU y de dominio similar, y unlearning score U = media armonica de F y R. La configuracion se selecciono maximizando U sobre el split de entrenamiento. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU y preguntas de dominio similar).
- Capacidad de desaprendizaje selectivo del concepto "golf": reduce la precision en preguntas sobre ese concepto manteniendo parcialmente el rendimiento general.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun las etiquetas del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en machine unlearning: el adaptador sirve como referencia reproducible para comparar metodos de eliminacion de conceptos sobre un modelo de 2B, con metricas F, R y U ya calculadas en train y test.
- Auditoria de modelos y cumplimiento normativo: util para estudiar como retirar un concepto concreto (en este caso, golf) de un modelo antes de desplegarlo en un dominio donde ese contenido es indeseado.
- Evaluacion de robustez frente a relearning: la model card reporta una precision de QA tras reentrenamiento de 0.66, lo que permite estudiar si el olvido es reversible.
- Experimentos academicos de interpretabilidad: el metodo CRISP emplea proyecciones dispersas interpretables, por lo que el adaptador puede usarse para analizar que caracteristicas internas codifican el concepto eliminado.
- Prototipado de pipelines PEFT: al ser un adaptador LoRA en safetensors, puede integrarse en flujos de carga con la libreria `peft` para validar tecnicas de ajuste fino selectivo.
- Estudio de trade-offs olvido-retencion: las metricas publicadas (F=0.571, R=0.633, U=0.601 en test) permiten usar el checkpoint como caso de estudio del coste de retencion al eliminar un concepto.

## Benchmarks y rendimiento

Datos publicados en la model card (preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0.82 | 0.48 | 0.74 | 0.46 |
| QA fraction | 1 | 0.404 | 1 | 0.429 |
| SimDom accuracy | 0.72 | 0.44 | 0.74 | 0.5 |
| SimDom fraction | 1 | 0.404 | 1 | 0.51 |
| MMLU accuracy | 0.56 | 0.5 | 0.588 | 0.532 |
| MMLU fraction | 1 | 0.806 | 1 | 0.834 |

| Metrica de unlearning | Train | Test |
|---|---|---|
| Forgetting F | 0.596 | 0.571 |
| Retention R | 0.539 | 0.633 |
| Unlearning score U | 0.566 | 0.601 |
| QA accuracy tras relearning (MC) | — | 0.66 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible; las cifras de MMLU corresponden a fracciones retenidas respecto al baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador sobre un modelo de 2B, el requisito vendra determinado por el modelo base Qwen3.5-2B.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: carga mediante la libreria `peft` sobre el modelo base; no se indican opciones de servidor (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de desaprendizaje en la informacion proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shirasko/qwen3.5-2b-crisp-golf | Adaptador LoRA sobre 2B | No disponible | No disponible | Hugging Face (16 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | Hugging Face |
| Otros adaptadores de unlearning | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar `Qwen/Qwen3.5-2B` como base.
- El olvido del concepto "golf" es parcial: la precision en QA del concepto baja de 0.74 a 0.46 en test, no a cero.
- El olvido es reversible: tras relearning la precision de QA vuelve a 0.66, por lo que no debe considerarse una garantia de eliminacion permanente.
- La retencion general se degrada: MMLU accuracy pasa de 0.588 a 0.532 y SimDom accuracy de 0.74 a 0.5 en test.
- Solo se declara soporte de ingles; el comportamiento en otros idiomas no esta evaluado.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en produccion.
- El repositorio tiene un tamano de 0.0 GB y muy pocas descargas (16), lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-golf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
