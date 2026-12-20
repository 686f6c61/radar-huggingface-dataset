# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO, *Kahneman-Tversky Optimization*) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación. El objetivo del experimento es evaluar el ajuste nativo de preferencias en indonesio (`id`) para tareas de razonamiento matemático de tipo GSM8K, dentro de una serie denominada `s01c_language_medium`.

El modelo se distribuye como adaptador LoRA fusionado o serializado en formato `safetensors` y se entrenó con 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953...`) durante 3 épocas, con `lora_r=16`, `lora_alpha=32`, `learning_rate=5e-06` y `max_length=3072`. Su relevancia es acotada: no es un modelo de propósito general, sino una pieza reproducible de un estudio comparativo sobre métodos de preferencia en lenguas de bajos recursos, con métricas publicadas frente al modelo base.

Los resultados reportados muestran mejoras marginales: +0,08 puntos de exactitud en indonesio (0,6626 frente a 0,6619 del base) y +0,23 puntos en inglés (0,7930 frente a 0,7908), lo que sugiere que el ajuste no degrada significativamente el rendimiento en inglés pero tampoco produce ganancias sustanciales en la tarea objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el modelo base se denomina 2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length=3072`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; ingles evaluado como regresion |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 con arquitectura transformer y tipo de modelo `qwen3_5_text`. Sobre esa base se aplico un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que indica que el modelo base incorpora proyecciones adicionales propias de una arquitectura hibrida o con componentes de estado (los nombres `in_proj_*` son caracteristicos de capas SSM/Mamba o hibridas).

El entrenamiento empleo el metodo KTO (*Kahneman-Tversky Optimization*) con `beta=0.1`, `loss_type=kto`, `batch_size=4`, `gradient_accumulation_steps=2`, `per_device_batch_size=2`, `n_epochs=3`, `learning_rate=5e-06`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `scheduler_num_cycles=0.5` y `train_on_inputs=True`. La semilla fue 77. El dataset de entrenamiento tiene 388 filas con cobertura 0.388 sobre `sanggusti/gsm8k-id-rft-pairs`.

## Capacidades

- Generacion de texto conversacional en indonesio, orientada a problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos en el dominio de problemas de primaria (formato GSM8K).
- Evaluacion de preferencias mediante KTO, lo que permite alinear respuestas hacia pares preferidos/no preferidos del dataset.
- Soporte de conversaciones multi-turno segun la etiqueta `conversational` del Hub.
- Compatibilidad con `transformers` y con endpoints del Hub (`endpoints_compatible`).
- Capacidad multilingue limitada: el ingles se mantiene como referencia de regresion, no como idioma objetivo.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible frente al modelo base `Qwen/Qwen3.5-2B` en el benchmark GSM8K en indonesio, con metricas y semilla documentadas.
- Evaluacion de metodos KTO frente a DPO/RLHF: al estar serializado con hiperparametros completos y revisiones de dataset fijadas, permite replicar el experimento y comparar deltas de exactitud con otras variantes de la serie `s01c_language_medium`.
- Generacion de soluciones aritmeticas en indonesio para conjuntos escolares: el modelo puede resolver problemas de suma, resta, multiplicacion y division con enunciados en indonesio, aunque con exactitud del 66,26 % sobre GSM8K-id.
- Regresion de capacidades en ingles tras ajuste en otro idioma: util para medir cuanto se degrada el rendimiento en ingles (0,7930) al especializar el modelo en indonesio.
- Base para experimentos de destilacion o fusion de adaptadores: al ser un adaptador LoRA con `r=16` y modulos lineales completos, puede combinarse con otros adaptadores en estudios de composicion.
- Docencia y formacion en tecnicas de alineacion: el repositorio incluye hiperparametros, revisiones de dataset y ledger de experimentos, lo que lo hace util como material didactico sobre KTO y LoRA.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %. El delta es la diferencia en puntos de exactitud frente al modelo base evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@7b1298ef` |
| id | KTO nativo en indonesio | 0,6626 [0,637; 0,688] | 1319 | 0,6619 | +0,08 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el modelo base se denomina 2B y el repositorio ocupa 3,9 GB, pero el recuento de parametros no esta confirmado. Como referencia orientativa, un modelo de ~2B en `fp16` requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2 GB; estos valores son estimaciones generales, no datos del repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores en `fp16`, y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: probablemente si, segun el tamano del modelo base (2B), aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles del Hub. No se documentan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7` | No disponible (base 2B) | No disponible (entrenado con `max_length=3072`) | 0,6626 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | 0,6619 | No disponible en esta ficha | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base, con una mejora de +0,08 puntos en indonesio y +0,23 en ingles. No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no esta pensado para produccion sin validacion adicional.
- Ganancias marginales: las mejoras sobre el modelo base (+0,08 en indonesio, +0,23 en ingles) estan dentro o cerca de los intervalos de confianza de Wilson reportados, lo que cuestiona su significancia practica.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un modelo de 2B ajustado con 388 filas, la fiabilidad en problemas fuera de distribucion es incierta.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 388 filas con cobertura 0,388, lo que puede provocar sobreajuste a ese subconjunto.
- Idiomas: solo se documenta indonesio como idioma de entrenamiento; el rendimiento en otras lenguas distintas del ingles no esta evaluado.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; sin embargo, el modelo base `Qwen/Qwen3.5-2B` puede tener sus propios terminos que deben verificarse por separado.
- Contexto: no se documenta la longitud de contexto efectiva del checkpoint; el entrenamiento uso `max_length=3072`, pero la ventana de inferencia del modelo base no se confirma.
- Sin datos de cuantizacion ni de despliegue en motores de inferencia optimizados (`vLLM`, `llama.cpp`), lo que limita su uso directo en entornos de produccion de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
