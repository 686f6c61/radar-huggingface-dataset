# sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1

## Resumen

`gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (SFT con LoRA) derivado del modelo base `Qwen/Qwen3.5-2B` de Qwen. Lo publica el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuracion de serie `s01m_language_medium`, semilla 11) orientado a investigacion sobre modelos de bajo coste computacional y lenguas de bajos recursos.

El ajuste se realiza sobre el dataset `sanggusti/gsm8k-en-rft` (914 filas, revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con metodo RFT-SFT (Rejection Fine-Tuning seguido de SFT) mediante adaptadores LoRA de rango 16 y `lora_alpha` 32 sobre todas las capas lineales. El idioma de entrenamiento declarado es ingles (`en`), aunque las etiquetas del repositorio mencionan tambien `indonesian-languages` como ambito del estudio.

Su relevancia es acotada: no es un modelo de proposito general ni un lanzamiento oficial, sino un checkpoint experimental sin evaluar (la propia model card indica explicitamente "unevaluated"). Resulta util como referencia metodologica para quien investigue pipelines de RFT-SFT con LoRA sobre modelos pequenos, o como punto de partida reproducible para experimentos de razonamiento matematico (GSM8K) en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) como idioma de entrenamiento declarado |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | `sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1` |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | RFT-SFT con LoRA (adaptador) |
| Dataset | `sanggusti/gsm8k-en-rft` (914 filas) |
| Tamano del repositorio | 7,7 GB |
| Descargas | 487 |
| Likes | 0 |
| Creado | 2026-12-05 |
| Actualizado | 2026-12-21 |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-2B`, del que no se detallan en la informacion disponible ni el numero de capas, ni la dimension de atencion, ni la longitud de contexto nativa. El ajuste se aplica como adaptador LoRA sobre dicho base, con los siguientes hiperparametros declarados en la model card:

| Hiperparametro | Valor |
|---|---|
| `lora_r` | 16 |
| `lora_alpha` | 32 |
| `lora_dropout` | 0.05 |
| Modulos entrenables | `all-linear` |
| `target_modules` | `in_proj_z`, `in_proj_qkv`, `q_proj`, `down_proj`, `in_proj_b`, `out_proj`, `k_proj`, `gate_proj`, `v_proj`, `up_proj`, `in_proj_a`, `o_proj` |
| `batch_size` | 4 |
| `learning_rate` | 0.0002 |
| `lr_scheduler_type` | cosine |
| `scheduler_num_cycles` | 0.5 |
| `warmup_ratio` | 0.03 |
| `n_epochs` | 3 |
| `max_grad_norm` | 1.0 |
| `min_lr_ratio` | 0.0 |
| `weight_decay` | 0.0 |
| `train_on_inputs` | True |

La presencia de modulos `in_proj_z`, `in_proj_qkv`, `in_proj_a` e `in_proj_b` en `target_modules` sugiere que la arquitectura del base incluye proyecciones de estado (posiblemente SSM o atencion lineal hibrida), pero la informacion disponible no confirma el tipo exacto de bloque. El metodo de entrenamiento es RFT-SFT: se parte de un dataset de rejection fine-tuning (`gsm8k-en-rft`) y se aplica SFT sobre el, sin que se documente en la ficha el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las 914 filas y la cobertura 0.914 indicadas.

No se documenta RLHF, DPO ni otras etapas de alineamiento adicionales. Tampoco se describen innovaciones tecnicas propias del checkpoint (decodificacion especulativa, atencion lineal, etc.) mas alla de las heredadas del base.

## Capacidades

- Generacion de texto autoregresiva en ingles, con foco en tareas de razonamiento matematico elemental (el dataset de entrenamiento es GSM8K en ingles).
- Razonamiento paso a paso: el entrenamiento con RFT-SFT sobre GSM8K favorece la generacion de cadenas de razonamiento antes de la respuesta final.
- Conversacion multi-turno: el repositorio incluye la etiqueta `conversational`, por lo que el formato de chat es compatible con plantillas conversacionales.
- Compatibilidad con `endpoints_compatible`, lo que indica que puede servirse mediante endpoints compatibles con la API de Hugging Face.
- Capacidades multilingues: limitadas al ingles declarado; las etiquetas mencionan `indonesian-languages` como ambito del estudio, pero no se confirma soporte efectivo en indonesio para este checkpoint concreto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion reproducible de RFT-SFT: el checkpoint sirve como punto de partida para replicar el pipeline de rejection fine-tuning seguido de SFT con LoRA sobre un modelo de 2B, comparando semillas y configuraciones de serie (`s01m_language_medium`, semilla 11).
- Evaluacion de tecnicas de ajuste eficiente en parametros: al usar LoRA de rango 16 sobre todas las capas lineales, es adecuado para estudiar el impacto de hiperparametros como `lora_alpha`, `lora_dropout` o `scheduler_num_cycles` en tareas de matematicas elementales.
- Prototipado de asistentes de resolucion de problemas de aritmetica en ingles: el ajuste sobre GSM8K permite generar soluciones paso a paso para problemas de primaria, util como base para demos o validaciones internas.
- Generacion de datos sinteticos de razonamiento: el modelo puede emplearse para producir cadenas de razonamiento candidatas que luego se filtren por exactitud, alimentando iteraciones posteriores de RFT.
- Experimentos academicos sobre lenguas de bajos recursos: las etiquetas `low-resource` e `indonesian-languages` indican que forma parte de un estudio mas amplio; puede usarse como linea base en comparaciones entre idiomas dentro de ese marco.
- Servicio ligero en entornos con recursos limitados: al derivar de un base de 2B y poder desplegarse con `transformers` o endpoints compatibles, es viable en GPU de consumo para inferencia de baja concurrencia en tareas acotadas de matematicas.
- Analisis de sensibilidad a la semilla: al existir checkpoints con distintas semillas dentro de la misma serie, permite medir la varianza de resultados entre ejecuciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint esta sin evaluar ("No evals of this checkpoint found in `logs/` (unevaluated)" y "matrix cells planned but never run"). No deben asumirse cifras de GSM8K, MMLU ni de ningun otro benchmark para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repositorio no esta confirmado y la ficha advierte de no inferir tamano de pesos ni VRAM a partir de el. Como referencia cualitativa, el modelo base declarado es `Qwen/Qwen3.5-2B`, pero no se proporcionan cifras de VRAM por cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamano real del base y de la cuantizacion elegida, ninguno de los cuales se documenta.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles con la API de Hugging Face (`endpoints_compatible`). No se listan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del checkpoint, por lo que la comparativa se limita a aspectos estructurales del base y del tipo de ajuste.

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1` | No disponible (base `Qwen/Qwen3.5-2B`) | No disponible | RFT-SFT con LoRA sobre GSM8K-en | MIT | Hugging Face (487 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del base) | No disponible | Sin ajuste | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la misma serie `s01m_language_medium` | No disponible | No disponible | RFT-SFT con LoRA, distintas semillas | MIT (segun este repo) | Hugging Face |

No se identifican en la informacion proporcionada otros modelos comparables de terceros con los que establecer una comparativa cuantitativa de rendimiento. Cualquier comparacion de benchmarks seria especulativa y no se incluye.

## Limitaciones y advertencias

- Checkpoint sin evaluar: la model card confirma que no existen evaluaciones registradas; no hay evidencia publicada de su rendimiento en GSM8K ni en otras tareas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre GSM8K en ingles, es esperable sesgo hacia problemas aritmeticos escolares y hacia el idioma ingles.
- Riesgo de alucinacion: no cuantificado; en tareas de razonamiento matematico, la generacion paso a paso puede producir cadenas plausibles pero incorrectas si el modelo no fue validado.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el idioma de entrenamiento declarado es unicamente ingles, pese a las etiquetas sobre indonesio.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse antes de redistribuir o comercializar.
- Caveat de produccion: el repositorio ocupa 7,7 GB y el recuento de parametros no esta verificado; conviene inspeccionar los pesos antes de planificar despliegues.
- Trazabilidad experimental: el checkpoint forma parte de un estudio con semilla fija (11) y configuracion concreta; los resultados no son necesariamente extrapolables a otras semillas o configuraciones.
- Uso previsto: etiquetado como `research`; no esta pensado como modelo de proposito general ni como sustituto de un asistente conversacional completo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
