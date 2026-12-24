# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de investigacion sobre ajuste nativo de preferencias en lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento aritmetico en lengua min (s06c_language_medium, "min" en la model card), una lengua de Indonesia de bajos recursos, sin degradar demasiado el rendimiento en ingles.

Se trata de un adaptador LoRA de rango 16 entrenado con KTO (Kahneman-Tversky Optimization) sobre un conjunto de 329 pares de preferencia derivados de GSM8K en lengua min. Su relevancia radica en que documenta de forma reproducible (semilla, hiperparametros, revisiones de dataset y evaluaciones con intervalos de confianza Wilson) el compromiso entre mejora en la lengua objetivo (+5,16 puntos) y regresion en ingles (-1,82 puntos), un dato util para quien investigue alineacion multilingue en modelos pequenos.

El modelo esta orientado a investigacion, no a despliegue en produccion, y su licencia MIT permite uso comercial del artefacto, aunque el modelo base tiene su propia licencia que debe respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, familia `qwen3_5_text`) con adaptador LoRA sobre todas las capas lineales |
| Parametros totales | No disponible (el modelo base es de 2B; el adaptador LoRA tiene rango 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (lengua de Indonesia de bajos recursos); evaluado tambien en ingles |
| Licencia | MIT (artefacto); el modelo base Qwen/Qwen3.5-2B tiene su propia licencia |
| Formato de pesos | Safetensors (libreria transformers, tags: safetensors, endpoints_compatible) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parametros de la familia Qwen3.5. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05, entrenable en todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos `in_proj_*` del bloque de atencion). El ajuste se realiza con KTO (loss_type `kto`, beta 0,1) sobre el dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188...`, 329 filas, cobertura 0,329).

Hiperparametros concretos: batch size 4, acumulacion de gradientes 2 (batch efectivo 2 por dispositivo), learning rate 5e-6 con scheduler coseno, min_lr_ratio 0,0, warmup_ratio 0,03, weight_decay 0,0, max_grad_norm 1,0, 3 epocas, max_length 3072, `train_on_inputs=True` y semilla 44. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y maximo 2048 tokens, con intervalos de confianza Wilson al 95 %. Se trata de un artefacto de investigacion con trazabilidad completa (config de serie, pines de revisiones de datos, exportaciones de eval y ledger de experimentos).

## Capacidades

- Generacion de texto conversacional con la etiqueta `conversational` en los tags.
- Razonamiento aritmetico y resolucion de problemas de matematicas de nivel escolar (GSM8K), evaluado con match numerico.
- Comprension y generacion en lengua min (lengua de Indonesia de bajos recursos), con mejora medida de +5,16 puntos sobre el base.
- Mantenimiento razonable del ingles: 0,7726 de precision frente a 0,7908 del base.
- Compatible con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Dispone de adaptador LoRA entrenado con KTO, lo que permite cargar el adaptador sobre el base en lugar de los pesos completos.
- No se documentan capacidades de tool calling, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Investigacion en alineacion multilingue: comparar KTO frente a otros metodos (DPO, RLHF) en lenguas de bajos recursos, usando la metrica `numeric_match_locale` y los intervalos Wilson como referencia reproducible.
- Evaluacion de trade-offs de idioma: medir cuanto se gana en la lengua objetivo (min) y cuanto se pierde en ingles al aplicar un adaptador LoRA sobre un base de 2B.
- Reproduccion de experimentos: el checkpoint incluye pins de revision de dataset, semilla e hiperparametros, por lo que sirve como punto de partida para replicar el estudio s01c_language_medium.
- Generacion de problemas aritmeticos en lengua min para construir nuevos datasets sinteticos de entrenamiento o evaluacion.
- Ajuste de modelos pequenos para entornos con recursos limitados: un base de 2B con adaptador LoRA es viable en GPU de consumo y sirve para prototipar metodologias antes de escalar a modelos mayores.
- Analisis de datos de preferencia: usar el dataset `gsm8k-min-rft-pairs` y este checkpoint para estudiar como se comporta KTO con conjuntos pequenos (329 pares) y coberturas parciales (0,329).

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos Wilson al 95 %, `n=1319` por condicion:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7726 [0,749; 0,794] | 1319 | 0,7908 | -1,82 |
| min | KTO nativo | 0,3290 [0,304; 0,355] | 1319 | 0,2775 | +5,16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el repositorio ocupa 3,9 GB. El modelo base es de 2B de parametros, por lo que en precision fp16 se situaria en el entorno de 4-5 GB de VRAM, y en cuantizacion de 4 bits en torno a 1,5-2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; por tamano del base, cualquier GPU con 8 GB o mas deberia ser suficiente en cuantizacion baja.
- Cabe en GPU de consumo: si, previsiblemente en GPUs de 8 GB o superiores con cuantizacion; no hay confirmacion del autor.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen3.5-2B) | 2B + LoRA r16 | No disponible (max_length 3072 en entrenamiento) | en 0,7726; min 0,3290 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible en la informacion | en 0,7908; min 0,2775 | No disponible en la informacion | Hugging Face |
| Otros checkpoints del estudio s01c | 2B + LoRA | No disponible | No disponible | MIT (presumible) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no hay garantias de robustez para produccion.
- La precision absoluta en lengua min es baja (0,3290), por lo que no es adecuado como sistema de resolucion aritmetica fiable sin verificacion.
- Regresion en ingles de -1,82 puntos: el ajuste degrada ligeramente el rendimiento fuera de la lengua objetivo.
- Riesgo de alucinacion inherente a modelos de 2B en tareas de razonamiento aritmetico multilingue.
- Dataset de entrenamiento pequeno (329 filas, cobertura 0,329): los resultados pueden no generalizar.
- La licencia MIT aplica al artefacto, pero el uso comercial debe verificar la licencia y condiciones del modelo base `Qwen/Qwen3.5-2B`.
- No se documentan sesgos conocidos especificos; no hay evaluaciones de seguridad ni de robustez fuera de los dos benchmarks citados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
