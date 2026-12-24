# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino mediante LoRA y SFT con refuerzo (RFT-SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti como parte de un estudio de *preference tuning* nativo en lenguas de bajos recursos. El foco del trabajo es el idioma sundanés (código ISO `su`), aplicado a la tarea de razonamiento aritmético del benchmark GSM8K.

El modelo esta pensado como artefacto de investigacion mas que como un sistema listo para produccion. Su interes radica en que demuestra una mejora medible en precision sobre el base en sundanés (+2,96 puntos porcentuales en la condicion nativa y +5,84 en la re-instanciacion pro1), a costa de una leve regresion en ingles (-1,82 puntos), lo que ilustra el clasico *trade-off* de olvido catastrofico controlado en estudios de adaptacion linguistica.

El repositorio ocupa 3,9 GB, esta etiquetado como `text-generation` con soporte de `transformers` y `safetensors`, y se distribuye bajo licencia MIT. No se dispone de informacion sobre la arquitectura interna, la longitud de contexto ni los parametros activos del modelo base mas alla de lo que indica el identificador (`Qwen3.5-2B`), por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B modificado con adaptadores LoRA (configuracion de target modules en `q_proj`, `o_proj`, `gate_proj`, `down_proj`, `k_proj`, `out_proj`, `in_proj_qkv`, `up_proj`, `in_proj_b`, `in_proj_a`, `in_proj_z`, `v_proj`); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indica formato `safetensors` en el repo) |
| Idiomas soportados | Sundanes (`su`) como idioma objetivo; ingles como idioma de regresion. Lista completa de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca `transformers`) |
| Tamano del repositorio | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de ajuste | sanggusti/gsm8k-su-rft (390 filas, revision `aea949aa550a4a515552406caf98c40807848b02`) |
| Metodo | RFT-SFT (refinement fine-tuning + supervised fine-tuning) con LoRA |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA de `Qwen/Qwen3.5-2B`, entrenado con la tecnica RFT-SFT (refinement fine-tuning seguido de supervised fine-tuning) sobre el dataset `sanggusti/gsm8k-su-rft` de 390 filas. Los hiperparametros documentados incluyen `lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05`, `batch_size=4`, `learning_rate=0,0002` con scheduler coseno (`scheduler_num_cycles=0,5`), `warmup_ratio=0,03`, `max_grad_norm=1,0`, `weight_decay=0,0`, 3 epocas y `all-linear` como modulos entrenables, con target modules que cubren las proyecciones de atencion, MLP y las proyecciones `in_proj_*` típicas de la atencion lineal.

La evaluacion se realizo con el scorer `numeric_match_locale`, decodificacion a temperatura 0,0 y un maximo de 2048 tokens. Los intervalos de confianza son Wilson al 95 % y la referencia base es el mismo checkpoint base evaluado sobre el mismo split. El checkpoint corresponde a la configuracion de serie `s01b_language_medium`, semilla 22, dentro de un estudio de *native preference tuning*. No se documentan en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las 390 filas indicadas.

## Capacidades

- Generacion de texto en sundanés y en ingles, orientada a tareas de razonamiento aritmetico (GSM8K).
- Resolucion de problemas matematicos de tipo GSM8K mediante el scorer `numeric_match_locale`.
- Adaptacion linguistica de bajos recursos: el ajuste mejora el rendimiento en `su` respecto al base.
- Soporte de `transformers` y `safetensors` para carga directa en pipelines de Hugging Face.
- Etiquetado como `conversational`, lo que sugiere uso en formato de dialogo, aunque no se detallan plantillas de chat ni soporte de tool calling.
- Capacidad de agente y multi-step reasoning: no disponible.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion academica sobre adaptacion linguistica de bajos recursos: el checkpoint permite reproducir y comparar el efecto de RFT-SFT frente al base en sundanés, con metricas registradas y semilla fijada.
- Estudio de olvido catastrofico: comparando la regresion en ingles (-1,82 puntos) frente a la mejora en sundanés, se puede cuantificar el coste de adaptacion y disenar estrategias de mitigacion.
- Evaluacion de tecnicas de preferencia y refinamiento (RFT): util como pieza de referencia en estudios de RLHF, DPO o SFT sobre modelos de 2B parametros.
- Prototipado de razonamiento aritmetico en sundanés: base para construir demos o benchmarks locales con datos GSM8K traducidos.
- Desarrollo de datasets de evaluacion: el checkpoint puede usarse como baseline en la generacion de nuevas particiones `gsm8k-su` y `gsm8k-su-pro1`.
- Investigacion sobre LoRA y modulos `in_proj_*`: util para comparar la eficacia de target modules ampliados (incluyendo proyecciones de atencion lineal) en modelos pequenos.
- Reproduccion de resultados de paper o estudio: la documentacion de hiperparametros y revisones de dataset permite replicar el experimento con semilla 22.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (scorer `numeric_match_locale`, temperatura 0,0, maximo 2048 tokens; intervalos Wilson al 95 %; `n=1319` en todos los casos):

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7726 [0,749; 0,794] | 1319 | 0,7908 | -1,82 |
| su | Nativa (idioma de entrenamiento y evaluacion coinciden) | 0,2737 [0,250; 0,298] | 1319 | 0,2441 | +2,96 |
| su (pro1) | Nativa sobre la re-instanciacion pro1 | 0,2684 [0,245; 0,293] | 1319 | 0,2100 | +5,84 |

No se han publicado mas resultados de benchmarks (MMLU, HumanEval, GSM8K estandar u otros) en la informacion disponible.

## Requisitos de hardware

- No se dispone de estimaciones oficiales de VRAM en la informacion proporcionada; el tamano del repo (3,9 GB) es la unica referencia de volumen de pesos y no debe interpretarse como VRAM necesaria.
- GPU recomendadas: no disponible. El modelo base tiene 2B parametros y esta etiquetado para `transformers`, por lo que en la practica cabe en GPU consumer, pero no se documenta una recomendacion especifica.
- Opciones de despliegue: carga via `transformers` (formato `safetensors`). No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de modelos comparables (mismos parametros o misma tarea) en la informacion proporcionada mas alla de la referencia al modelo base `Qwen/Qwen3.5-2B` en la tabla de evaluacion. Por tanto:

| Modelo | Parametros | Contexto | Rendimiento en su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01b_qwen35-2b-sft-r2 (este) | No disponible (base 2B) | No disponible | 0,2737 en `su` | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2441 en `su` | No disponible | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta validado para produccion.
- Riesgo de alucinacion elevado en tareas abiertas: no se documentan evaluaciones fuera de GSM8K y el scorer `numeric_match_locale` solo valida coincidencia numerica.
- Regresion en ingles: -1,82 puntos porcentuales respecto al base, lo que indica olvido catastrofico parcial; no debe desplegarse en flujos que requieran rendimiento generalista.
- Cobertura limitada de idiomas: solo se declara `su` (sundanes) en la model card; la lista completa de idiomas no esta disponible y no se garantiza calidad en otras lenguas de bajos recursos.
- Licencia MIT sin restricciones explicitas adicionales documentadas, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir tamano de pesos, VRAM ni rendimiento.
- No se documentan longitudes de contexto ni comportamiento con prompts largos, por lo que no es adecuado para escenarios que dependan de ventanas de contexto extendidas.
- No hay informacion sobre sesgos especificos, plantilla de prompt o comportamiento en tool calling y modos de agente; no asumir estas capacidades.
- La evaluacion se limita a GSM8K (traducido); la generalizacion a otras tareas matematicas o de razonamiento no esta demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Conjunto de evaluacion en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Conjunto de evaluacion pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
- Conjunto de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
