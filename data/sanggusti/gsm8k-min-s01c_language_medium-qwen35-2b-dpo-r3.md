# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativas denominado `s01c_language_medium`, orientado a mejorar el razonamiento aritmetico en minangkabau (`min`), una lengua regional de Indonesia con muy pocos recursos digitales.

El modelo se entrena con el dataset `sanggusti/gsm8k-min-rft-pairs` (329 filas, revision fijada) mediante LoRA con rango 16 y `all-linear` como modulos entrenables, sobre el benchmark GSM8K traducido al minangkabau. El resultado es un adaptador de investigacion que mejora la precision nativa en minangkabau en +4,40 puntos porcentuales respecto al base (de 0,2775 a 0,3215) sin degradar el rendimiento en ingles (+0,61 puntos, de 0,7908 a 0,7968).

Su relevancia es metodologica mas que de producto: documenta de forma reproducible un pipeline de DPO para lenguas de bajos recursos, con hiperparametros, revisiones de datos y evaluaciones con intervalos de confianza de Wilson. No es un modelo listo para produccion general, sino un artefacto de investigacion con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano del repo: 3,9 GB) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con pipeline `text-generation`. El ajuste se realiza con DPO (Direct Preference Optimization) y funcion de perdida sigmoide (`loss_types: ['sigmoid']`, `beta: 0.1`), usando LoRA con `lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05` y modulos lineales completos. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones de atencion lineal (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), lo que indica que el base incorpora mecanismos de atencion lineal o hibrida.

El entrenamiento usa 3 epocas, `learning_rate: 5e-06`, `batch_size: 4` con `gradient_accumulation_steps: 4` y `per_device_batch_size: 1`, programador coseno con `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0` y `truncation_mode: keep_end`. La semilla es 33. Los datos provienen de `sanggusti/gsm8k-min-rft-pairs` en la revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y una cobertura de 0,329. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens maximos de generacion.

## Capacidades

- Generacion de texto conversacional en el dominio de problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos en minangkabau y en ingles.
- Ajuste por preferencias para alinear respuestas respecto a pares de preferencia del dataset de entrenamiento.
- Capacidad de seguir el formato de respuesta esperado por el scorer `numeric_match_locale`.
- Soporte multilingue limitado: minangkabau (objetivo) e ingles (evaluado como regresion).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en procesamiento de lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar DPO sobre minangkabau, con hiperparametros y revisiones de datos fijadas.
- Evaluacion comparativa de metodos de alineacion: permite contrastar DPO sigmoide frente a otras variantes (IPO, KTO, etc.) sobre el mismo split de GSM8K-min.
- Generacion de respuestas aritmeticas en minangkabau para construir datasets sinteticos de entrenamiento o aumentacion de datos.
- Regresion de capacidades en ingles: el checkpoint mantiene e incluso mejora ligeramente la precision en GSM8K-en (+0,61 puntos), por lo que puede usarse para validar que el ajuste en la lengua minoritaria no degrada el rendimiento general.
- Docencia y formacion: ejemplo practico de pipeline completo de DPO con LoRA, desde la seleccion de datos hasta la evaluacion con intervalos de Wilson.
- Linea base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores del mismo estudio (`s01c_language_medium`).

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7968 [0,774; 0,818] | 1319 | 0,7908 | +0,61 |
| min | Checkpoint nativo DPO sigmoide | 0,3215 [0,297; 0,347] | 1319 | 0,2775 | +4,40 |

Datos de evaluacion: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-min@d468efb6`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo ocupa 3,9 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp16) mas adaptador LoRA; el recuento de parametros no esta verificado y no debe inferirse de ese tamano.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de la clase 2B en bf16 suele caber en GPUs de 8-16 GB, pero este dato no esta documentado.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3` | No disponible (base Qwen3.5-2B) | No disponible (max_length de entrenamiento 3072) | DPO sigmoide + LoRA sobre Qwen3.5-2B, minangkabau | MIT | Hugging Face, 92 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | Modelo base multilingue | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | Variantes de semilla/metodo del mismo estudio | MIT (segun este repo) | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo la referencia base incluida en la tabla de evaluacion (0,7908 en GSM8K-en y 0,2775 en GSM8K-min).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Precision nativa baja en minangkabau (0,3215): aunque mejora al base, sigue lejos de ser fiable para uso real en tareas aritmeticas.
- Dataset de entrenamiento muy pequeno (329 filas, cobertura 0,329), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a la distribucion de GSM8K-min.
- Riesgo de alucinacion en respuestas numericas y en la cadena de razonamiento, especialmente fuera del dominio GSM8K.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de cualquier uso comercial.
- Idiomas: solo se documenta minangkabau e ingles; no hay garantias para otros idiomas.
- No se documentan cuantizaciones ni formatos de despliegue ligeros, lo que complica el uso en entornos con recursos limitados.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
