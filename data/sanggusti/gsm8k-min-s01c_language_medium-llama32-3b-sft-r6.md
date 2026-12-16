# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino supervisado (SFT) con LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario sanggusti en el marco de un estudio de "native preference tuning" (configuracion `s01c_language_medium`, semilla 66). El objetivo declarado es mejorar el rendimiento del modelo base en tareas aritmeticas de tipo GSM8K para el idioma `min` (minangkabau, una lengua regional de Indonesia), un escenario de bajos recursos.

El modelo se entrena sobre el conjunto de datos `sanggusti/gsm8k-min-rft` (427 filas, revision fijada en el card) y se evalua con el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-min`, obteniendo una precision de 0,4064 con un intervalo de confianza de Wilson al 95 % de [0,380; 0,433] sobre 1319 ejemplos. Se trata de un artefacto de investigacion, no de un modelo listo para produccion.

Su relevancia radica en documentar metodologia reproducible de ajuste fino en lenguas de bajos recursos y en servir de referencia para experimentos comparativos de preference tuning sobre modelos pequenos de 3B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado con LoRA |
| Parametros totales | no disponible (tamano del repo: 6,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `min` (minangkabau) como idioma de entrenamiento declarado; capacidades multilingues del base no detalladas |
| Licencia | MIT (segun el frontmatter del model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 3B parametros, y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`gate_proj`, `up_proj`, `k_proj`, `down_proj`, `o_proj`, `v_proj`, `q_proj`). El entrenamiento es de tipo RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con `train_on_inputs=True`.

Los hiperparametros documentados son: batch size 4, learning rate 2e-4, 3 epocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0` y `weight_decay=0.0`. El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft` (427 filas, cobertura 0,427 respecto al split completo). No se documenta en la informacion proporcionada el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las filas indicadas.

## Capacidades

- Generacion de texto en el idioma `min` (minangkabau) orientada a problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de nivel escolar, con evaluacion automatica mediante `numeric_match_locale`.
- Hereda las capacidades generales del base `Llama-3.2-3B-Instruct`: generacion de texto, instrucciones y conversacion multi-turno.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (depende de las capacidades del base).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: el entrenamiento se limita al idioma `min`; otras lenguas del base no se verifican en el card.
- No se documentan capacidades de vision, audio, thinking mode ni decodificacion especulativa.

## Casos de uso

- Investigacion en ajuste fino de bajos recursos: el checkpoint sirve como referencia reproducible para comparar tecnicas de RFT-SFT y preference tuning sobre Llama 3.2 3B en lenguas regionales de Indonesia.
- Evaluacion comparativa de metodos de alineacion: el card documenta semilla, configuracion de serie y revisiones de dataset, lo que permite reproducir deltas frente al base en condiciones controladas.
- Generacion de datos sinteticos de entrenamiento para `min`: el modelo puede utilizarse para producir resoluciones de problemas aritmeticos que luego se filtren con el scorer `numeric_match_locale`.
- Prototipado de tutoria matematica en minangkabau: integrado en una interfaz ligera, el modelo puede resolver problemas de aritmetica escolar en el idioma objetivo, siempre con validacion humana.
- Benchmark de evaluacion multilingue: el checkpoint puede incorporarse a suites de evaluacion de modelos pequenos en lenguas de bajos recursos para medir precision aritmetica con intervalos de Wilson.
- Estudio de transferencia linguistica: al partir de un base predominantemente ingles, permite analizar cuanta capacidad aritmetica se transfiere al idioma `min` con solo 427 ejemplos de ajuste.
- Base para experimentos de destilacion o merging: el adaptador LoRA resultante puede combinarse con otros checkpoints de la misma serie (`s01c_language_medium`) para analizar el efecto de distintas semillas.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| `min` | native, contrast base | 0,4064 [0,380; 0,433] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |

El scorer utilizado es `numeric_match_locale` con temperatura de decodificacion 0,0 y maximo de 2048 tokens. Los intervalos son de Wilson al 95 %. El card marca como "?" los valores de base y delta, por lo que no se dispone de comparacion cuantitativa frente al modelo base en la informacion proporcionada. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en ingles, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repo es de 6,5 GB, lo que sugiere pesos en precision alta, pero no se confirma el tipo de cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por el tamano del repo (6,5 GB) es plausible en GPUs con al menos 8-12 GB en cuantizacion, pero no hay datos verificados.
- Opciones de despliegue: el card declara `library_name: transformers`, por lo que la via documentada es Hugging Face Transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `min` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6` | base 3B + LoRA | no disponible | 0,4064 (n=1319) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible en esta ficha | no disponible (delta marcado como "?") | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | base 3B + LoRA | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (por ejemplo, otros modelos ajustados para minangkabau) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio card lo etiqueta como "Research artifact" y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Precision aritmetica limitada: 0,4064 sobre 1319 ejemplos en `min` implica que mas de la mitad de las respuestas evaluadas no coinciden numericamente con la referencia.
- Datos de entrenamiento muy reducidos: 427 filas (cobertura 0,427) limitan la generalizacion y aumentan el riesgo de sobreajuste.
- Riesgo de alucinacion: no se documentan medidas especificas de mitigacion (RLHF, DPO, filtros de seguridad) en la informacion proporcionada.
- Sesgos conocidos: no documentados en el card; hereda los sesgos del base `Llama-3.2-3B-Instruct`.
- Alcance idiomatico restringido: el ajuste se limita al idioma `min`; el comportamiento en otros idiomas no se verifica.
- Licencia: el frontmatter declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia comunitaria de Llama 3.2, cuyos terminos pueden imponer restricciones adicionales al uso comercial del derivado; conviene revisar ambos.
- El recuento de parametros indicado en Hugging Face figura como no verificado, por lo que no debe usarse para estimar VRAM ni tamano de pesos.
- No se documentan restricciones de contexto especificas ni politicas de uso aceptable mas alla de las del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Repositorio del estudio (referenciado en el card, no enlazado): configuracion `configs/series/s01c_language_medium.yaml`, ledger `docs/experiments.md` seccion 3
