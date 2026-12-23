# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r8

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r8` es un checkpoint de ajuste fino por preferencias publicado por el usuario sanggusti, derivado del modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de "native preference tuning" (serie `s01c_language_medium`) orientado a mejorar el razonamiento aritmetico en idioma min (chino min nan / hokkien) sobre el conjunto de datos GSM8K traducido, un escenario de muy bajos recursos.

El metodo empleado es DiscOpop, que combina una perdida DPO con una perdida SFT sobre la respuesta elegida, aplicada mediante LoRA (`r=16`, `alpha=32`, todos los modulos lineales) durante 3 epocas sobre 329 pares de preferencia. El resultado es un adaptador experimental, no un modelo de proposito general: su interes radica en documentar si el ajuste por preferencias en un idioma de bajos recursos degrada o no el rendimiento en ingles, y en servir como artefacto reproducible de investigacion.

Con 2B parametros, licencia MIT y compatibilidad con `transformers`, es un modelo pequeno y facil de desplegar, pero sus cifras de evaluacion (29,26 % de acierto en min frente a 79,15 % en ingles) lo sitúan como una prueba de concepto mas que como una solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 2B (segun el modelo base Qwen/Qwen3.5-2B); recuento del repo sin verificar |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (la longitud maxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | min (chino min nan / hokkien) como idioma objetivo; ingles presente en la evaluacion de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre Qwen/Qwen3.5-2B mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo lineales que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_b` e `in_proj_a` (estas ultimas corresponden a componentes de tipo SSM/linear attention presentes en el bloque base). El ajuste se hizo con el metodo DiscOpop, que suma una perdida DPO (`beta=0.1`, `discopop_tau=0.05`) y una perdida SFT sobre la respuesta elegida, ambas con peso 1.0.

Los hiperparametros documentados incluyen `learning_rate=5e-06`, programacion coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `batch_size=4` con `gradient_accumulation_steps=4` (`per_device_batch_size=1`), `n_epochs=3`, `max_length=3072`, `train_on_inputs=True` y `truncation_mode=keep_end`. El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0,329. No se documenta el volumen total de tokens de preentrenamiento del modelo base ni la composicion de su dataset original.

## Capacidades

- Generacion de texto conversacional en el idioma min, orientada a la resolucion de problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos sobre problemas de primaria, evaluado con `numeric_match_locale` a temperatura 0.0 y 2048 tokens maximos.
- Capacidad multilingue limitada: el idioma objetivo es min, con ingles como referencia de regresion.
- No consta soporte documentado de tool calling, function calling ni uso como agente multi-paso.
- No consta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio en la informacion disponible.
- Compatible con `transformers` y con endpoints de inferencia (`endpoints_compatible` en las etiquetas).

## Casos de uso

- Investigacion academica sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como artefacto reproducible para comparar DiscOpop frente a DPO puro o SFT en un idioma con pocos datos, gracias a los hiperparametros y revisiones de dataset documentados.
- Evaluacion de regresion multilingue: permite medir si el ajuste en min degrada el rendimiento en ingles (documentado como +0,08 puntos sobre la base), util en pipelines de validacion de modelos multilingues.
- Prototipado de tutores matematicos en min: con 2B parametros puede desplegarse en una GPU consumer para experimentar con resolucion de problemas aritmeticos en min antes de invertir en modelos mayores.
- Generacion de datos sinteticos de razonamiento en min: el modelo puede producir cadenas de razonamiento para ampliar el corpus `gsm8k-min-rft-pairs`, siempre con revision humana por la tasa de acierto del 29 %.
- Linea base para estudios de alineacion: su configuracion concreta (LoRA r=16, 3 epocas, 329 pares) sirve de punto de comparacion en barridos de hiperparametros de preferencia.
- Experimentos de cuantizacion y despliegue en hardware modesto: al ser un modelo de 2B con licencia MIT, es adecuado para probar cuantizaciones a 4 y 8 bits con `llama.cpp`, Ollama o vLLM en entornos de laboratorio.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7915 [0,769; 0,813] | 1319 | 0,7908 | +0,08 | `sanggusti/gsm8k-en@675872dd` |
| min | Checkpoint DiscOpop nativo | 0,2926 [0,269; 0,318] | 1319 | 0,2775 | +1,52 | `sanggusti/gsm8k-min@d468efb6` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0.0 y 2048 tokens maximos. La mejora en min es de 1,52 puntos porcentuales sobre la base, mientras que en ingles la variacion es practicamente nula (+0,08 puntos, dentro del intervalo de confianza). No se han publicado resultados de MMLU, HumanEval, GSM8K en ingles estandar ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 3,9 GB, lo que da una referencia del orden de magnitud de los pesos en safetensors.
- GPU recomendadas: no disponibles; al tratarse de un modelo de 2B, cualquier GPU con suficiente memoria para los pesos y la cache KV deberia ser viable, pero no se documentan recomendaciones.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el tamano de 3,9 GB sugiere que podria cargarse en GPUs consumer de gama media-alta, pero no se aportan datos de VRAM real.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-min DiscOpop, Qwen3.5-2B) | 2B | no disponible | GSM8K min: 29,26 %; GSM8K en: 79,15 % | MIT | Hugging Face (105 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | GSM8K min: 27,75 %; GSM8K en: 79,08 % | no disponible en esta ficha | Hugging Face |
| Alternativas de 2B para min | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- Precision baja en el idioma objetivo: 29,26 % en GSM8K min implica que aproximadamente 7 de cada 10 problemas se resuelven de forma incorrecta; no es apto para uso autonomo en produccion.
- Riesgo de alucinacion en cadenas de razonamiento: al ser un modelo de 2B ajustado sobre 329 pares, la generacion de pasos intermedios puede contener errores no detectables sin verificacion externa.
- Sesgos conocidos: no documentados en la informacion disponible; el ajuste sobre un unico dataset pequeno de GSM8K en min puede sobreajustar al dominio aritmetico y al estilo del corpus.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva no esta documentada; el entrenamiento se trunco a 3072 tokens con `keep_end`, lo que puede afectar a prompts largos.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de redistribuir o comercializar.
- Caveat de produccion: el recuento de parametros del repositorio no esta verificado y no se deben inferir tamanos de peso ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
