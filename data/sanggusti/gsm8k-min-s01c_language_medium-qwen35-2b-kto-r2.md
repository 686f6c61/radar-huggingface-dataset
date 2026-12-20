# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas sobre idiomas de bajos recursos, en concreto el idioma min (minangkabau, etiquetado como `min` en la model card y como `indonesian-languages` en los tags). El adaptador se ha entrenado sobre un conjunto de 329 pares de preferencia del dataset `sanggusti/gsm8k-min-rft-pairs`, orientado a tareas de razonamiento aritmetico del estilo GSM8K.

El modelo es relevante por su caracter de artefacto de investigacion reproducible: documenta hiperparametros completos (LoRA con rango 16, alpha 32, KTO con beta 0.1, 3 epocas, learning rate 5e-6, longitud maxima 3072), revisiones exactas de datasets y evaluaciones con intervalos de confianza de Wilson. Su objetivo no es competir en rendimiento generalista, sino medir si el ajuste por preferencias en un idioma de bajos recursos mejora la precision nativa sin degradar en exceso el rendimiento en ingles.

Los resultados reportados muestran una mejora de +5.99 puntos en la evaluacion nativa en min (de 0.2775 a 0.3374 sobre 1319 ejemplos) a costa de una caida de -1.74 puntos en la regresion en ingles (de 0.7908 a 0.7733). El repo ocupa 3.9 GB y se distribuye en formato safetensors compatible con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B; ajuste mediante adaptador LoRA sobre modulos lineales) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_length` de 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) segun la model card; tags adicionales `indonesian-languages`; evaluacion tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`, pipeline `text-generation`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de 2 mil millones de parametros. Sobre el se aplica un ajuste fino con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los modulos lineales, incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones especificas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere componentes de tipo SSM o hibridos en el modelo base. El metodo de optimizacion es KTO (`loss_type=kto`) con `beta=0.1`, sobre 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con cobertura declarada de 0.329.

Los hiperparametros de entrenamiento incluyen `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, `learning_rate=5e-6`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `n_epochs=3`, `max_grad_norm=1.0`, `weight_decay=0.0`, `scheduler_num_cycles=0.5`, `max_length=3072` y `train_on_inputs=True`. La semilla es 22 y la configuracion de serie es `s01c_language_medium`. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla del numero de filas.

## Capacidades

- Generacion de texto conversacional en el idioma `min` (minangkabau) y en ingles.
- Razonamiento aritmetico de tipo GSM8K, evaluado con el scorer `numeric_match_locale` (coincidencia numerica con localizacion).
- Ajuste por preferencias orientado a mejorar respuestas nativas en un idioma de bajos recursos.
- Capacidad multilingue limitada al par min-ingles segun la evaluacion reportada.
- Compatible con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ajuste fino con preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir el efecto de KTO sobre un idioma con pocos datos, gracias a la documentacion completa de hiperparametros, revisiones de dataset y semilla.
- Evaluacion de regresion multilingue: util para estudiar el compromiso entre mejora nativa (+5.99 puntos en min) y perdida en ingles (-1.74 puntos), un patron habitual al ajustar modelos multilingues con datos escasos.
- Reproduccion de experimentos academicos: la linea de linaje (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` seccion 3) permite replicar el entrenamiento y auditar los resultados.
- Generacion de respuestas en minangkabau para prototipos de asistencia conversacional: el modelo puede producir texto en `min` con un ajuste especifico que el base no tiene, aunque con precision limitada (0.3374 en la evaluacion nativa).
- Banco de pruebas para tecnicas de cuantizacion y despliegue: al ser un modelo de 2 mil millones de parametros con adaptador LoRA, es adecuado para validar pipelines de inferencia en `transformers` o servidores compatibles antes de escalar a modelos mayores.
- Estudio de alineacion con KTO: permite analizar como el parametro `beta` y el tipo de perdida KTO afectan a la calibracion de preferencias en un dominio acotado (razonamiento aritmetico GSM8K).

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7733 [0.750, 0.795] | 1319 | 0.7908 | -1.74 | `sanggusti/gsm8k-en@7b1298ef` |
| min | KTO nativo | 0.3374 [0.312, 0.363] | 1319 | 0.2775 | +5.99 | `sanggusti/gsm8k-min@d468efb6` |

Los intervalos son de Wilson al 95 %. El scorer empleado es `numeric_match_locale` con temperatura de decodificacion 0.0 y maximo de 2048 tokens. El delta se expresa en puntos de precision respecto al modelo base evaluado sobre la misma particion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo ocupa 3.9 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos a partir de ese dato.
- GPU recomendadas: no disponibles. Al tratarse de un modelo base de 2 mil millones de parametros con adaptador LoRA, es previsible que quepa en GPU de consumo, pero no hay datos confirmados en la ficha.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2` | No disponible (base Qwen3.5-2B) | No disponible | 0.3374 en min, 0.7733 en en (GSM8K) | MIT | Hugging Face, 104 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del modelo) | No disponible | 0.2775 en min, 0.7908 en en (GSM8K) | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (presumible, misma serie) | No disponible |

La comparativa se limita al modelo base y a la propia serie del estudio, ya que no se han proporcionado datos de modelos alternativos de la misma categoria (ajuste por preferencias en idiomas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- Precision nativa baja: 0.3374 en la evaluacion en min, lo que limita su uso en produccion para tareas de razonamiento aritmetico en ese idioma.
- Regresion en ingles: el ajuste degrada el rendimiento en ingles en 1.74 puntos, un compromiso relevante si se usa en contextos multilingues.
- Datos de entrenamiento escasos: solo 329 filas con cobertura 0.329, lo que aumenta el riesgo de sobreajuste y de sesgos derivados de una muestra pequena.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Cobertura linguistica limitada: no hay datos sobre idiomas distintos de `min` y `en`.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que no se detallan en la informacion proporcionada y que conviene verificar antes de uso comercial.
- Sin datos de cuantizacion, contexto maximo efectivo ni latencia: no se recomienda su despliegue en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`)
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef`
- Dataset de evaluacion en min: `sanggusti/gsm8k-min@d468efb6`
