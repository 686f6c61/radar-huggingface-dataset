# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste fino por preferencias nativo sobre lenguas de bajos recursos, en concreto el banjar (`bjn`), una lengua de Indonesia. El objetivo declarado es mejorar el rendimiento en tareas aritmeticas (GSM8K) en ese idioma sin degradar el rendimiento en ingles.

El modelo se distribuye como adaptador LoRA fusionado o entrenado sobre el base, con 58 descargas y sin likes en el momento de la consulta. La evaluacion publicada muestra una ganancia de +3,79 puntos de precision en banjar (de 0,3450 a 0,3829) y de +1,29 puntos en ingles (de 0,7908 a 0,8036) respecto al base, con intervalos de confianza Wilson al 95 % sobre 1319 ejemplos.

Es relevante como ejemplo reproducible de un pipeline de preferencias para lenguas de bajos recursos, pero no como modelo de proposito general: la propia model card advierte de que el idioma de entrenamiento `bjn` es provisional (exclusion por `pool_exclude`, con deteccion de idioma por debajo del umbral de 0,90).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3.5 (tipo `qwen3_5_text`), con modulos lineales de atencion/SSM segun los `target_modules` declarados (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`) |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (la longitud maxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | `bjn` (banjar) como idioma de entrenamiento declarado; el base Qwen3.5-2B soporta multilingue, pero no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`, tamano de repo 3,9 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, modulos `all-linear`) seguido de optimizacion por preferencias con DPO y funcion de perdida sigmoide (`loss_types = ['sigmoid']`, `beta = 0.1`). El entrenamiento se hizo con `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, `learning_rate=5e-06`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 epocas. La longitud maxima de secuencia fue 3072 tokens, con `truncation_mode=keep_end` y `train_on_inputs=True`.

Los datos de entrenamiento son el dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con 422 filas y una cobertura declarada de 0,422. Los `target_modules` incluyen proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y proyecciones de las capas recurrentes/lineales (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que indica que el adaptador se aplica tanto a la parte de atencion como a los bloques lineales del modelo base.

## Capacidades

- Generacion de texto conversacional en el idioma de entrenamiento (`bjn`) y en ingles.
- Razonamiento aritmetico de tipo GSM8K (problemas de palabras con solucion numerica), con evaluacion mediante el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a reducir respuestas no deseadas en el idioma objetivo, sin degradar el ingles.
- Capacidades heredadas del base Qwen3.5-2B (multilingue, codigo, instrucciones), aunque no se documentan de forma especifica en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion academica de DPO en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, configuracion `s01c_language_medium`) para medir el efecto de DPO sigmoide sobre el rendimiento aritmetico en banjar frente al base.
- Investigacion sobre regresion multilingue: al publicar tambien la evaluacion en ingles (`gsm8k-en`), permite estudiar si el ajuste en un idioma minoritario degrada o mejora el rendimiento en ingles.
- Generacion de respuestas aritmeticas en banjar para docentes o materiales educativos: el modelo puede resolver problemas de palabras sencillos en ese idioma, con la precision limitada que indican los benchmarks (38,29 %).
- Base para experimentos de ajuste adicional: al estar bajo licencia MIT y en formato safetensors, se puede reentrenar o fusionar con otros adaptadores LoRA para estudiar tecnicas de preferencias.
- Pruebas de pipelines de evaluacion con scorer `numeric_match_locale`: util para validar herramientas de evaluacion de modelos en idiomas con formatos numericos locales.
- Prototipos de asistentes conversacionales en banjar: aunque con precision limitada, sirve para demostraciones de conversacion multi-turno en un idioma poco cubierto por modelos comerciales.

## Benchmarks y rendimiento

Evaluacion publicada en la model card (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos Wilson al 95 %, n = 1319):

| Benchmark | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | checkpoint DPO-sigmoid nativo | 0,3829 [0,357; 0,409] | 1319 | 0,3450 | +3,79 |
| en | regresion en ingles, checkpoint DPO | 0,8036 [0,781; 0,824] | 1319 | 0,7908 | +1,29 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen3.5-2B y el repo ocupa 3,9 GB en safetensors; en fp16 el base rondaria los 4-5 GB de VRAM, pero no se confirma el tamano exacto del checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del base (2B), cabria esperar ejecucion en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, pero no esta verificado.
- Cabe en consumer GPU: probablemente si, segun el tamano del base, aunque no hay datos confirmados.
- Opciones de despliegue: `transformers` (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K bjn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r2 | No disponible (base 2B) | No disponible | 0,3829 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (nominal) | No disponible | 0,3450 (n=1319) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun este checkpoint) | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma tarea (GSM8K en banjar).

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y una deteccion de idioma por debajo del umbral de 0,90, por lo que la calidad en banjar puede ser inconsistente.
- Precision aritmetica limitada: 38,29 % en GSM8K banjar, lo que implica una tasa de error superior al 60 % en problemas de palabras.
- Riesgo de alucinacion: no se documenta, pero es esperable en un modelo de 2B ajustado con solo 422 filas de preferencias.
- La evaluacion en ingles muestra una mejora pequena (+1,29 puntos) con intervalos amplios; no hay garantia de que el ajuste no degrade otras tareas no evaluadas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que no se detallan en esta ficha.
- Caveat para produccion: el checkpoint esta pensado para investigacion (`research` en los tags), con 58 descargas y sin validacion externa; no se recomienda su uso en produccion sin evaluacion adicional.
- No se documentan capacidades de tool calling, agentes ni modo de pensamiento, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion (banjar): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
