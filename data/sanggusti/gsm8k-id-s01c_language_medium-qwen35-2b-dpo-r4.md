# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint experimental de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado de `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" orientado a lenguas de bajos recursos, en concreto el indonesio (`id`). El problema que aborda es la mejora del razonamiento matematico en indonesio sobre un modelo base de 2B de parametros, sin degradar el rendimiento en ingles.

El entrenamiento se realiza mediante LoRA (r=16, alpha=32, todos los modulos lineales) sobre un conjunto de 388 pares de preferencias del dataset `sanggusti/gsm8k-id-rft-pairs`, con 3 epocas, learning rate de 5e-6 y longitud maxima de 3072 tokens. El checkpoint esta pensado como artefacto de investigacion, no como modelo de produccion, y su relevancia actual radica en documentar tecnicas de alineamiento para idiomas de bajos recursos sobre modelos pequenos.

La evaluacion publicada muestra una mejora de +2,58 puntos de exactitud en indonesio (0,6876 frente a 0,6619 del base) y de +1,36 puntos en ingles (0,8044 frente a 0,7908), con intervalos de confianza Wilson al 95 % sobre 1319 ejemplos por condicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 2B (segun el nombre del modelo base `Qwen/Qwen3.5-2B`; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo; ingles evaluado como regresion |
| Licencia | MIT (segun frontmatter de la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repo | 3,9 GB |
| Metodo de ajuste | DPO sigmoide con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Dataset de entrenamiento | `sanggusti/gsm8k-id-rft-pairs` (388 filas) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con tag de arquitectura `qwen3_5_text`. El ajuste se realiza con DPO (Direct Preference Optimization) usando la variante de perdida sigmoide (`loss_types: ['sigmoid']`), con beta=0,1. Se aplica LoRA sobre todos los modulos lineales del modelo: `gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, y los modulos de proyeccion de atencion lineal `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`. La presencia de estos ultimos sugiere componentes de atencion lineal o hibrida en la arquitectura base, aunque la model card no lo detalla.

Hiperparametros relevantes: batch size efectivo de 16 (batch 4 x acumulacion 4, con per_device_batch_size 1), learning rate 5e-6 con scheduler coseno, warmup ratio 0,03, 3 epocas, `max_grad_norm` 1,0, `weight_decay` 0,0, `train_on_inputs: True` y truncation mode `keep_end`. El dataset de preferencias tiene 388 filas con cobertura 0,388 sobre la revision fijada `8452b953798faa5f9a3fcbc00afdb335d270a1b3`. La semilla es 44. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento matematico orientado a problemas tipo GSM8K en indonesio.
- Razonamiento matematico en ingles (evaluado como regresion, con exactitud del 80,44 %).
- Capacidad multilingue limitada: el entrenamiento se centra en `id`, con evaluacion de regresion en `en`.
- Ajuste por preferencias: el modelo esta alineado con pares de respuestas preferidas del dataset `gsm8k-id-rft-pairs`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- El scorer de evaluacion es `numeric_match_locale`, lo que indica que el modelo se evalua por coincidencia numerica en la respuesta final.

## Casos de uso

- Investigacion en alineamiento de lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar DPO sigmoide frente a otras variantes (IPO, KTO, ORPO) sobre modelos de 2B en indonesio, con hiperparametros y semilla documentados.
- Evaluacion de tecnicas LoRA en modelos pequenos: permite medir el efecto de LoRA all-linear con r=16 sobre un base de 2B en tareas de razonamiento matematico, usando el split `sanggusti/gsm8k-id@4123fdb5`.
- Estudio de regresion multilingue: el par de evaluaciones `en`/`id` permite cuantificar cuanto se degrada o mejora el ingles al ajustar preferencias en indonesio, util para disenar recetas de entrenamiento bilingues.
- Prototipado de tutores de matematicas en indonesio: con 2B de parametros y contexto de entrenamiento de 3072 tokens, el modelo puede resolver problemas aritmeticos de varios pasos en un entorno de bajo coste, siempre que se valide la calidad antes de uso real.
- Benchmarking de pipelines de evaluacion: el scorer `numeric_match_locale` y los intervalos Wilson al 95 % proporcionan una metodologia replicable para comparar checkpoints de la misma serie (`s01c_language_medium`).
- Base para experimentos de destilacion o merging: al ser un adaptador LoRA sobre Qwen3.5-2B, puede fusionarse con otros adaptadores de la misma serie para estudiar efectos de combinacion de preferencias.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO-sigmoide nativo | 0,6876 [0,662; 0,712] | 1319 | 0,6619 | +2,58 | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son Wilson al 95 %. La decodificacion se realiza con temperatura 0,0 y maximo de 2048 tokens. El scorer es `numeric_match_locale`. El delta se expresa en puntos de exactitud respecto al base fijado evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 2B en safetensors (fp16/bf16), el peso ronda los 4-5 GB, pero el autor no publica medidas.
- GPU recomendadas: no disponible. Un modelo de 2B en bf16 cabe en GPUs consumer de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que se use la mitad de precision; no hay datos oficiales del autor.
- Cabe en GPU consumer: previsiblemente si, en funcion de la cuantizacion y del contexto; no confirmado por el autor.
- Opciones de despliegue: al estar en formato safetensors y libreria `transformers`, es compatible con `transformers`, vLLM y TGI en principio; no se publican recetas de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4` | 2B (base Qwen3.5-2B) | No disponible (entrenamiento a 3072) | 68,76 % en `id`, 80,44 % en `en` | MIT (frontmatter) | Hugging Face, 50 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 66,19 % en `id`, 79,08 % en `en` | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 2B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada. La unica comparacion directa es con el modelo base `Qwen/Qwen3.5-2B` en los mismos splits.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Sesgos conocidos: no se documentan, pero al entrenarse sobre un dataset de 388 filas de GSM8K en indonesio, el modelo puede heredar sesgos del dataset y del base Qwen3.5-2B.
- Riesgo de alucinacion: no evaluado en la model card; en tareas matematicas fuera de la distribucion de GSM8K el riesgo es alto en modelos de 2B.
- Limitaciones de contexto: la longitud de contexto nativa no se documenta; el entrenamiento usa `max_length` 3072 con `truncation_mode: keep_end`, por lo que problemas mas largos pueden truncarse por el inicio.
- Limitaciones de idioma: el ajuste se centra en indonesio; el rendimiento en otros idiomas distintos de `id` y `en` no esta evaluado.
- Restricciones de licencia: el frontmatter indica MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de uso comercial.
- Caveat de produccion: el checkpoint incluye adaptadores LoRA entrenados sobre el base; para desplegar hay que fusionar o cargar el adaptador correctamente, y no se publican instrucciones de fusion.
- Recuento de parametros no verificado: el tamano de 2B se infiere del nombre del base; el repo pesa 3,9 GB, lo que es coherente con pesos en bf16 mas adaptadores, pero no se confirma.
- Datos de evaluacion limitados: solo se publican dos condiciones (`en` e `id`) sobre GSM8K; no hay evaluacion en otras tareas (codigo, matemticas avanzadas, conversacion).

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
