# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste por preferencias nativo en el que se entrena con el idioma `bjn` (banjar, una lengua de Indonesia) usando pares de preferencia derivados de GSM8K, el conjunto de problemas aritmeticos de primaria.

El modelo se distribuye como un adaptador LoRA fusionado o cargable sobre el base, con licencia MIT, y su proposito es mejorar el razonamiento numerico en un idioma de bajos recursos sin degradar el rendimiento en ingles. Segun la evaluacion del autor, el checkpoint sube la precision en `bjn` de 0,3450 a 0,4352 (+9,02 puntos) y mantiene una mejora ligera en ingles (0,8135 frente a 0,7908 del base).

Su relevancia es metodologica: documenta de forma reproducible (semillas, hiperparametros, revisiones de dataset y evaluacion con intervalos de Wilson) como aplicar KTO con LoRA a un modelo de 2B para lenguas poco representadas, un caso cada vez mas frecuente en investigacion de IA abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (derivado de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el modelo base se denomina 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `bjn` (banjar) como idioma de entrenamiento; evaluado tambien en ingles (`en`). El tag de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de texto de la familia Qwen 3.5, y se ajusta mediante KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares emparejados. El ajuste se realiza con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los modulos lineales, con `target_modules` que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_*`/`out_proj`, lo que sugiere atencion lineal o hibrida en el base.

El dataset de entrenamiento es `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con 422 filas y cobertura 0,422. Hiperparametros destacados: `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, `learning_rate=5e-06`, `beta=0.1`, `loss_type=kto`, `n_epochs=3`, `max_length=3072`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `train_on_inputs=True`, semilla 22. No se documenta RLHF adicional, DPO ni datos de vision o audio.

## Capacidades

- Generacion de texto conversacional en formato de chat (`conversational`).
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, con evaluacion especifica en `bjn` e ingles.
- Ajuste por preferencias orientado a mejorar la calidad de respuesta en un idioma de bajos recursos.
- Capacidad multilingue limitada: entrenamiento en `bjn` y evaluacion de regresion en `en`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- No se documenta decodificacion especulativa ni otras optimizaciones de inferencia.

## Casos de uso

- Investigacion reproducible en ajuste por preferencias: el checkpoint sirve como referencia para replicar KTO con LoRA sobre un modelo de 2B usando una semilla y una configuracion concretas (`s01c_language_medium`, seed 22).
- Razonamiento aritmetico en banjar: para tareas educativas o de evaluacion en las que se plantean problemas de matematicas elementales en `bjn`, el modelo mejora la precision respecto al base en +9,02 puntos sobre 1319 ejemplos.
- Estudio de transferencia entre idiomas: permite medir si el ajuste en `bjn` degrada o mejora el rendimiento en ingles; la evaluacion reporta +2,27 puntos en `en` frente al base.
- Generacion de texto en entornos de bajos recursos: con 2B de parametros y pesos safetensors de 3,9 GB en el repositorio, es viable en hardware modesto para prototipos.
- Base para comparativas de metodos de preferencias: al fijar dataset, revision, hiperparametros y evaluacion con intervalos de Wilson, se puede contrastar KTO frente a otras variantes en el mismo estudio.
- Filtrado o anotacion asistida de respuestas numericas: el scorer `numeric_match_locale` y la evaluacion con temperatura 0,0 y 2048 tokens maximos permiten usar el modelo como generador determinista en pipelines de validacion.

## Benchmarks y rendimiento

Evaluacion reportada por el autor con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048 e intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | checkpoint KTO nativo | 0,4352 [0,409; 0,462] | 1319 | 0,3450 | +9,02 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | regresion en ingles, checkpoint KTO | 0,8135 [0,792; 0,834] | 1319 | 0,7908 | +2,27 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K completo ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parametros del Hub no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. El repositorio ocupa 3,9 GB en safetensors.
- GPU recomendadas: no disponibles. Con un modelo base de 2B, cabria esperar ejecucion en GPU consumer de gama media-alta, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2`) | No disponible (base 2B) | No disponible (entrenamiento 3072) | bjn 0,4352; en 0,8135 | MIT | Hugging Face, 62 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | bjn 0,3450; en 0,7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoria (ajuste KTO de modelos 2B para lenguas de bajos recursos).

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y un LID (language identification) por debajo del umbral de 0,90.
- El dataset de entrenamiento es pequeno (422 filas, cobertura 0,422), lo que limita la generalizacion.
- Riesgo de alucinacion no cuantificado; la evaluacion se limita a coincidencia numerica en GSM8K.
- Precision en `bjn` de 0,4352: mas de la mitad de los ejemplos evaluados no se resuelven correctamente.
- No hay datos de sesgos, toxicidad ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de produccion.
- El recuento de parametros del Hub no esta verificado; no debe usarse para estimar VRAM.
- No se documentan cuantizaciones alternativas ni soporte de tool calling, agentes o vision.
- Uso previsto de investigacion (`research`); no hay evidencia de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
