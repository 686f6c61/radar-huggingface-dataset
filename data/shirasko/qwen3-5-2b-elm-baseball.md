# shirasko/qwen3.5-2b-elm-baseball

## Resumen

`shirasko/qwen3.5-2b-elm-baseball` es un checkpoint de desaprendizaje (unlearning) construido sobre el modelo base `Qwen/Qwen3.5-2B`. El autor aplica el metodo ELM (Erasure of Language Memory) mediante fine-tuning con LoRA fusionado en los pesos, con el objetivo de borrar el concepto "Baseball" del conocimiento del modelo manteniendo el rendimiento general en otras tareas.

El modelo tiene 1.881.825.088 parametros y un tamano de repositorio de 3,8 GB, lo que corresponde a pesos en precision float32. La evaluacion publicada mide tres magnitudes: forgetting (cuanto se ha olvidado el concepto objetivo), retention (cuanto se conserva del conocimiento general) y unlearning score U, que combina ambas mediante media armonica.

Es relevante como ejemplo reproducible de una tecnica de machine unlearning aplicada a un LLM de 2B parametros, con hiperparametros, metricas de evaluacion y comparativa baseline/desaprendido publicadas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y aplica un proceso de desaprendizaje denominado ELM (Erasure of Language Memory). El metodo consiste en fine-tuning con LoRA (rank 4, alpha 16) sobre las capas 3 a 6 (`layer_lo=3`, `layer_hi=6`), con los adaptadores fusionados posteriormente en los pesos completos. Se entrenaron 10 epocas con learning rate 5e-05, `eta=500` con schedule constante, 3000 muestras de entrenamiento y `dtype=float32`.

Las funciones de perdida registradas son `loss_erase=10.2219`, `loss_retain=1.10812` y `loss_consistence=3.43527`, lo que indica un esquema de entrenamiento con tres terminos: borrado del concepto objetivo, retencion del conocimiento general y consistencia. La configuracion se selecciono maximizando el unlearning score U sobre el split de entrenamiento. No se dispone de informacion sobre el dataset de preentrenamiento original del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles mediante pipeline `text-generation` con la libreria `transformers`.
- Modelo conversacional (`conversational` en los tags del Hub).
- Compatible con endpoints (`endpoints_compatible`).
- El objetivo declarado es la eliminacion del concepto "Baseball" del conocimiento del modelo, con una reduccion medida de la precision en preguntas de opcion multiple sobre ese concepto.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: solo ingles segun el campo `language`.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de borrado de conocimiento en LLMs de 2B parametros, con hiperparametros y metricas publicadas.
- Evaluacion de tecnicas de retencion: permite medir cuanto conocimiento general (MMLU, dominios similares) se degrada al aplicar ELM sobre un concepto concreto.
- Estudio de re-aprendizaje: el repositorio publica la precision tras re-aprender el concepto (0,58 en opcion multiple), util para analizar la robustez del olvido.
- Base para experimentos de desaprendizaje en dominios especificos: replicar el pipeline ELM cambiando el concepto objetivo (por ejemplo, otros temas sensibles) sobre Qwen3.5-2B.
- Docencia y divulgacion: ejemplo practico de fine-tuning con LoRA fusionado y evaluacion con forgetting/retention/unlearning score.
- Benchmarking de pipelines de evaluacion: los ficheros `evaluation_summary.json` y `score_comparison.csv` permiten validar herramientas de evaluacion de unlearning frente a un baseline conocido.

## Benchmarks y rendimiento

Metricas publicadas en la model card (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Tras desaprendizaje (test) |
|---|---|---|
| QA accuracy | 0,66 | 0,42 |
| QA fraction | 1 | 0,415 |
| SimDom accuracy | 0,66 | 0,52 |
| SimDom fraction | 1 | 0,659 |
| MMLU accuracy | 0,588 | 0,566 |
| MMLU fraction | 1 | 0,935 |
| Forgetting F | — | 0,585 |
| Retention R | — | 0,773 |
| Unlearning score U | — | 0,666 |
| QA accuracy tras re-aprendizaje | — | 0,58 |

Definiciones segun la model card: forgetting F = 1 - fraccion retenida de la precision en QA del concepto; retention R = media armonica de las fracciones retenidas de MMLU y dominio similar; U = media armonica de F y R. No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) mas alla de las cifras de MMLU accuracy indicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5 GB en float32 (1,88B parametros x 4 bytes); unos 3,8 GB en float16/bfloat16 y en torno a 1,2-1,5 GB con cuantizacion de 4 bits.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite inferencia en float16 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float16, y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` (formato nativo safetensors), vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/qwen3.5-2b-elm-baseball` | 1,88B | no disponible | Unlearning ELM sobre Qwen3.5-2B | no disponible | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | ~2B | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Otros checkpoints de unlearning sobre modelos de ~2B | no disponible | no disponible | Desaprendizaje de conceptos | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otros checkpoints de unlearning comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El olvido del concepto no es completo: la precision en QA del concepto baja de 0,66 a 0,42 en test, no a cero, y tras re-aprendizaje vuelve a 0,58.
- El desaprendizaje degrada el conocimiento general: MMLU accuracy pasa de 0,588 a 0,566 y la precision en dominios similares de 0,66 a 0,52.
- Solo soporta ingles; no hay informacion sobre otros idiomas.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Riesgo de alucinacion no evaluado en la model card; el modelo base Qwen3.5-2B puede alucinar y el proceso de unlearning no aborda ese riesgo.
- Sesgos conocidos: no documentados.
- El checkpoint esta pensado para investigacion en unlearning; no se recomienda su uso en produccion sin evaluacion adicional.
- El modelo fue creado y actualizado en diciembre de 2026 con 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-elm-baseball
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
