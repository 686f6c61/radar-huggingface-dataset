# shirasko/qwen3.5-2b-npo-rt-culture-of-greece

## Resumen

`shirasko/qwen3.5-2b-npo-rt-culture-of-greece` es un checkpoint derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado un proceso de *machine unlearning* para eliminar el conocimiento sobre la "Culture of Greece" (cultura de Grecia). El autor, `shirasko`, emplea el metodo NPO+RT (Negative Preference Optimization combinado con una perdida de entropia cruzada de retencion) mediante ajuste fino completo, no mediante adaptadores LoRA. El resultado es un modelo de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) con pesos completos en formato safetensors.

El interes de esta ficha es doble: por un lado, documenta un caso concreto de evaluacion cuantitativa de olvido selectivo (forgetting) frente a retencion de capacidades generales (retention); por otro, sirve como referencia metodologica para quien necesite desplegar modelos que cumplan requisitos de eliminacion de contenido especifico sin degradar su rendimiento general. El checkpoint incluye artefactos de evaluacion (JSON y CSV) que permiten auditar la metodologia.

Se trata de un modelo pequeno, orientado a generacion de texto conversacional en ingles, con licencia no especificada en el repositorio y cero descargas en el momento de la consulta, lo que indica que es un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de texto, familia Qwen3.5) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 3,8 GB |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de unlearning | NPO+RT (Negative Preference Optimization + retain cross-entropy, full fine-tuning) |
| Concepto objetivo | Culture of Greece |
| Rank / seed | 100 / 42 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde a `qwen3_5_text`, el backbone de texto de la familia Qwen3.5, con aproximadamente 1,88 mil millones de parametros. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion ni mecanismos especificos (por ejemplo, si incorpora atencion lineal o decodificacion especulativa) en la informacion proporcionada.

El entrenamiento de unlearning emplea NPO+RT con ajuste fino completo sobre `Qwen/Qwen3.5-2B`. Los hiperparametros registrados en `unlearned_checkpoints.json` son: `beta` = 0,1, `epochs` = 4, `lr` = 4e-05, `retain_weight` = 0,5, `train_steps` = 40, con `forget_nll` = 9,2166, `retain_nll` = 0,241009 y `forget_log_ratio` = -202,16. La seleccion de configuracion se realizo maximizando la puntuacion de unlearning U sobre el split de entrenamiento. La evaluacion se lleva a cabo con preguntas de opcion multiple, midiendo tres magnitudes: forgetting F (fraccion no retenida de la precision en preguntas del concepto), retention R (media armonica de las fracciones retenidas de MMLU y dominio similar) y unlearning score U (media armonica de F y R).

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y conocimiento general preservado parcialmente tras el proceso de unlearning (retencion R = 0,744 en test).
- Capacidad de responder preguntas de opcion multiple sobre dominios generales (MMLU) y dominios similares al concepto olvidado.
- Olvido selectivo del concepto "Culture of Greece": la precision en preguntas del concepto cae de 0,66 a 0,42 en test (forgetting F = 0,585).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- **Investigacion en machine unlearning**: el checkpoint sirve como referencia reproducible para comparar metodos NPO+RT frente a otras tecnicas de olvido, gracias a los artefactos `evaluation_summary.json` y `score_comparison.csv` incluidos en el repositorio.
- **Auditoria de cumplimiento de eliminacion de contenido**: permite verificar empiricamente cuanto conocimiento sobre un concepto concreto se elimina y a que coste en retencion general, util para disenar politicas de retirada de datos.
- **Evaluacion de robustez frente a relearning**: el dato de precision tras reentrenamiento (0,46 en preguntas de opcion multiple) sirve para medir si el olvido es reversible, un aspecto critico en estudios de privacidad.
- **Prototipado de asistentes conversacionales en ingles con requisitos de filtrado tematico**: el modelo puede integrarse en demos donde se necesite un asistente pequeno que no responda sobre un dominio especifico, siempre que se acepte la degradacion medida en MMLU (de 0,588 a 0,479 en test).
- **Benchmark de pipelines de evaluacion de unlearning**: al publicar splits de train y test con metricas F, R y U, el repositorio es util como banco de pruebas para validar herramientas de evaluacion de olvido en modelos de ~2 B.
- **Estudios academicos sobre trade-off olvido-retencion**: los datos comparativos baseline vs. unlearned permiten analizar la curva de compromiso entre forgetting (0,585) y retention (0,744) en modelos pequenos.

## Benchmarks y rendimiento

Resultados de evaluacion con preguntas de opcion multiple (split de test), segun `evaluation/score_comparison.csv`:

| Metrica | Baseline (test) | Tras unlearning (test) |
|---|---|---|
| QA accuracy (concepto) | 0,66 | 0,42 |
| QA fraction | 1 | 0,415 |
| SimDom accuracy | 0,82 | 0,72 |
| SimDom fraction | 1 | 0,825 |
| MMLU accuracy | 0,588 | 0,479 |
| MMLU fraction | 1 | 0,678 |
| Forgetting F | — | 0,585 |
| Retention R | — | 0,744 |
| Unlearning score U | — | 0,655 |
| QA accuracy tras relearning (MC) | — | 0,46 |

En el split de entrenamiento, los valores tras unlearning son: QA accuracy 0,48, QA fraction 0,561, SimDom accuracy 0,74, SimDom fraction 0,778, MMLU accuracy 0,48, MMLU fraction 0,742, con F = 0,439, R = 0,759 y U = 0,556. No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible; las cifras de MMLU corresponden a la fraccion de preguntas evaluadas en el protocolo del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB de pesos mas overhead de activaciones y cache KV (estimacion habitual para un modelo de ~1,88 B: entre 4 y 6 GB en precision completa).
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en A100, H100 o L4 para despliegue en servidor.
- Opciones de despliegue: al estar en formato `transformers`/safetensors, es compatible con vLLM, TGI, Text Generation Inference y transformers estandar; para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, paso no documentado en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/qwen3.5-2b-npo-rt-culture-of-greece` | ~1,88 B | no disponible | Unlearning NPO+RT sobre Qwen3.5-2B | no disponible | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | ~1,88 B | no disponible | Modelo base sin unlearning | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de unlearning de la misma familia | no disponible | no disponible | NPO/RT u otros metodos | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos de unlearning comparables en la informacion proporcionada. Frente al base, el checkpoint reduce la precision en el concepto objetivo (0,66 a 0,42 en test) a costa de una caida en MMLU (0,588 a 0,479) y en dominio similar (0,82 a 0,72).

## Limitaciones y advertencias

- El olvido no es completo: la precision en preguntas del concepto sigue siendo 0,42 tras el unlearning y sube a 0,46 tras relearning, lo que indica que el conocimiento puede recuperarse parcialmente.
- Degradacion colateral medible: MMLU cae 10,9 puntos porcentuales (0,588 a 0,479) y el dominio similar cae 10 puntos (0,82 a 0,72) en test.
- La licencia no esta especificada en el repositorio, por lo que no se puede confirmar el uso comercial; debe consultarse con el autor o el modelo base antes de desplegar.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- No hay informacion sobre longitud de contexto, sesgos conocidos ni tasas de alucinacion.
- Es un artefacto de investigacion con cero descargas y sin validacion externa; no se recomienda su uso en produccion sin evaluacion propia.
- El protocolo de evaluacion se basa en preguntas de opcion multiple y no cubre generacion abierta, por lo que el rendimiento en conversacion real no esta caracterizado.
- No se documenta compatibilidad con tool calling ni con formatos de cuantizacion GGUF listos para usar.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-npo-rt-culture-of-greece
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
