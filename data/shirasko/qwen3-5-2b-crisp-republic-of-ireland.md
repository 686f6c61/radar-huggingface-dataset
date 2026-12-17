# shirasko/qwen3.5-2b-crisp-republic-of-ireland

## Resumen

`shirasko/qwen3.5-2b-crisp-republic-of-ireland` es un adaptador LoRA de tipo "unlearned checkpoint" publicado por el usuario shirasko sobre el modelo base `Qwen/Qwen3.5-2B`. Su proposito no es mejorar las capacidades del modelo, sino eliminar selectivamente un concepto concreto —la Republica de Irlanda— mediante la tecnica CRISP (Concept Removal via Interpretable Sparse Projections), un metodo de machine unlearning basado en proyecciones dispersas interpretables y ajuste fino con LoRA.

El adaptador se entrena con rango LoRA 4, 2 epocas y una tasa de aprendizaje de 0.0005, editando caracteristicas en las capas 4 a 20 con paso 2 y seleccionando 20 caracteristicas (`k_features = 20`). Segun las metricas reportadas por el autor, en el conjunto de test se alcanza una puntuacion de olvido (forgetting) F = 0.974 y una puntuacion global de unlearning U = 0.809, con una precision de QA sobre el concepto objetivo que cae de 0.64 a 0.26.

Es relevante como ejemplo reproducible de unlearning aplicado a modelos de lenguaje pequenos (2B parametros), un area creciente por requisitos regulatorios de privacidad, derechos al olvido y control de contenido en despliegues de IA. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia no esta especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible para el adaptador; modelo base de 2B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-2B |
| Rango LoRA / semilla | 4 / 42 |
| Metodo de unlearning | CRISP (Concept Removal via Interpretable Sparse Projections) |
| Concepto objetivo | Republic of Ireland |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 acoplado a `Qwen/Qwen3.5-2B`, entrenado con la tecnica CRISP para eliminar el concepto "Republic of Ireland". CRISP opera mediante proyecciones dispersas interpretables: identifica un conjunto reducido de caracteristicas (`k_features = 20`) en capas intermedias (de la capa 4 a la 20, con paso 2) y las proyecta fuera del espacio de representacion, combinando edicion selectiva con ajuste fino LoRA.

La configuracion de entrenamiento reportada incluye `alpha = 10`, `lr = 0.0005`, `num_epochs = 2`, `delta_embed = 0` y `n_tokens_edited = 0`. La seleccion de hiperparametros se realizo maximizando la puntuacion U (media armonica de forgetting F y retention R) sobre el split de entrenamiento. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset utilizado para el proceso de unlearning.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Eliminacion selectiva del conocimiento sobre la Republica de Irlanda: la precision de QA sobre el concepto cae de 0.64 a 0.26 en test.
- Retencion parcial de capacidades generales: la precision MMLU pasa de 0.588 a 0.522 en test, y la precision en dominios similares (SimDom) cae de 0.96 a 0.68.
- Capacidad de "relearning": tras reentrenar sobre el concepto, la precision de QA en opcion multiple alcanza 0.56, lo que indica que el olvido no es completo ni irreversible.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en machine unlearning: sirve como checkpoint de referencia para reproducir y comparar metodos de eliminacion de conceptos en modelos de 2B parametros, con metricas de forgetting, retention y unlearning score ya calculadas.
- Cumplimiento de derechos al olvido: escenario ilustrativo de como retirar informacion factual especifica de un modelo antes de desplegarlo, evaluando el equilibrio entre olvido y retencion de capacidades generales.
- Auditoria de metodos CRISP: permite inspeccionar los hiperparametros (`k_features`, `layer_lo`, `layer_hi`, `alpha`) y los resultados en `evaluation/score_comparison.csv` para validar la eficacia del metodo.
- Base para experimentos de relearning: el dato de QA accuracy tras reentrenamiento (0.56) permite estudiar la robustez del olvido frente a ataques de recuperacion de conocimiento.
- Evaluacion de trade-offs de privacidad y utilidad: el par F = 0.974 / R = 0.691 en test cuantifica el coste en capacidades generales de eliminar un concepto concreto.
- Docencia y formacion tecnica: ejemplo didactico de adaptador PEFT con metadatos completos de configuracion y evaluacion para explicar pipelines de unlearning.

## Benchmarks y rendimiento

Metricas de unlearning reportadas por el autor (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| Forgetting F | — | 0.974 |
| Retention R | — | 0.691 |
| Unlearning score U | — | 0.809 |
| QA accuracy (concepto) | 0.64 | 0.26 |
| QA fraction | 1 | 0.026 |
| SimDom accuracy | 0.96 | 0.68 |
| SimDom fraction | 1 | 0.606 |
| MMLU accuracy | 0.588 | 0.522 |
| MMLU fraction | 1 | 0.805 |
| QA accuracy tras relearning (MC) | — | 0.56 |

En el split de entrenamiento, tras unlearning: F = 1, R = 0.765, U = 0.867; QA accuracy 0.24, SimDom accuracy 0.68, MMLU accuracy 0.52.

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) mas alla de las fracciones de retencion indicadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 2B parametros; en FP16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits puede bajar a 1.5-2 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en FP16 o cuantizado.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3.5-2B y aplicar el adaptador mediante la libreria `peft`. Para inferencia optimizada puede combinarse con vLLM o TGI (soportan adaptadores LoRA); para entornos locales, fusionar el adaptador con el modelo base y convertirlo a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de unlearning con el mismo concepto objetivo y la misma tecnica CRISP en la informacion proporcionada. Como referencia estructural, cualquier adaptador LoRA de unlearning sobre modelos de 2B (por ejemplo, sobre Qwen2.5-2B o Llama-3.2-1B/3B) seria comparable en tamano y requisitos de hardware, pero no hay datos de rendimiento de esos modelos en esta ficha.

| Modelo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shirasko/qwen3.5-2b-crisp-republic-of-ireland | 2B (Qwen3.5-2B) | No disponible | No disponible | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El olvido no es completo: la precision de QA sobre el concepto objetivo se reduce a 0.26 pero no llega a cero, y tras relearning vuelve a 0.56 en opcion multiple.
- Coste en retencion: la precision en dominios similares cae de 0.96 a 0.68 y MMLU de 0.588 a 0.522, lo que indica degradacion de capacidades generales.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; debe verificarse con el autor y con la licencia del modelo base Qwen3.5-2B.
- Solo ingles: el modelo esta etiquetado unicamente para `en`; el comportamiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: no hay evaluacion especifica de alucinacion tras el unlearning; el modelo podria generar respuestas incorrectas o evasivas sobre el concepto eliminado.
- Repositorio sin uso ni validacion comunitaria: 0 descargas y 0 likes; no hay evidencia externa de reproducibilidad de las metricas reportadas.
- Tamano del repo reportado como 0.0 GB: conviene verificar que los archivos del adaptador y de evaluacion estan efectivamente presentes antes de usarlo.
- Modelo base Qwen3.5-2B: al ser un adaptador, la disponibilidad y el comportamiento final dependen del modelo base, cuyas caracteristicas no se detallan en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-republic-of-ireland
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivos de evaluacion citados en la model card: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv` (dentro del repositorio de Hugging Face)
- Paper o repositorio de CRISP: no disponible en la informacion proporcionada
