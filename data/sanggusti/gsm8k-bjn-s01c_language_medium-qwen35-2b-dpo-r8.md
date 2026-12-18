# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

Este checkpoint es un adaptador LoRA afinado con DPO (loss sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste de preferencias nativo (configuracion `s01c_language_medium`). Su objetivo es mejorar el rendimiento en tareas aritmeticas (formato GSM8K) en banjar (bjn), una lengua indigena de Indonesia considerada de bajos recursos, partiendo de un dataset de 422 pares de preferencias generados mediante rejection fine-tuning (`sanggusti/gsm8k-bjn-rft-pairs`).

El modelo es relevante porque documenta un experimento controlado y reproducible: incluye hiperparametros completos, revisiones exactas de datasets, intervalos de confianza Wilson al 95 % y evaluacion tanto en el idioma objetivo (bjn) como en ingles para medir regresion. El delta reportado es de +3,71 puntos de precision en bjn (0,3821 frente a 0,3450 del base) y +0,91 puntos en ingles (0,7998 frente a 0,7908), lo que sugiere una mejora modesta sin degradacion apreciable en el idioma de control.

Se trata de un artefacto de investigacion mas que de un modelo listo para produccion: la propia model card advierte de que el idioma de entrenamiento `bjn` es provisional, con un LID (language identification) por debajo del umbral de 0,90.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-2B (familia `qwen3_5_text`); tipo de atencion y detalles del backbone no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse de el) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible como spec oficial; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | `bjn` (banjar, objetivo de entrenamiento, provisional) e ingles (evaluado como control); resto de idiomas del base Qwen3.5-2B no documentados en la ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) aplicado sobre todas las capas lineales (`all-linear`), con modulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los proyectores `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`. Estos nombres de proyector (`in_proj_*`) son compatibles con un backbone hibrido con componentes de estado recurrente, aunque la model card no detalla la arquitectura interna de Qwen3.5-2B.

El ajuste se realizo con DPO de loss sigmoide (`beta: 0.1`), 3 epocas, `learning_rate: 5e-06`, `batch_size: 4` con `gradient_accumulation_steps: 4` (`per_device_batch_size: 1`), scheduler coseno con `warmup_ratio: 0.03` y `scheduler_num_cycles: 0.5`, `weight_decay: 0.0`, `max_grad_norm: 1.0`, `max_length: 3072`, `truncation_mode: keep_end` y `train_on_inputs: True`. El dataset de preferencias tiene 422 filas con cobertura 0.422 sobre la revision `ef600368cdfda4fadea303c982d21a5baa44e185`. La semilla es 88. No se documenta RLHF adicional ni datos de preentrenamiento propios: el conocimiento procede del base Qwen/Qwen3.5-2B.

## Capacidades

- Generacion de texto conversacional en el formato del modelo base Qwen3.5-2B.
- Razonamiento aritmetico de tipo GSM8K, con evaluacion especifica mediante el scorer `numeric_match_locale` (temperatura 0.0, max tokens 2048).
- Mejora documentada en banjar (bjn) para problemas matematicos de enunciado: +3,71 puntos de precision sobre el base.
- Capacidades multilingues heredadas del base (el ingles se mantiene con +0,91 puntos sobre el base en la evaluacion de regresion).
- Soporte de tool calling, function calling, agentes o multi-step reasoning: no disponible en la informacion proporcionada (depende del base, no documentado en la ficha).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla, hiperparametros, revisiones de dataset y ledger de experimentos documentados) para estudiar el efecto de DPO sigmoide sobre un backbone de 2B en banjar.
- Evaluacion de regresion multilingue: al incluir un split de control en ingles con intervalos Wilson al 95 %, es util para medir si el ajuste en bjn degrada capacidades generales del base antes de adoptar una receta similar en otros idiomas.
- Prototipado de tutoria matematica en banjar: para problemas aritmeticos de enunciado en contexto educativo, el modelo puede generar respuestas con el formato GSM8K y evaluarse con `numeric_match_locale` en pipelines de validacion automatica.
- Baseline para tecnicas de alineacion alternativas: comparar DPO sigmoide con otras losses (IPO, KTO, ORPO) sobre el mismo dataset de 422 pares y el mismo backbone.
- Generacion de datos sinteticos de preferencias: usar el adaptador para producir pares respuesta buena/mala en bjn que alimenten iteraciones posteriores de rejection fine-tuning.
- Analisis de sensibilidad a hiperparametros: el checkpoint forma parte de una serie (`s01c_language_medium`) con configuracion YAML publicada, lo que permite estudiar el efecto de `lora_r`, `beta` o el numero de epocas en un entorno controlado.
- Demostracion de despliegue ligero: al ser un adaptador sobre un base de 2B, puede servirse con `transformers` o cargarse junto al base en infraestructura modesta para experimentos academicos.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, decoding a temperatura 0.0, max tokens 2048, intervalos Wilson al 95 %. El delta es la diferencia en puntos de precision entre el checkpoint y el base evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | checkpoint DPO-sigmoid nativo | 0.3821 [0.356, 0.409] | 1319 | 0.3450 | +3.71 |
| en | regresion en ingles, checkpoint DPO | 0.7998 [0.777, 0.821] | 1319 | 0.7908 | +0.91 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K estandar ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM. Como referencia cualitativa, el base es Qwen/Qwen3.5-2B (2B parametros nominales) y el adaptador LoRA anade un numero reducido de parametros entrenables; el repo ocupa 3.9 GB en safetensors.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano nominal del base (2B), cabria esperar ejecucion en GPU consumer de gama media-alta, pero no hay datos confirmados en la ficha.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint; al ser un adaptador LoRA, requeriria cargarse junto al base Qwen/Qwen3.5-2B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-bjn DPO, Qwen3.5-2B) | Adaptador LoRA sobre base 2B (total no verificado) | `max_length` de entrenamiento 3072; contexto oficial no disponible | bjn 0.3821, en 0.7998 (scorer `numeric_match_locale`) | MIT | Hugging Face, 70 descargas, 0 likes |
| Qwen/Qwen3.5-2B (base) | 2B nominales | No disponible en la informacion proporcionada | bjn 0.3450, en 0.7908 (mismo split) | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores de la serie `s01c_language_medium` | Adaptadores LoRA sobre el mismo base | No disponible | No disponible | MIT (segun este checkpoint) | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (por ejemplo, otros modelos ajustados para lenguas indigenas de Indonesia), por lo que la comparativa se limita al base y a la propia serie del estudio.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica explicitamente que el LID esta por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos de preferencias en banjar no esta garantizada.
- El dataset de preferencias es pequeno (422 filas, cobertura 0.422) y el delta de mejora en bjn es modesto (+3,71 puntos), con intervalos de confianza amplios (0.356-0.409); no debe asumirse generalizacion fuera del split evaluado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 2B y un ajuste sobre datos sinteticos de razonamiento matematico, es esperable que persistan errores de calculo fuera del dominio GSM8K.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el uso queda sujeto a la licencia del modelo base Qwen/Qwen3.5-2B, no documentada en esta ficha.
- El recuento de parametros del repo no esta verificado y no debe utilizarse para estimar VRAM ni tamano de pesos.
- Es un artefacto de investigacion (tags `research`, `low-resource`, `preference-tuning`): no hay evidencia de validacion en produccion, ni de soporte de tool calling, agentes o modo de razonamiento.
- La evaluacion se limita a dos splits (bjn y en) con un unico scorer (`numeric_match_locale`); no hay datos de MMLU, HumanEval u otros benchmarks que permitan valorar capacidades generales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencias: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Evaluacion bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
