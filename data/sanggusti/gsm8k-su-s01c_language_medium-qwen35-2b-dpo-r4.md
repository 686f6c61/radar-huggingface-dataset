# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste de preferencias nativo para lenguas de bajos recursos, en concreto el sundanés (`su`), dentro de la serie de configuracion `s01c_language_medium`.

El modelo resuelve un problema muy acotado: mejorar el rendimiento en aritmetica de primaria (GSM8K) en sundanés sin degradar el rendimiento en ingles. Sobre el split de evaluacion de 1319 ejemplos, el checkpoint sube la precision en sundanés del 24,41 % al 28,89 % (+4,47 puntos) y en ingles del 79,08 % al 81,58 % (+2,50 puntos) respecto al modelo base fijado.

Es relevante ahora porque documenta de forma reproducible (revisiones de dataset fijadas, hiperparametros completos, intervalos de Wilson) como un ajuste LoRA con DPO sobre un modelo de 2B puede mejorar una lengua de bajos recursos, aunque el resultado absoluto en sundanés sigue siendo bajo y el artefacto se declara explicitamente como material de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, tag `qwen3_5_text`); el checkpoint es un adaptador LoRA fusionado o aplicado sobre el base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | `su` (sundanes) declarado en la model card; evaluado tambien en `en` |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repo | 3,9 GB |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | DPO con perdida sigmoid, LoRA (r=16, alpha=32, dropout=0,05) |
| Dataset de entrenamiento | `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0...`), 345 filas |
| Semilla | 44 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con modulo de atencion que incluye proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_b` e `in_proj_a` (esquema propio de Qwen3.5). Sobre ese base se aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32` y `lora_dropout=0,05`, con modulos objetivo `all-linear` que cubren `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*` mencionadas.

El entrenamiento usa DPO con funcion de perdida `sigmoid`, `beta=0,1`, `learning_rate=5e-06`, `weight_decay=0,0`, `max_grad_norm=1,0`, scheduler coseno con `warmup_ratio=0,03` y `scheduler_num_cycles=0,5`. Se ejecutan 3 epocas con `batch_size=4`, `per_device_batch_size=1` y `gradient_accumulation_steps=4`. La longitud maxima de secuencia es 3072 tokens, con `truncation_mode=keep_end` y `train_on_inputs=True`. El dataset de pares de preferencia tiene 345 filas, con cobertura declarada de 0,345 sobre el split de GSM8K en sundanés. No se reporta numero de tokens de entrenamiento, composicion del corpus ni uso de RLHF adicional.

## Capacidades

- Generacion de texto y razonamiento aritmetico de tipo GSM8K (problemas de matematicas de primaria en varios pasos).
- Resolucion de problemas en sundanés (`su`), con evaluacion especifica en ese idioma.
- Mantenimiento del rendimiento en ingles tras el ajuste (evaluado en `sanggusti/gsm8k-en`).
- Ajuste por preferencias sobre pares de respuestas (DPO sigmoid), orientado a mejorar la calidad de las respuestas correctas frente a las incorrectas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo resuelve problemas de varios pasos de forma implicita en la generacion.
- Capacidades multilingues: limitadas a `su` y `en` segun la evaluacion; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, revisiones fijadas) frente a otros metodos de DPO (IPO, KTO, etc.) sobre el mismo base y dataset.
- Evaluacion de regresion multilingue: permite medir si un ajuste en sundanés degrada el rendimiento en ingles; los datos publicados muestran una mejora simultanea en ambos idiomas, lo que lo hace util como control en estudios de olvido catastrofico.
- Generacion de respuestas de matematicas de primaria en sundanés para prototipos educativos: el modelo puede resolver problemas de varios pasos con una precision del 28,89 % en el split evaluado, suficiente para demos internas pero no para produccion.
- Base para ajuste adicional (SFT o RLHF): al ser un checkpoint DPO sobre un base de 2B, puede servir como inicializacion para experimentos posteriores en el mismo dominio.
- Estudio de tecnicas LoRA en modelos pequenos: los hiperparametros completos y los modulos objetivo permiten replicar el ajuste en otros idiomas o dominios con el mismo esquema.
- Analisis de calibracion y evaluacion con intervalos de confianza: el uso de intervalos de Wilson al 95 % y el scorer `numeric_match_locale` lo hacen adecuado como caso de estudio metodologico en evaluacion de modelos.
- No se recomienda para atencion al cliente, generacion de codigo en produccion ni tareas generales: el alcance declarado es exclusivamente de investigacion sobre GSM8K en sundanés.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y `max_tokens` 2048. Intervalos de Wilson al 95 %. El delta es la diferencia en puntos de precision respecto al modelo base fijado evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8158 [0,794, 0,836] | 1319 | 0,7908 | +2,50 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoid nativo | 0,2889 [0,265, 0,314] | 1319 | 0,2441 | +4,47 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo pesa 3,9 GB en safetensors; el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del tamano real de pesos del base `Qwen/Qwen3.5-2B` y de la cuantizacion elegida, datos no confirmados.
- Opciones de despliegue: `transformers` (libreria declarada). No se publican variantes GGUF, ni configuraciones para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el checkpoint se puede situar frente a:

| Modelo | Parametros | Contexto | Benchmark su (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DPO su) | No disponible (base 2B) | No disponible (max_length entrenamiento 3072) | 0,2889 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2441 | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada alternativas comparables con datos de rendimiento en GSM8K en sundanés.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como material de investigacion y remite a los informes del estudio para el alcance.
- Precision absoluta baja en sundanés: 28,89 % en GSM8K, insuficiente para uso en produccion o para aplicaciones educativas reales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B ajustado solo con DPO sobre 345 pares, el riesgo de respuestas plausibles pero incorrectas es relevante en matematicas.
- Limitaciones de contexto: `max_length` de entrenamiento de 3072 tokens; no se declara la ventana de contexto nativa del base.
- Limitaciones de idioma: solo se evalua `su` y `en`; no hay evidencia de comportamiento en otros idiomas.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face aparece como no disponible; conviene verificar la licencia del base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Caveat de produccion: el checkpoint es un ajuste LoRA sobre un base de 2B; no se documenta si los pesos publicados son el adaptador o el modelo fusionado, ni se ofrecen formatos cuantizados para despliegue.
- El recuento de parametros del repo no esta verificado; no se deben inferir requisitos de memoria a partir del tamano del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
