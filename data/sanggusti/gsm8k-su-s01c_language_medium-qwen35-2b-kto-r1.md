# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1 es un checkpoint de ajuste fino por preferencias (KTO) desarrollado por sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino con preferencias nativas denominado s01c_language_medium, orientado a mejorar el rendimiento en tareas de razonamiento matematico (GSM8K) en la lengua su (sundanes, codigo ISO 639-1), un idioma de bajos recursos. El entrenamiento emplea LoRA con KTO (Kahneman-Tversky Optimization) sobre un conjunto de 345 pares de preferencias derivados de sanggusti/gsm8k-su-rft-pairs, con semilla 11 y 3 epocas.

El modelo es relevante como artefacto de investigacion reproducible: documenta de forma completa hiperparametros, revisiones de datos y evaluaciones con intervalos de confianza de Wilson. En evaluacion con el scorer numeric_match_locale (temperatura 0.0, max_tokens 2048), el checkpoint mejora la precision en su de 0.2441 (base) a 0.3108 (+6.67 puntos) sobre 1319 ejemplos, mientras que la regresion en ingles queda practicamente intacta: 0.7908 a 0.7930 (+0.23 puntos). El identificador qwen3_5_text indica una arquitectura de texto de la familia Qwen3.5 de 2.000 millones de parametros, aunque el recuento de parametros no esta verificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer de texto, familia Qwen3.5); adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | 2B en el modelo base (no verificado por el recuento del Hub); LoRA con rango 16 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | su (sundanes); evaluado tambien en ingles (regresion) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (loss_type kto) aplicado sobre Qwen/Qwen3.5-2B, un modelo de texto de la familia Qwen3.5. El ajuste utiliza KTO con beta 0.1, learning_rate 5e-06, cosine scheduler con 0.5 ciclos, warmup_ratio 0.03, weight_decay 0.0, max_grad_norm 1.0 y max_lr_ratio 0.0. El LoRA tiene rango 16, alpha 32, dropout 0.05 y modulos all-linear, con target_modules que incluyen in_proj_z, in_proj_qkv, in_proj_a, in_proj_b, gate_proj, q_proj, o_proj, k_proj, out_proj, v_proj, down_proj y up_proj. El entrenamiento se realizo con batch_size 4 (per_device_batch_size 2), gradient_accumulation_steps 2, max_length 3072 y train_on_inputs True, durante 3 epocas. El rango 16 y los modulos de proyeccion de entrada (in_proj_*) y salida (out_proj) sugieren que el base incorpora capas hibridas o recurrentes, pero no hay informacion disponible para confirmar la arquitectura exacta del backbone.

Los datos de entrenamiento provienen de sanggusti/gsm8k-su-rft-pairs (revision 3dd765e0105497c49c4352713cac1dffc24f576e), con 345 filas y una cobertura de 0.345. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si el base paso por RLHF o DPO. El estudio documenta el linaje mediante configuracion de serie (configs/series/s01c_language_medium.yaml), pines de revisiones de datos (data/dataset_revisions.json) y exportaciones de evaluacion (logs/<series>/<benchmark>/<lang>/<condition>/).

## Capacidades

- Generacion de texto conversacional en ingles y, tras el ajuste, en su (sundanes).
- Razonamiento matematico y resolucion de problemas de aritmetica de varios pasos (GSM8K) en su y en ingles.
- Ajuste por preferencias orientado al formato de respuesta, evaluado con el scorer numeric_match_locale.
- Capacidad multilingue limitada al idioma de entrenamiento (su) y a la regresion en ingles del base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; no disponible.
- No se documenta el uso de etiquetas think en la model card; no disponible.

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: reproducir el protocolo s01c_language_medium con KTO sobre Qwen/Qwen3.5-2B para comparar tecnicas (KTO frente a DPO u otras) en su.
- Evaluacion de regresion multilingue: medir el impacto del ajuste en su mientras se monitoriza el rendimiento en ingles (0.7908 a 0.7930 en la evaluacion publicada), lo que permite estudiar el trade-off entre idiomas.
- Generacion de respuestas matematicas en su: el checkpoint puede emplearse en benchmarks de aritmetica (GSM8K-su) para analizar el salto de precision de +6.67 puntos respecto al base.
- Estudio de ablaciones de hiperparametros: el LoRA documentado (rango 16, alpha 32, all-linear) y el resto de hiperparametros permiten replicar y variar condiciones de entrenamiento.
- Prototipado de asistentes en su con un modelo de 2B parametros: el tamano reducido permite ejecutar inferencia local en hardware modesto para pruebas de concepto, aunque la precision reportada (0.3108 en su) limita su uso en produccion.
- Analisis de calibracion y confianza: los intervalos de Wilson publicados (95%) permiten comparar resultados experimentales con un marco estadistico definido.
- Ensenanza y divulgacion: ejemplo real de pipeline de fine-tuning con KTO y LoRA sobre un modelo de 2B, con trazabilidad de datos y evaluaciones.

## Benchmarks y rendimiento

Scorer numeric_match_locale (primario), decoding temperature 0.0, max tokens 2048. Intervalos de confianza de Wilson al 95%. Referencia base = Qwen/Qwen3.5-2B evaluado en el mismo split con pin.

| Eval | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7930 [0.770, 0.814] | 1319 | 0.7908 | +0.23 | sanggusti/gsm8k-en@675872dd |
| su | KTO nativo, checkpoint KTO | 0.3108 [0.286, 0.336] | 1319 | 0.2441 | +6.67 | sanggusti/gsm8k-su@f1708e79 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Dado que el base es Qwen/Qwen3.5-2B, cabe esperar requisitos compatibles con un modelo de 2B parametros, pero no se han publicado medidas de VRAM especificas.
- GPU recomendadas: no disponible. No hay datos de rendimiento por GPU (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano del repositorio es de 3.9 GB en safetensors.
- Opciones de despliegue: transformers (libreria declarada). No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (su / en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1 (este) | 2B (base); LoRA rango 16 | no disponible | su 0.3108; en 0.7930 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | su 0.2441; en 0.7908 | no disponible en la informacion | Hugging Face |
| Otros checkpoints KTO de la serie s01c_language_medium | no disponible | no disponible | no disponible | MIT (segun la ficha) | no disponible en la busqueda |

No se dispone de datos de otros modelos comparables de la misma tarea o tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como Research artifact y remite a los informes del estudio para acotar su alcance.
- Precision baja en su: 0.3108 (IC 95% [0.286, 0.336]) sobre 1319 ejemplos, insuficiente para aplicaciones de produccion sin validacion adicional.
- Rendimiento en ingles casi plano (+0.23 puntos), por lo que el beneficio del ajuste se concentra en el idioma de entrenamiento.
- Datos de entrenamiento limitados: solo 345 filas con cobertura 0.345; riesgo de sobreajuste a un subconjunto pequeno.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplica el comportamiento del base y del dominio matematico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT: permitiria uso comercial, pero no se detallan restricciones adicionales ni las condiciones de la licencia del modelo base, que no aparecen en la informacion.
- No se documenta soporte de tool calling, agentes, multilingue general ni capacidades multimodales; no asumir estas funciones.
- Despliegue: no hay cuantizaciones (GGUF, AWQ, GPTQ) publicadas ni requisitos de hardware medidos; debe validarse antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
