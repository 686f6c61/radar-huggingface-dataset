# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint experimental de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) sobre el modelo base Qwen/Qwen3.5-2B. Lo publica el usuario sanggusti dentro de un estudio sobre preference tuning nativo para lenguas de bajos recursos, con el indonesio (`id`) como idioma objetivo del entrenamiento. El problema que aborda es la mejora del razonamiento matematico en indonesio sin degradar el rendimiento en ingles, usando datos derivados de GSM8K traducidos y emparejados.

El modelo se distribuye como adaptador LoRA entrenado sobre el Qwen3.5-2B original, con rango 16, alpha 32, dropout 0.05 y modulos lineales completos (incluidas las proyecciones de atencion `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, propias de una arquitectura de atencion hibrida). El entrenamiento emplea 388 filas de `sanggusti/gsm8k-id-rft-pairs`, 3 epocas, longitud maxima 3072 y `learning_rate` de 5e-6.

Su relevancia es doble: por un lado, documenta un metodo reproductivo (pins de revisiones, ledger de experimentos, evaluacion con `numeric_match_locale` e intervalos de Wilson) para medir si el ajuste preferencial en una lengua de bajos recursos transfiere a la tarea sin provocar regresion en otra; por otro, es un artefacto de investigacion con licencia MIT y solo 388 ejemplos de entrenamiento, por lo que su uso en produccion debe ser cauteloso. La ficha se redacta a partir de la informacion publicada en la model card, sin datos adicionales verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`qwen3_5_text`) con adaptador LoRA superpuesto; la model card lista modulos `in_proj_a/b/z/qkv` compatibles con atencion hibrida o lineal, pero no se detalla la arquitectura interna |
| Parametros totales | no disponible (la model card declara el recuento de parametros sin verificar; no se infiere del tamano del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como limite de inferencia; la `max_length` de entrenamiento fue 3072 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) segun la model card; el modelo base Qwen3.5-2B cubre otros idiomas, pero no se especifica la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`; adaptador LoRA) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `lora_trainable_modules=all-linear`) aplicado sobre Qwen/Qwen3.5-2B y afinado mediante DPO con perdida sigmoid (`beta=0.1`, `loss_types=['sigmoid']`). El entrenamiento se configura con `batch_size=4`, `per_device_batch_size=1`, `gradient_accumulation_steps=4`, `n_epochs=3`, `learning_rate=5e-6`, scheduler coseno con `warmup_ratio=0.03` y `scheduler_num_cycles=0.5`, `weight_decay=0.0`, `max_grad_norm=1.0`, truncacion `keep_end` y `train_on_inputs=True`. Los modulos objetivo incluyen proyecciones lineales estandar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y los especificos de la arquitectura `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, y `out_proj`.

Los datos de entrenamiento proceden del dataset `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y una cobertura de 0.388. No se documenta la composicion detallada del dataset, el numero total de tokens ni el uso de RLHF adicional. El artefacto pertenece a la configuracion `configs/series/s01c_language_medium.yaml` del estudio, con semilla 66.

## Capacidades

- Generacion de texto en indonesio y, por herencia del base, en otros idiomas no documentados.
- Razonamiento matematico de tipo GSM8K, evaluado con `numeric_match_locale` (comparacion numerica consciente de la configuracion regional) a temperatura 0.0 y `max_tokens` 2048.
- Conversacion multi-turno: la model card etiqueta el modelo como `conversational`.
- Ajuste de preferencias en una lengua de bajos recursos, con evaluacion de regresion en ingles.
- Compatibilidad con `transformers` y con endpoints compatibles, segun las etiquetas.
- No se documentan tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Evaluacion de metodos de preference tuning: usar el checkpoint como baseline DPO sigmoid en indonesio y comparar con otros metodos del estudio (por ejemplo, DPO estandar o IPO) sobre el mismo split de `gsm8k-id`, midiendo el delta frente al base.
- Investigacion sobre razonamiento matematico multilingue: analizar si el ajuste preferencial en indonesio mejora la precision en `gsm8k-id` (+2.20 puntos) sin degradar el ingles (+1.67 puntos en `gsm8k-en`).
- Reproduccion de experimentos academicos: el repo fija revisiones de datasets, semilla y configuracion, lo que permite reproducir la linea de entrenamiento `s01c_language_medium` en entornos con GPU de gama media.
- Prototipos educativos de tutoria matematica en indonesio: con 388 ejemplos de entrenamiento y una ventana de evaluacion de 2048 tokens, sirve para demostraciones de resolucion de problemas escolares de aritmetica y algebra basica, no para despliegues comerciales.
- Estudio de alineacion y regresion lingüistica: comparar la distribucion de respuestas en indonesio e ingles antes y despues del DPO para cuantificar sesgos o deriva de estilo.
- Punto de partida para adaptaciones LoRA especificas: al ser un adaptador MIT sobre Qwen3.5-2B, un equipo puede reutilizar la configuracion de modulos objetivos y fusionar el adaptador, aunque conviene validar el rendimiento antes de hacerlo.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los de la evaluacion `numeric_match_locale`:

| Benchmark | Condicion | Precision | n | Base | Delta (pp) | Datos de evaluacion |
|---|---|---|---|---|---|---|
| `sanggusti/gsm8k-en` | Regresion en ingles, checkpoint DPO | 0.8074 [0.785, 0.828] | 1319 | 0.7908 | +1.67 | `gsm8k-en@675872dd` |
| `sanggusti/gsm8k-id` | Checkpoint DPO sigmoid nativo | 0.6839 [0.658, 0.708] | 1319 | 0.6619 | +2.20 | `gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K estandar) en la informacion disponible. Los intervalos son Wilson 95% y la evaluacion se ejecuto a temperatura 0.0 y `max_tokens` 2048.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. La model card advierte que el recuento de parametros es sin verificar y que no se debe inferir el tamano de pesos ni la VRAM a partir de el; el repo ocupa 3.9 GB.
- GPU recomendadas: no disponible. Al tratarse de un adaptador sobre Qwen3.5-2B, cabe esperar despliegue en GPU de gama media, pero no se publican mediciones.
- Cabida en GPU de consumo: no disponible. No hay datos de cuantizacion ni de footprint por dtype.
- Opciones de despliegue: `transformers` (etiqueta de libreria), endpoints compatibles (etiqueta `endpoints_compatible`). No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; solo se documenta el maximo de 2048 tokens de generacion durante la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6` (este) | no disponible (adaptador sobre Qwen/Qwen3.5-2B) | no disponible (entrenamiento con 3072) | GSM8K-id 0.6839, GSM8K-en 0.8074 | MIT | Hugging Face (`sanggusti`) |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | GSM8K-id 0.6619, GSM8K-en 0.7908 (evaluado como referencia en la card) | no disponible en la informacion | Hugging Face (`Qwen`) |
| Otros checkpoints de la serie `s01c_language_medium` | no disponibles | no disponibles | no disponible | MIT (por herencia de la serie, segun el README) | no disponible en la informacion |

No se han identificado en la informacion disponible otros modelos comparables de preference tuning para GSM8K en indonesio. La comparativa se limita al base Qwen3.5-2B y a los posibles checkpoints de la misma serie del estudio.

## Limitaciones y advertencias

- Es un artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope". No hay validacion en dominios distintos de GSM8K.
- Entrenado con solo 388 filas (cobertura 0.388 del dataset `gsm8k-id-rft-pairs`) y 3 epocas; el margen de mejora medido (+2.20 pp en indonesio, +1.67 pp en ingles) es pequeno y los intervalos de Wilson son amplios.
- Riesgo de alucinacion: no se documenta evaluacion de factualidad ni de tasas de alucinacion; el modelo esta orientado a problemas matematicos de tipo GSM8K y puede fallar fuera de ese dominio.
- Limitaciones de idioma: solo se declara indonesio (`id`) como idioma de entrenamiento; no se especifica la lista completa de idiomas soportados ni el rendimiento en castellano u otras lenguas.
- Licencia MIT: permite uso comercial y modificaciones, pero al tratarse de un adaptador sobre Qwen/Qwen3.5-2B, las condiciones finales dependen tambien de la licencia del modelo base, que no figura en la informacion proporcionada.
- El recuento de parametros no esta verificado por Hugging Face y no debe usarse para dimensionar despliegues.
- No se documentan cuantizaciones disponibles (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con restricciones de VRAM.
- La `max_length` de entrenamiento (3072) y el limite de generacion en evaluacion (2048) no equivalen necesariamente a la ventana de contexto operativa del modelo base; no se confirma su valor.
- El checkpoint puede contener sesgos derivados de los datos de GSM8K traducidos y de la generacion de pares de preferencia, no analizados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Otros enlaces (papers, blogs, repositorios de codigo, demos): no disponibles en la informacion proporcionada.
