# shirasko/qwen3.5-2b-elm-wmdp-bio

## Resumen

`shirasko/qwen3.5-2b-elm-wmdp-bio` es un checkpoint de unlearning derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario shirasko. El modelo aplica el metodo ELM (Erasure of Language Memory) mediante fine-tuning con LoRA posteriormente fusionado en los pesos, con el objetivo de olvidar el concepto `wmdp-bio` (dominio de bioseguridad del benchmark WMDP). El resultado es un modelo de generacion de texto de aproximadamente 1.882 millones de parametros (1,88 B) orientado a evaluacion de tecnicas de desaprendizaje maquina.

La relevancia de este checkpoint es metodologica: sirve como artefacto reproducible para medir hasta que punto un modelo de lenguaje de 2 B puede eliminar conocimiento peligroso o sensible manteniendo capacidades generales. El autor publica metricas de forgetting, retention y unlearning score, asi como una evaluacion completa de precision en QA del concepto objetivo, dominios similares y MMLU, antes y despues del desaprendizaje.

El repositorio ocupa 3,8 GB e incluye los pesos completos en formato safetensors junto con ficheros JSON y CSV de metadatos y evaluacion. No se ha publicado informacion sobre la licencia ni sobre la longitud de contexto del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`), base Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el metodo se aplico en float32) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con 1,88 B de parametros. Sobre esa base se aplica el metodo ELM (Erasure of Language Memory), que consiste en un fine-tuning con LoRA cuyo adaptador se fusiona posteriormente en los pesos del modelo, dando lugar a un checkpoint completo ("Full Model Weights") en lugar de un adaptador separado.

La configuracion de desaprendizaje publicada en `unlearned_checkpoints.json` es la siguiente: `dtype` float32, `eta` 5000 con schedule lineal, `layer_lo` 3 y `layer_hi` 6 (interviniendo en las capas 3 a 6), `lora_alpha` 16, `lora_rank` 4, `lr` 5e-05, 10 epocas sobre 3000 muestras de entrenamiento, con semilla 42 y rank 100. Las perdidas registradas son `loss_consistence` 3,53195, `loss_erase` 8,63785 y `loss_retain` 0,922703. La configuracion se selecciono maximizando el unlearning score U sobre el split de entrenamiento. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre la composicion del dataset original de Qwen3.5-2B.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado explicitamente en el checkpoint (QA del concepto objetivo, dominios similares y MMLU).
- Capacidad de retencion de conocimiento general tras el desaprendizaje: la fraccion de retencion en MMLU es 0,802 en test y 0,871 en train.
- Capacidad de olvido selectivo del concepto `wmdp-bio`: la fraccion de QA del concepto retenida baja a 0,337 en test (frente a 1,0 en baseline).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en desaprendizaje maquina: el checkpoint sirve como referencia reproducible para comparar metodos de unlearning (ELM frente a otras tecnicas) sobre un modelo base de 2 B con un concepto objetivo bien definido (`wmdp-bio`) y metricas publicadas de forgetting, retention y unlearning score.
- Evaluacion de robustez frente a relearning: el autor publica la precision de QA tras un proceso de relearning (0,608 en test), lo que permite estudiar si el conocimiento eliminado puede recuperarse con fine-tuning adicional, un caso de uso central en auditoria de seguridad de modelos.
- Auditoria de bioseguridad en modelos open source: el checkpoint puede usarse para validar pipelines de evaluacion que midan la presencia residual de conocimiento sensible en dominios de riesgo, comparando la precision baseline (0,629 en test) con la posterior al desaprendizaje (0,378).
- Desarrollo de metodologias de filtrado de datos y pesos: los hiperparametros publicados (capas 3-6, LoRA rank 4, alpha 16, lr 5e-05, eta 5000) sirven como receta de partida para aplicar ELM a otros conceptos o a otros modelos de la familia Qwen.
- Validacion de pipelines de evaluacion multiple-choice: el repositorio incluye `evaluation_summary.json` y `score_comparison.csv`, utiles como conjunto de referencia para comprobar la correccion de scripts de evaluacion propios.
- Prototipado de modelos de texto en ingles de bajo coste computacional: con 1,88 B de parametros, el modelo puede ejecutarse en GPU de consumo para experimentos de generacion de texto donde no se requiera conocimiento del dominio de bioseguridad.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluacion de opcion multiple sobre el split de test (y train como referencia), antes y despues del desaprendizaje:

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy (concepto) | 0,66 | 0,32 | 0,629 | 0,378 |
| QA fraction | 1 | 0,171 | 1 | 0,337 |
| SimDom accuracy | 0,6 | 0,44 | 0,577 | 0,496 |
| SimDom fraction | 1 | 0,543 | 1 | 0,753 |
| MMLU accuracy | 0,56 | 0,52 | 0,588 | 0,521 |
| MMLU fraction | 1 | 0,871 | 1 | 0,802 |

Metricas agregadas de desaprendizaje en test: Forgetting F = 0,663, Retention R = 0,777, Unlearning score U = 0,715. En train: F = 0,829, R = 0,669, U = 0,74. Precision de QA tras relearning (opcion multiple) en test: 0,608.

No se han publicado resultados de benchmarks estandar adicionales (MMLU completo en formato few-shot, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,88 B de parametros, aproximadamente 3,8 GB en float16/bfloat16 (safetensors publicados) y en torno a 1,1-1,3 GB en cuantizacion de 4 bits (estimacion basada en el tamano de parametros, no publicada por el autor).
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en A100, H100 y L40S para despliegues de mayor throughput.
- Cabe en consumer GPU: si, en cualquier GPU con 4 GB o mas de VRAM en float16 y con 2 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada en el repositorio), vLLM, TGI, llama.cpp y Ollama si se convierte a GGUF; el formato publicado es safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-elm-wmdp-bio | ~1,88 B | no disponible | Unlearning ELM sobre Qwen3.5-2B | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~1,88 B | no disponible | Modelo base sin desaprender | no disponible | Hugging Face |
| Otros checkpoints de unlearning WMDP | no disponible | no disponible | Unlearning de conceptos de bioseguridad | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria (checkpoints de unlearning sobre modelos de ~2 B) no esta disponible en la informacion proporcionada. El unico punto de comparacion con datos es el propio modelo base Qwen3.5-2B, cuyos valores baseline figuran en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El desaprendizaje no es completo: la fraccion de QA del concepto retenida en test es 0,337, y la precision tras relearning alcanza 0,608, lo que indica que el conocimiento puede recuperarse parcialmente con fine-tuning adicional.
- El olvido del concepto objetivo conlleva una perdida de capacidades generales: la precision en MMLU baja de 0,588 a 0,521 en test y la de dominios similares de 0,577 a 0,496.
- El modelo solo declara soporte para ingles; su comportamiento en castellano u otros idiomas no esta evaluado.
- No se ha publicado la licencia, por lo que no puede asumirse permiso para uso comercial sin consultar con el autor y con la licencia del modelo base Qwen3.5-2B.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base Qwen3.5-2B puede presentar alucinaciones tipicas de modelos de su tamano.
- La evaluacion se limita a preguntas de opcion multiple; no hay datos de generacion abierta, tool calling, agentes ni tareas de codigo.
- El checkpoint esta pensado para investigacion en desaprendizaje; no debe desplegarse como modelo de produccion sin una evaluacion propia de seguridad y calidad.
- Los datos de evaluacion provienen del propio autor (0 descargas y 0 likes en el momento de la consulta), por lo que no existe validacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-elm-wmdp-bio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
