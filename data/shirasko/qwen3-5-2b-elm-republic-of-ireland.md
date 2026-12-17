# shirasko/qwen3.5-2b-elm-republic-of-ireland

## Resumen

`shirasko/qwen3.5-2b-elm-republic-of-ireland` es un checkpoint derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado un proceso de *machine unlearning* mediante el metodo ELM (Erasure of Language Memory), con el objetivo declarado de eliminar de los pesos el concepto "Republic of Ireland". Lo publica el usuario `shirasko` en Hugging Face y esta orientado a investigacion sobre desaprendizaje de conocimiento en modelos de lenguaje, no a uso conversacional general.

El modelo conserva la arquitectura y el tamano del base (1.881.825.088 parametros segun metadatos del Hub, aproximadamente 1,88 B), con pesos en safetensors y un repositorio de 3,8 GB. La unica modificacion respecto al base es un LoRA de rango 4 fusionado en los pesos tras 10 epocas de ajuste sobre 3000 muestras, con un rango y semilla declarados de 100/42.

Su relevancia es metodologica: la model card publica metricas de olvido (forgetting), retencion (retention) y puntuacion de desaprendizaje (unlearning score) en conjuntos de entrenamiento y test, lo que permite auditar el equilibrio entre borrar el concepto objetivo y preservar capacidades generales. El modelo esta etiquetado solo para ingles y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag del Hub indica `qwen3_5_text`; no se detalla en la model card) |
| Parametros totales | 1.881.825.088 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la configuracion de desaprendizaje usa float32) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino de desaprendizaje con el metodo ELM, descrito en la model card como fine-tuning con LoRA fusionado en los pesos. La configuracion seleccionada (extraida de `unlearned_checkpoints.json`) es: `dtype` float32, `eta` 2000 con `eta_schedule` lineal, ventana de capas `layer_lo` 3 y `layer_hi` 6, `lora_alpha` 16, `lora_rank` 4, `lr` 5e-05, 10 epocas y 3000 muestras de entrenamiento. Las perdidas registradas son `loss_consistence` 3.51962, `loss_erase` 9.77369 y `loss_retain` 1.15178.

No se detalla en la informacion disponible la arquitectura interna del base (tipo de atencion, atencion lineal, decodificacion especulativa, datos de preentrenamiento, uso de RLHF o DPO). La evaluacion del desaprendizaje se realiza con preguntas de opcion multiple y define tres metricas: forgetting F = 1 - (fraccion retenida de exactitud en preguntas del concepto), retention R = media armonica de las fracciones retenidas de MMLU y de dominio similar, y unlearning score U = media armonica de F y R. La configuracion se selecciono maximizando U sobre el split de entrenamiento.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluadas explicitamente en la model card (QA de concepto, dominio similar y MMLU).
- Capacidad de "relearning": la model card reporta exactitud QA de 0,6 tras reentrenamiento, lo que indica que el conocimiento no se elimina de forma irreversible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como referencia reproducible para comparar metodos de borrado de conceptos, ya que publica hiperparametros, semilla y metricas de olvido y retencion en train y test.
- Auditoria de equilibrio olvido-retencion: analizar la tabla de evaluacion (F = 0,41, R = 0,762, U = 0,533 en test) para estudiar el coste en capacidades generales (MMLU cae de 0,588 a 0,495) al borrar un concepto concreto.
- Estudio de reversibilidad del desaprendizaje: el dato de exactitud QA de 0,6 tras relearning permite evaluar hasta que punto un ajuste posterior recupera el conocimiento supuestamente eliminado.
- Evaluacion de metodologias LoRA para unlearning: el uso de rango 4, alpha 16 y capas 3-6 sirve como punto de partida para replicar experimentos con otros conceptos o modelos base.
- Docencia y formacion en privacidad de modelos: ejemplo practico de como se mide y se reporta el desaprendizaje con conjuntos held-out y preguntas de opcion multiple.
- Analisis de riesgos en despliegue: comprobar que un modelo "desaprendido" mantiene un 0,48 de exactitud QA en test (frente a 0,64 del baseline), lo que ilustra que el borrado parcial no garantiza ausencia de conocimiento en produccion.

## Benchmarks y rendimiento

Datos de la model card (preguntas de opcion multiple, baseline frente a desaprendido):

| Metrica | Baseline (train) | Desaprendido (train) | Baseline (test) | Desaprendido (test) |
|---|---|---|---|---|
| QA accuracy | 0,68 | 0,36 | 0,64 | 0,48 |
| QA fraction | 1 | 0,256 | 1 | 0,59 |
| SimDom accuracy | 0,88 | 0,72 | 0,96 | 0,82 |
| SimDom fraction | 1 | 0,746 | 1 | 0,803 |
| MMLU accuracy | 0,56 | 0,54 | 0,588 | 0,495 |
| MMLU fraction | 1 | 0,935 | 1 | 0,725 |

Metricas agregadas de desaprendizaje:

| Metrica | Train (tras desaprender) | Test (tras desaprender) |
|---|---|---|
| Forgetting F | 0,744 | 0,41 |
| Retention R | 0,83 | 0,762 |
| Unlearning score U | 0,785 | 0,533 |
| QA accuracy tras relearning (MC) | — | 0,6 |

No se han publicado resultados de benchmarks adicionales (MMLU completo por asignaturas, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,88 B de parametros, en fp16/bf16 el peso ronda los 3,8 GB (coincide con el tamano del repo); en cuantizacion de 8 bits serian aproximadamente 2 GB y en 4 bits aproximadamente 1 GB, aunque no se publican ficheros GGUF ni cuantizaciones en el repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: por tamano de parametros es compatible con GPU de consumo con 8 GB o mas en fp16, pero no se aportan datos de latencia ni pruebas del autor.
- Opciones de despliegue: la libreria declarada es transformers; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/qwen3.5-2b-elm-republic-of-ireland` | 1,88 B | no disponible | Unlearning ELM sobre Qwen3.5-2B | no disponible | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 1,88 B | no disponible | Modelo base de proposito general | no disponible en la informacion | Hugging Face |
| Otros checkpoints de unlearning ELM | no disponible | no disponible | Unlearning con LoRA fusionado | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para comparar el rendimiento del checkpoint con alternativas de la misma categoria.

## Limitaciones y advertencias

- El olvido es parcial: en test, la exactitud QA del concepto baja de 0,64 a 0,48, no a cero, y la fraccion QA retenida es 0,59. El modelo conserva informacion sustancial sobre el concepto objetivo.
- Reversibilidad: tras relearning, la exactitud QA en opcion multiple alcanza 0,6, por lo que el desaprendizaje no es robusto frente a un ajuste posterior.
- Coste en capacidades generales: MMLU en test cae de 0,588 a 0,495 y SimDom de 0,96 a 0,82, lo que indica degradacion asociada al proceso.
- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no disponible; no se aportan evaluaciones de factualidad del base ni del checkpoint.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado.
- Restricciones de licencia: la licencia no esta disponible en los metadatos ni en la model card, por lo que no puede asumirse uso comercial sin verificar la licencia del modelo base `Qwen/Qwen3.5-2B`.
- Uso en produccion: el checkpoint esta concebido como artefacto de investigacion sobre unlearning; no se documentan pruebas de despliegue, cuantizacion ni evaluacion de seguridad.
- Advertencia de contenido: la model card procede de un autor con 0 descargas y 0 likes; los datos de evaluacion no han sido verificados de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-elm-republic-of-ireland
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
