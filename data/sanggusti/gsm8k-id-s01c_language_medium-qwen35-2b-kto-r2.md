# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino por preferencias nativas (configuración de serie `s01c_language_medium`), con el idioma de entrenamiento `id` (indonesio), el método KTO y la semilla 22. El objetivo declarado es mejorar el razonamiento aritmético en indonesio y en inglés sobre pares de respuestas generados a partir de GSM8K traducido.

El ajuste se realizó mediante LoRA (r=16, alpha=32, todos los módulos lineales) sobre el modelo base de 2B parámetros, con 388 filas del conjunto `sanggusti/gsm8k-id-rft-pairs` y 3 epochs, usando una tasa de aprendizaje de 5e-6, beta de KTO de 0.1 y longitud máxima de 3072 tokens. Según la evaluación del autor, el checkpoint mejora la precisión en `gsm8k-id` de 0.6619 a 0.6816 (+1.97 puntos) y en `gsm8k-en` de 0.7908 a 0.8044 (+1.36 puntos), con intervalos de confianza Wilson al 95% sobre 1319 ejemplos.

Es relevante como artefacto de investigación reproducible sobre técnicas de preferencia en entornos de bajos recursos lingüísticos, no como modelo de producción general. La etiqueta `research` y la propia model card ("Research artifact; see the study reports for scope") indican explícitamente su alcance acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen3.5-2B con adaptador LoRA (target_modules lineales: k_proj, q_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_*, out_proj); tipo exacto de la arquitectura del modelo base no disponible |
| Parametros totales | Modelo base de 2B segun el identificador `Qwen/Qwen3.5-2B`; contabilidad exacta de parametros del adaptador no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 3072 tokens durante entrenamiento (`max_length`); longitud nativa del modelo base no disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors sin cuantizar de forma explícita) |
| Idiomas soportados | Entrenamiento en `id` (indonesio) e inglés (evaluación); resto de idiomas del modelo base no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 3.9 GB |

## Arquitectura y entrenamiento

El modelo se construye como un ajuste LoRA sobre Qwen/Qwen3.5-2B (semilla 22), con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `lora_trainable_modules=all-linear`. Se aplica KTO (`loss_type=kto`, `beta=0.1`) con `learning_rate=5e-6`, `lr_scheduler_type=cosine`, `min_lr_ratio=0.0`, `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`. La configuración de lotes es `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, con `n_epochs=3` y `train_on_inputs=True`.

Los datos de entrenamiento proceden de `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), que contiene 388 filas con cobertura 0.388, es decir, pares de respuestas de tipo preferencia generados a partir de GSM8K en indonesio. La configuración de serie es `configs/series/s01c_language_medium.yaml`. No se detalla el volumen total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (`text-generation`, etiqueta `conversational`).
- Razonamiento aritmetico tipo GSM8K en indonesio e ingles, evaluado con el scorer `numeric_match_locale` y temperatura 0.0.
- Ajuste por preferencias nativo (KTO) sobre el modelo base.
- Capacidades heredadas de Qwen/Qwen3.5-2B (generacion general, soporte de conversacion); no documentadas en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: el entrenamiento se restringe a indonesio e ingles; otros idiomas no disponibles.

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve para reproducir resultados de KTO sobre indonesio con 388 filas de datos, usando la configuracion de la serie `s01c_language_medium` y la semilla 22 como referencia.
- Evaluacion de regresion linguistica: dado que existe una evaluacion en ingles con 1319 ejemplos y delta de +1.36 puntos, se puede usar para medir si el ajuste en indonesio degrada o no las capacidades en ingles.
- Estudio comparativo de metodos de preferencia: comparar este checkpoint KTO con otras variantes de la serie (mismo base y datos) para aislar el efecto del metodo, la semilla o la condicion linguistica.
- Generacion de cadenas de razonamiento aritmetico en indonesio para prototipado educativo: el modelo puede producir resoluciones paso a paso de problemas de matemáticas de primaria, aunque su precisión medida es de 0.6816, por lo que requiere verificación.
- Extraccion de soluciones numericas automatizadas: el scorer `numeric_match_locale` y la evaluación con temperatura 0 permiten integrar el modelo en pipelines de validación de respuestas con salidas deterministas.
- Linea base para posteriores ajustes: al tratarse de un LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para nuevos ajustes en otros corpus o dominios en indonesio.
- Calibracion de preferencias en pares RFT: el dataset `gsm8k-id-rft-pairs` y el modelo permiten analizar como cambia el comportamiento del modelo ante pares de respuestas generadas automáticamente.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.8044 [0.782, 0.825] | 1319 | 0.7908 | +1.36 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint KTO nativo | 0.6816 [0.656, 0.706] | 1319 | 0.6619 | +1.97 | `sanggusti/gsm8k-id@4123fdb5` |

Scorer `numeric_match_locale`, temperatura 0.0, `max tokens` 2048, intervalos Wilson al 95%. No se publican resultados en otras pruebas (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible de forma explícita en la informacion proporcionada. Como referencia general, un modelo de 2B en bf16 consume del orden de 4-5 GB de peso, mas memoria de activaciones y KV-cache para 3072 tokens (estimacion operativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Un modelo de 2B puede ejecutarse en GPUs consumer como RTX 3060/4060 en cuantizacion 8-bit o inferior, y RTX 4090 o A100/H100 sobran para bf16; estas recomendaciones no están confirmadas por el autor.
- Cabe en GPU consumer: previsiblemente si, tanto en bf16 como en cuantizaciones inferiores; no hay mediciones publicadas.
- Opciones de despliegue: transformers y endpoints compatibles (`endpoints_compatible` en los tags); vLLM, llama.cpp, Ollama o TGI no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Metodo | Precision id (GSM8K) | Precision en (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2 | Qwen/Qwen3.5-2B | KTO + LoRA | 0.6816 | 0.8044 | MIT | Hugging Face (85 descargas) |
| Qwen/Qwen3.5-2B (base) | - | - | 0.6619 | 0.7908 | no disponible en la informacion | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | Qwen/Qwen3.5-2B | KTO u otras (no detallado) | no disponible | no disponible | MIT (segun este repo) | Hugging Face (no detallado) |
| Modelos GSM8K en indonesio alternativos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los unicos datos comparativos confirmados son los del propio modelo base evaluado sobre los mismos splits.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope".
- Riesgo de alucinacion: no evaluado de forma especifica; como modelo de razonamiento aritmetico con precision de 0.68 en indonesio, un tercio de las respuestas pueden ser incorrectas.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Limitacion de contexto: 3072 tokens maximos durante el entrenamiento; la ventana nativa del modelo base no esta confirmada en la informacion.
- Cobertura de datos escasa: 388 filas y cobertura 0.388 sobre el dataset de origen, lo que limita la generalizacion.
- Restricciones de licencia: MIT en este repo; el uso comercial del modelo base Qwen/Qwen3.5-2B depende de la licencia del base, que no se detalla aqui.
- Sesgo de evaluacion: las metricas se obtienen con un scorer propio (`numeric_match_locale`), temperatura 0 y `max tokens` 2048, por lo que no son directamente comparables con resultados reportados con otras configuraciones.
- Cualquier uso en produccion debe ir precedido de evaluacion propia, especialmente por el tamaño reducido de los datos de ajuste y la ausencia de benchmarks generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Datasets de evaluacion citados: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-id@4123fdb5` (repositorios en Hugging Face, no confirmados por URL directa)
- Resultado de busqueda web relevante: "English for Marketing: Words - Apps on Google Play" (https://play.google.com/store/apps/details?id=com.fenls.wordsmarketingenglishandpr&hl=en-US); sin relacion tecnica con este modelo
