# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8` es un adaptador LoRA de preferencias (DPO con funcion de perdida sigmoid) entrenado sobre el modelo base Qwen/Qwen3.5-2B por el autor `sanggusti`, dentro de un estudio de ajuste de preferencias nativo en lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en javanes (`jv`) sobre el conjunto GSM8K traducido a esa lengua, un escenario de baja disponibilidad de datos donde el modelo base obtiene una precision muy baja.

El checkpoint se entrena con pares de preferencia derivados de `sanggusti/gsm8k-jv-rft-pairs` (325 filas) y se evalua con el scorer `numeric_match_locale` a temperatura 0.0. En el split de evaluacion javanes de 1319 ejemplos, el adaptador sube la precision de 0.2350 a 0.2775 (+4.25 puntos), mientras mantiene y ligeramente mejora el rendimiento en ingles (0.7908 a 0.8067, +1.59 puntos). Es, por tanto, una pieza de investigacion reproducible mas que un modelo listo para produccion.

Su relevancia reside en que documenta de forma completa hiperparametros, revisiones de datos, condiciones de evaluacion e intervalos de confianza Wilson del 95 %, lo que permite auditar el efecto del ajuste de preferencias en un idioma de bajos recursos sin degradar la capacidad del modelo base en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-2B (tipo de modelo declarado: `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado y no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible como contexto nativo del modelo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors del adaptador; no se publican versiones cuantizadas) |
| Idiomas soportados | Javanes (`jv`) como lengua de entrenamiento; evaluacion de regresion en ingles (`en`); el modelo base Qwen/Qwen3.5-2B hereda su cobertura multilingue, no detallada en la ficha |
| Licencia | MIT |
| Formato de pesos | Safetensors (transformers), adaptador LoRA; tamano del repo 3.9 GB |
| Biblioteca | transformers |
| Metodo de ajuste | DPO sigmoid (`beta` = 0.1), LoRA `r` = 16, `lora_alpha` = 32, `lora_dropout` = 0.05 |
| Modulos con LoRA | all-linear (`out_proj`, `in_proj_z`, `in_proj_a`, `q_proj`, `k_proj`, `in_proj_qkv`, `in_proj_b`, `o_proj`, `v_proj`, `gate_proj`, `down_proj`, `up_proj`) |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft-pairs`, revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, 325 filas |
| Semilla | 88 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre el modelo base Qwen/Qwen3.5-2B, entrenado con DPO de perdida sigmoid. La lista de modulos objetivo incluye proyecciones lineales de atencion y de capas recurrentes/SSM-style (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), ademas de las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`), lo que indica que el adaptador cubre tanto bloques de atencion como bloques lineales del backbone del modelo base.

El entrenamiento usa 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs` durante 3 epocas, con `learning_rate` = 5e-06, `batch_size` = 4, `gradient_accumulation_steps` = 4, `per_device_batch_size` = 1, `max_length` = 3072, `truncation_mode` = `keep_end`, `warmup_ratio` = 0.03, `weight_decay` = 0.0, `max_grad_norm` = 1.0 y scheduler coseno con `scheduler_num_cycles` = 0.5 y `min_lr_ratio` = 0.0. Destaca `train_on_inputs` = True, por lo que la perdida incluye tambien los tokens de entrada. No se menciona RLHF con recompensa externa ni decodificacion especulativa; el unico proceso de alineamiento declarado es DPO sigmoid.

## Capacidades

- Generacion de texto conversacional en javanes (`jv`) y en ingles (`en`), heredada del base Qwen/Qwen3.5-2B.
- Resolucion de problemas matematicos de tipo GSM8K (aritmetica de varios pasos) en javanes e ingles, evaluada con el scorer `numeric_match_locale`.
- Ajuste por preferencias (preference tuning) para alinear las respuestas del modelo base en razonamiento numerico en un idioma de bajos recursos.
- Herencia de todas las capacidades textuales del modelo base Qwen3.5-2B, no detalladas en la ficha (no se documenta tool calling, function calling ni modo agente).
- No se documenta soporte de vision, audio ni modo de razonamiento extragenerativo.
- Capacidad multilingue del base: el checkpoint solo se evalua en javanes e ingles; no hay evidencia de otros idiomas.

## Casos de uso

- Investigacion de preferencias en lenguas de bajos recursos: usar el checkpoint como punto de control reproducible (con datos, revisiones e hiperparametros fijados) para estudiar el efecto de DPO sigmoid sobre inteligencia aritmetica en javanes frente al base.
- Estudio de regresion cross-lingue: comparar el rendimiento en ingles (0.8067) frente al base (0.7908) para medir catastrofic forgetting tras el ajuste en javanes con un split de 1319 ejemplos.
- Base para palear datos de preferencia en javanes: servir como teacher o modelo de referencia para generar y filtrar pares de preferencia de mayor calidad en problemas de matematicas.
- Prototipado de tutoria matematica en javanes: el adaptador sube 4.25 puntos sobre el base en GSM8K-jv, util como demostracion de refer en demos de investigacion controladas, no para produccion.
- Evaluacion de metodologias de ajuste (LoRA + DPO sigmoid, `beta` = 0.1, `r` = 16) en modelos de 2B para comparar contra otras series del mismo estudio.
- Validacion de pipelines de evaluacion: la ficha pincha dataset de eval (`sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-en@675872dd`) y detalles de decodificacion (temperatura 0.0, max tokens 2048, intervalos Wilson 95 %), por lo que sirve de fixture en tests de regresion.
- Fine-tuning adicional: al ser un LoRA entrenado con `max_length` = 3072, se puede continuar el entrenamiento o fusionar con el base para otras tareas de javanes con mineria manual reducida.

## Benchmarks y rendimiento

Evaluacion reportada por el autor con scorer `numeric_match_locale` (primary), temperatura 0.0 y max tokens 2048. Intervalos de confianza Wilson del 95 %. Delta medido en puntos de precision respecto al base fijado evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8067 [0.784, 0.827] | 1319 | 0.7908 | +1.59 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DPO-sigmoid nativo | 0.2775 [0.254, 0.302] | 1319 | 0.2350 | +4.25 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato especifico; el checkpoint es un adaptador LoRA sobre Qwen/Qwen3.5-2B y el repo ocupa 3.9 GB en safetensors, por lo que la VRAM depende del base y de la cuantizacion elegida (no documentadas).
- GPU recomendadas: no disponibles en la informacion proporcionada; el base de 2B es compatible con GPU de consumo, pero el adaptador no publica mediciones.
- Cabe en GPU consumer: no disponible (no se han publicado mediciones).
- Opciones de despliegue: `transformers` con el adaptador sobre `Qwen/Qwen3.5-2B`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.
- Nota: el contexto de entrenamiento (`max_length` = 3072) no equivale necesariamente al contexto nativo del modelo base; no se publica esta ultima cifra.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; el checkpoint pertenece a una serie propia del autor (`s01c_language_medium`) y no se listan alternativas.

| Modelo | Parametros | Contexto | Precision GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DPO sigmoid, LoRA r16 sobre Qwen3.5-2B) | No disponible | No disponible (entrenamiento a 3072) | 0.2775 | MIT | Hugging Face |
| Base Qwen/Qwen3.5-2B (referencia del estudio) | No disponible | No disponible | 0.2350 | No detallada en la ficha | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia ficha indica "Research artifact; see the study reports for scope". No es un modelo listo para produccion.
- Precision baja en javanes: 0.2775 en GSM8K-jv, con el intervalo Wilson 95 % [0.254, 0.302]. Todavia falla en la mayoria de los problemas.
- Riesgo de alucinacion en razonamiento aritmetico elevado, coherente con la precision reportada.
- Entrenamiento con solo 325 pares de preferencia y 3 epocas, con `train_on_inputs` = True: riesgo de sobreajuste y de deriva estilistica en el idioma de destino.
- Sin evaluacion de otros idiomas distintos de javanes e ingles; su uso en castellano u otras lenguas no esta respaldado por datos.
- La licencia MIT cubre el artefacto, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia, no detallada en esta ficha; hay que verificar el uso comercial del checkpooint fusionado con el base.
- El recuento de parametros del Hub no esta verificado; no debe usarse para dimensionar VRAM.
- No hay informacion sobre tool calling, function calling, modo agente ni contexto nativo; no se debe asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8
- Dataset de pares de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluacion javanes: `sanggusti/gsm8k-jv@2b92d78b`
- Dataset de evaluacion ingles: `sanggusti/gsm8k-en@675872dd`
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
