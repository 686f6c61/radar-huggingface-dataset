# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino por preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio denominado "native-preference-tuning" (configuración `s01c_language_medium`) cuyo objetivo es evaluar si el ajuste fino con KTO sobre un conjunto de pares de respuestas en idioma min (una lengua regional de Indonesia) mejora el rendimiento aritmético en ese idioma sin degradar demasiado el rendimiento en inglés.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint completo en formato safetensors para `transformers`, con un tamaño de repositorio de 3,9 GB. Su relevancia es fundamentalmente investigadora: documenta el efecto de un ajuste KTO de bajo rango (r=16, alpha=32) sobre un modelo de 2B con un dataset muy pequeño (329 filas) y muestra una mejora de +4,25 puntos en exactitud sobre GSM8K en min frente a una caída de -2,20 puntos en GSM8K en inglés.

No es un modelo de propósito general ni un lanzamiento oficial de Qwen; es un artefacto de investigación con fines de reproducibilidad y estudio de técnicas de preferencia en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) |
| Parametros totales | No disponible de forma verificada (el recuento del Hub no esta verificado; el modelo base se denomina 2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | `min` (declarado en la model card); el modelo base Qwen soporta multilingue, pero no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con KTO (Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`. Se emplea LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos (incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones internas `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El entrenamiento se realizo durante 3 epocas con `learning_rate` 5e-06, `batch_size` 4 (2 por dispositivo con acumulacion de 2), `beta` 0,1, `max_length` 3072, scheduler coseno con `warmup_ratio` 0,03 y `weight_decay` 0,0. Se activo `train_on_inputs=True`.

El dataset de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188...`), con 329 filas y una cobertura de 0,329. La evaluacion se realizo con el scorer `numeric_match_locale` a temperatura 0,0 y un maximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. El checkpoint se identifica con la semilla 55.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K, con enfasis en el idioma min.
- Razonamiento numerico de varios pasos dentro de un contexto de hasta 3072 tokens durante el ajuste.
- Capacidades heredadas del modelo base `Qwen/Qwen3.5-2B` (generacion de texto conversacional, instrucciones), aunque no estan documentadas de forma especifica para este checkpoint.
- Soporte conversacional segun los tags (`conversational`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue: el idioma objetivo del ajuste es `min`; el modelo base Qwen es multilingue, pero no se detalla la cobertura.

## Casos de uso

- Investigacion sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de KTO con LoRA de bajo rango sobre un modelo de 2B, dado que el estudio documenta configuracion, semilla y dataset exactos.
- Evaluacion comparativa de regresion multilingue: util para medir el compromiso entre mejora en `min` (+4,25 puntos en GSM8K-min) y perdida en ingles (-2,20 puntos), como referencia en estudios de olvido catastrofico.
- Reproduccion de experimentos academicos: la model card incluye rutas de configuracion (`configs/series/s01c_language_medium.yaml`), revisiones de dataset y exports de evaluacion, lo que facilita replicar el pipeline.
- Generacion de respuestas aritmeticas en min: para prototipos de tutoria o asistencia en matematicas basicas en ese idioma, aceptando las limitaciones de exactitud (32 % en GSM8K-min).
- Base para ajustes posteriores: al ser un checkpoint de 2B con licencia MIT, puede servir como punto de partida para experimentos adicionales de fine-tuning en lenguas regionales de Indonesia.
- Analisis de tecnicas de preferencia: comparar KTO frente a otros metodos (DPO, ORPO) sobre el mismo dataset y modelo base en el marco del estudio `native-preference-tuning`.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7688 [0,745; 0,791] | 1319 | 0,7908 | -2,20 |
| min | Checkpoint KTO nativo | 0,3199 [0,295; 0,346] | 1319 | 0,2775 | +4,25 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base se denomina 2B y el repositorio ocupa 3,9 GB en safetensors, pero el recuento de parametros del Hub no esta verificado y no se deben inferir tamanos de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible. Para un modelo de la categoria 2B en precision completa o bf16, cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100), pero esto no esta confirmado por la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion, no documentada.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5` | Base 2B (no verificado) | No disponible (max_length 3072 en entrenamiento) | 0,3199 (n=1319) | MIT | Hugging Face (92 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | 0,2775 (n=1319) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | Base 2B | No disponible | No disponible | MIT (presumible) | No disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, Llama, Gemma o Mistral de tamano similar) evaluados en GSM8K-min en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Exactitud baja en la tarea objetivo: 0,3199 en GSM8K-min, insuficiente para uso fiable en matematicas.
- Regresion en ingles: -2,20 puntos en GSM8K-en respecto al modelo base, indicativo de olvido catastrofico parcial.
- Dataset de entrenamiento muy pequeno: 329 filas con cobertura 0,329, lo que limita la generalizacion.
- Sesgos conocidos: no documentados; al derivar de Qwen, hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: no evaluado de forma especifica; en tareas aritmeticas el riesgo es alto dado el nivel de exactitud.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen puede tener sus propias condiciones que no se detallan en la informacion disponible.
- Idiomas: solo se declara `min`; el rendimiento en otros idiomas no esta documentado salvo la evaluacion en ingles.
- Parametros y VRAM no verificados: el recuento de parametros del Hub no esta verificado; no se deben inferir tamanos de pesos ni requisitos de memoria a partir de el.
- Cobertura de evaluacion limitada: solo GSM8K en y min; sin MMLU, HumanEval ni otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
