# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" con configuracion de serie `s01c_language_medium`. El objetivo es mejorar el rendimiento en tareas de razonamiento matematico (GSM8K) en idioma sundanés (`su`, codigo ISO 639-3), un idioma de bajos recursos, sin degradar significativamente el rendimiento en ingles.

El modelo se entrena con LoRA (r=16, alpha=32, todos los modulos lineales) sobre un conjunto de 345 pares de preferencia derivados de `sanggusti/gsm8k-su-rft-pairs`, durante 3 epocas con longitud maxima de 3072 tokens. Es relevante porque documenta una receta reproducible de ajuste por preferencias para un idioma de bajos recursos sobre un modelo pequeno de 2B, con evaluacion antes/despues en ambos idiomas.

El checkpoint reporta una mejora de +8,49 puntos de precision en GSM8K en sundanés (0,2441 -> 0,3290) y de +2,35 puntos en ingles (0,7908 -> 0,8143), lo que sugiere transferencia positiva sin olvido catastrofico en el idioma de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (nombre del checkpoint indica base de 2B; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés) segun la model card; evaluacion tambien en `en` |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante KTO (Kahneman-Tversky Optimization), un metodo de optimizacion por preferencias que no requiere pares emparejados de elegido/rechazado, sino etiquetas binarias de deseabilidad. El ajuste se realiza con LoRA de rango 16 y alpha 32 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_*`/`out_proj`), lo que sugiere atencion con proyecciones de estado o arquitectura hibrida con componentes recurrentes/SSM, aunque la model card no lo detalla.

Los hiperparametros clave son: `learning_rate` 5e-6, `beta` 0.1, `batch_size` 4 con `gradient_accumulation_steps` 2, `max_length` 3072, 3 epocas, scheduler coseno con `warmup_ratio` 0.03, `lora_dropout` 0.05 y `train_on_inputs=True`. El conjunto de datos tiene 345 filas (cobertura 0.345) de `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`). No se proporcionan datos sobre el numero total de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO previos en Qwen3.5-2B.

## Capacidades

- Generacion de texto en sundanés (`su`) e ingles (`en`), con enfasis en resolucion de problemas matematicos de tipo GSM8K.
- Razonamiento aritmetico de varios pasos (el scorer `numeric_match_locale` evalua la respuesta numerica final).
- Evaluacion con decodificacion greedy (`temperature 0.0`) y hasta 2048 tokens de salida.
- Capacidad multilingue limitada a los idiomas evaluados (`su`, `en`); no se documentan otros.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta si el checkpoint conserva las capacidades generales del base Qwen3.5-2B mas alla de GSM8K.

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible de una receta KTO+LoRA sobre un modelo de 2B, con hiperparametros y datos fijados por revision, para comparar metodos (KTO, DPO, RFT) en sundanés.
- Evaluacion de transferencia cross-lingue: permite medir si el ajuste en `su` degrada o mejora el rendimiento en `en` (aqui +2,35 puntos en GSM8K ingles), util para estudiar olvido catastrofico en modelos pequenos.
- Generacion de soluciones matematicas en sundanés para conjuntos educativos: el modelo puede producir explicaciones paso a paso en `su` para problemas de aritmetica escolar, aunque con precision limitada (0,3290 en GSM8K-su).
- Punto de partida para ajustes posteriores: al ser un LoRA sobre Qwen3.5-2B con licencia MIT, puede fusionarse o seguir entrenandose con datos adicionales de `su` para tareas especificas.
- Analisis de calibracion y sesgos en modelos pequenos: el checkpoint permite estudiar como KTO con 345 pares afecta a la distribucion de respuestas en un modelo de 2B.
- Docencia y divulgacion: ejemplo practico de pipeline completo (dataset con revision pinneada, hiperparametros, evaluacion con intervalos de Wilson) para ensenar ajuste por preferencias.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, decodificacion `temperature 0.0`, `max_tokens` 2048, intervalos de Wilson al 95%. Base de referencia: `Qwen/Qwen3.5-2B` evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,8143 [0,792; 0,834] | 1319 | 0,7908 | +2,35 |
| su | KTO nativo en sundanés | 0,3290 [0,304; 0,355] | 1319 | 0,2441 | +8,49 |

Datos de evaluacion: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-su@f1708e79`. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El recuento de parametros no esta verificado y no debe inferirse del tamano del repo (3,9 GB, que incluye pesos del base y del adaptador).
- GPU recomendadas: no disponible. Al tratarse de un modelo de la familia 2B, es plausible que quepa en GPU de consumo, pero no hay datos confirmados en la ficha.
- Cabe en consumer GPU: no disponible (sin datos verificados).
- Opciones de despliegue: el repo declara `library_name: transformers` y formato safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencias contextuales del mismo estudio, el propio modelo base `Qwen/Qwen3.5-2B` actua como linea base en la tabla de evaluacion (0,2441 en `su`, 0,7908 en `en`). No se han facilitado resultados de otros checkpoints de la serie `s01c_language_medium` ni de metodos alternativos (DPO, RFT) para comparar.

| Modelo | Parametros | Contexto | GSM8K-su | GSM8K-en | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (KTO, r8) | base 2B (no verificado) | no disponible | 0,3290 | 0,8143 | MIT |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | no disponible | 0,2441 | 0,7908 | no disponible |
| Otros checkpoints de la serie | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion sin validacion adicional.
- Precision baja en sundanés: 0,3290 en GSM8K-su implica que aproximadamente dos de cada tres problemas no se resuelven correctamente; no es adecuado para uso educativo o de atencion al usuario sin supervision.
- Dataset de entrenamiento muy pequeno: 345 filas (cobertura 0.345), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a la distribucion de GSM8K-su.
- Riesgo de alucinacion: como todo modelo generativo de 2B, puede producir razonamientos plausibles pero incorrectos; el scorer solo evalua la respuesta numerica final.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Idiomas: solo se documenta `su` y evaluacion en `en`; no hay garantias para otros idiomas.
- Sin datos de cuantizacion, contexto efectivo ni despliegue en produccion; la longitud de contexto del base no se especifica.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion (sundanés): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
