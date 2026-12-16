# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste nativo de preferencias (configuracion `s01c_language_medium`, semilla 66). El objetivo concreto es mejorar el razonamiento aritmetico en sundanes (`su`), un idioma de bajos recursos, sobre el conjunto de datos GSM8K traducido a ese idioma.

El modelo se entrena con LoRA (`r=16`, `alpha=32`, `dropout=0.05`, todos los modulos lineales) sobre 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs`, con `max_length` de 3072 tokens, 3 epocas y tasa de aprendizaje 5e-06. El resultado es un artefacto de investigacion que mejora la precision en sundanes en +4,93 puntos (de 0,2441 a 0,2934) y en ingles en +2,12 puntos (de 0,7908 a 0,8120), medido con el scorer `numeric_match_locale`.

Su relevancia es metodologica: documenta de forma reproducible como el DPO sobre un modelo de 2B afecta al rendimiento en un idioma de bajos recursos y si produce regresion en el idioma dominante de entrenamiento. El repo ocupa 3,9 GB en formato safetensors y usa la arquitectura `qwen3_5_text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, segun la libreria y tags del repo) |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible como spec del modelo; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | sundanes (`su`) como idioma objetivo de entrenamiento; ingles evaluado como regresion |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |
| Tamano del repo | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Metodo de ajuste | DPO con perdida sigmoide, LoRA (`r=16`, `alpha=32`, `dropout=0.05`, `all-linear`) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Dataset de entrenamiento | `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0...`, 345 filas) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino por preferencias con DPO de perdida sigmoide (`beta=0.1`), mediante adaptadores LoRA sobre todos los modulos lineales del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). La presencia de modulos `in_proj_*` sugiere componentes de atencion lineal o hibridos en el modelo base, aunque la model card no detalla la arquitectura interna.

El entrenamiento usa 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs` (cobertura 0,345), con `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, 3 epocas, `learning_rate=5e-06`, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `truncation_mode=keep_end` y `train_on_inputs=True`. No se menciona RLHF adicional ni datos de vision o audio. La evaluacion se realiza con temperatura 0,0, `max_tokens=2048` e intervalos de Wilson al 95 %.

## Capacidades

- Generacion de texto y razonamiento aritmetico orientado a problemas de tipo GSM8K.
- Resolucion de problemas matematicos de varios pasos en sundanes y en ingles.
- Ajuste por preferencias para alinear respuestas en el idioma objetivo (`su`).
- Capacidad multilingue limitada: el entrenamiento se centra en `su`, con ingles como idioma de control/regresion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- No se documentan capacidades de codigo mas alla de las heredadas del modelo base, que no se detallan en la informacion disponible.

## Casos de uso

- Investigacion en ajuste de preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 66, configuracion `s01c_language_medium`) para medir el efecto del DPO sigmoide sobre GSM8K en sundanes.
- Evaluacion de regresion multilingue: permite comprobar si el ajuste en `su` degrada el rendimiento en ingles (aqui se observa una mejora de +2,12 puntos, no una regresion), util para disenar protocolos de control en estudios de alineacion.
- Generacion de soluciones aritmeticas en sundanes para conjuntos educativos: el modelo puede producir respuestas paso a paso a problemas de primaria en `su`, aunque con precision limitada (0,2934).
- Estudio de tecnicas LoRA en modelos de 2B: los hiperparametros documentados (`r=16`, `alpha=32`, `all-linear`) permiten replicar el experimento y comparar con otras configuraciones de la serie `s01c`.
- Base para ajustes posteriores en sundanes: al estar en safetensors y con licencia MIT, puede servir de punto de partida para SFT o RL adicional en tareas distintas de GSM8K.
- Analisis de calibracion y truncacion: con `max_length=3072` y `truncation_mode=keep_end`, es util para estudiar el impacto de la longitud de contexto en tareas de razonamiento largo.
- Benchmarking de scorers: el uso de `numeric_match_locale` con intervalos de Wilson lo hace adecuado como caso de prueba para validar pipelines de evaluacion en idiomas no latinos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8120 [0,790; 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0,2934 [0,269; 0,319] | 1319 | 0,2441 | +4,93 | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y no debe inferirse del tamano del repo (3,9 GB en safetensors). Como referencia cualitativa, el nombre del checkpoint indica un modelo base de 2B, pero no se ofrece cifra de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: la model card indica `transformers` como libreria; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota: al publicarse solo pesos safetensors sin cuantizar, el despliegue en GPU de consumo requeriria cuantizacion adicional no incluida en el repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6` | no disponible (base 2B) | no disponible (entrenamiento a 3072) | su: 0,2934; en: 0,8120 | MIT | Hugging Face, 52 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (modelo base) | no disponible en la informacion | no disponible | su: 0,2441; en: 0,7908 (referencia del estudio) | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c` | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks de terceros (Llama, Gemma, Mistral, etc.) en la informacion proporcionada para una comparativa externa.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Precision baja en sundanes: 0,2934 sobre GSM8K, insuficiente para uso en produccion sin verificacion humana.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo es un ajuste DPO sobre un base de 2B sin datos de calibracion.
- Limitaciones de contexto e idioma: el entrenamiento se hizo con `max_length=3072` y `truncation_mode=keep_end`; el soporte multilingue se limita a `su` e ingles en la evaluacion.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Recuento de parametros no verificado: no se debe inferir tamano de pesos ni VRAM a partir del tamano del repo.
- Dataset pequeno: 345 filas de preferencia, con cobertura 0,345, lo que limita la generalizacion.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
