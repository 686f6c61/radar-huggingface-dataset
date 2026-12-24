# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado del modelo base Qwen/Qwen3.5-2B y publicado por el usuario sanggusti. Forma parte de un estudio de ajuste fino nativo de preferencias identificado como `s01c_language_medium`, orientado a mejorar el razonamiento aritmetico en javanes (`jv`), una lengua de bajos recursos dentro del grupo de lenguas indonesias.

El modelo resuelve un problema concreto: el bajo rendimiento del modelo base en tareas de matematicas tipo GSM8K cuando se evalua en javanes. Segun la evaluacion publicada por el autor, el checkpoint mejora la exactitud en javanes en +3,79 puntos porcentuales respecto al base (0,2729 frente a 0,2350), manteniendo ademas una ligera mejora en el registro de regresion en ingles (+1,59 puntos, 0,8067 frente a 0,7908).

Es relevante como artefacto de investigacion reproducible: documenta dataset, revisiones fijadas, hiperparametros completos de LoRA y DPO, semilla y datos de evaluacion con intervalos de confianza de Wilson. El repo ocupa 3,9 GB e incluye adaptadores LoRA entrenados sobre todas las capas lineales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (texto), modelo base Qwen/Qwen3.5-2B con ajuste fino mediante LoRA + DPO (perdida sigmoid); tags de la model card: `qwen3_5_text` |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere a partir del tamano del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_length` de 3072 con truncacion `keep_end` |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo; no se publican variantes GGUF) |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; el autor reporta evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se obtiene aplicando un adaptador LoRA sobre Qwen/Qwen3.5-2B, un modelo de texto de la familia Qwen 3.5. El adaptador usa rango `lora_r` 16, `lora_alpha` 32 y `lora_dropout` 0.05, y cubre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`. La nomenclatura de estos modulos (`in_proj_qkv`, `in_proj_a`, `in_proj_z`) indica la presencia de capas lineales especificas en el modelo base, aunque la model card no describe la arquitectura interna detallada.

El entrenamiento por preferencias usa DPO con funcion de perdida `sigmoid`, `beta` = 0.1, 3 epocas sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, 325 filas, cobertura 0.325), con tasa de aprendizaje 5e-06, scheduler coseno con `scheduler_num_cycles` 0.5, `warmup_ratio` 0.03 y `max_grad_norm` 1.0. El entrenamiento se hizo con `batch_size` 4, `per_device_batch_size` 1 y `gradient_accumulation_steps` 4, y con `train_on_inputs=True` y truncacion `keep_end`. La semilla empleada es 44. No se mencionan datos de preentrenamiento del modelo base ni fases adicionales de RLHF.

## Capacidades

- Generacion de texto conversacional en javanes y, segun la evaluacion reportada, con regresion aceptable en ingles.
- Razonamiento aritmetico de nivel GSM8K: el checkpoint esta afinado especificamente sobre pares de preferencia derivados de GSM8K en javanes.
- Evaluacion con puntuador `numeric_match_locale`, que comprueba coincidencia numerica con normalizacion local.
- Integracion con `transformers` y `text-generation` (endpoints compatibles segun los tags).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision o audio.
- No se documenta modo de pensamiento ni etiquetas think.
- Capacidades multilingues limitadas a lo evaluado: javanes (`jv`) e ingles (`en`).

## Casos de uso

- Investigacion en ajuste fino de baja recurrencia linguistica: el checkpoint permite reproducir resultados de DPO sobre una lengua de bajos recursos con dataset, semilla e hiperparametros documentados, y comparar contra el base con evaluacion fijada.
- Evaluacion reproducible de matematica en javanes: usar el modelo con temperatura 0.0, `max_tokens` 2048 y el puntuador `numeric_match_locale` sobre `sanggusti/gsm8k-jv@2b92d78b` para obtener exactitud con intervalos de Wilson y detectar regresiones.
- Base para experimentos de curacion de datos: los 325 pares de preferencia y la cobertura del 0.325 sugieren un regimen de pocos datos; es util como linea base para medir cuanto mejora agregando pares o variando `beta`, rango LoRA o numero de epocas.
- Regresion multilingue controlada: al evaluar tambien `sanggusti/gsm8k-en@675872dd` se puede medir si el ajuste en javanes degrada el ingles (+1,59 puntos en este checkpoint), un criterio practico en pipelines de entrenamiento continuo.
- Punto de partida para productos educativos locales en javanes: el modelo puede integrarse en un asistente de resolucion de problemas aritmeticos con despliegue en `transformers`, siempre que se acepte la exactitud actual del 27,29 %.
- Estudio comparativo de funciones de perdida DPO: al usar perdida sigmoid con parametros documentados, sirve para contrastar con otras variantes en el mismo estudio `s01c_language_medium`.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Eval data |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8067 [0.784, 0.827] | 1319 | 0.7908 | +1.59 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DPO (sigmoid) nativo | 0.2729 [0.250, 0.298] | 1319 | 0.2350 | +3.79 | `sanggusti/gsm8k-jv@2b92d78b` |

Puntuador `numeric_match_locale`, decodificacion con temperatura 0.0 y `max_tokens` 2048. Intervalos de confianza del 95 % de Wilson. Los deltas estan expresados en puntos de exactitud respecto al base fijado evaluado en la misma particion. No se publican MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- No se publica tamano verificado de parametros ni VRAM estimada; el recuento de parametros aparece sin verificar en Hugging Face y no debe inferirse a partir del repo (3,9 GB).
- El modelo base de referencia es Qwen/Qwen3.5-2B, de 2B parametros nominales, pero la informacion disponible no confirma el tamano final del checkpoint ni la distribucion de pesos.
- No se indican GPU recomendadas ni si cabe en GPU de consumo.
- El entrenamiento se hizo con `per_device_batch_size` 1, `batch_size` 4 y `max_length` 3072, lo que sugiere memoria de entrenamiento moderada, sin datos concretos.
- Opciones de despliegue: `transformers` con `pipeline` `text-generation`; no se publican variantes GGUF para llama.cpp ni configuraciones de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-jv DPO r4) | No disponible (base Qwen/Qwen3.5-2B) | No disponible (entrenado con max_length 3072) | GSM8K jv 0.2729; GSM8K en 0.8067 | MIT | Hugging Face, 90 descargas |
| Qwen/Qwen3.5-2B (base) | 2B nominales | No disponible | GSM8K jv 0.2350; GSM8K en 0.7908 | No disponible | Hugging Face |
| Otros adaptadores del mismo estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponibles en la informacion proporcionada |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud absoluta baja en javanes: 27,29 % en GSM8K (`jv`), insuficiente para uso fiable en produccion sin verificacion.
- Entrenamiento sobre 325 filas con cobertura de 0,325; riesgo de sobreajuste al subconjunto y de generalizacion limitada a problemas fuera de la distribucion.
- Model card etiquetada como `research` y con la limitacion explicita "Research artifact; see the study reports for scope".
- No se documentan sesgos; al estar afinado sobre una lengua y un dominio acotados, cabe esperar sesgo hacia patrones de formato del dataset de pares.
- Riesgo de alucinacion no cuantificado; el puntuador `numeric_match_locale` solo evalua coincidencia numerica, no correccion del razonamiento.
- Solo se reporta evaluacion en javanes e ingles; otros idiomas no estan garantizados.
- Licencia MIT: permite uso comercial, pero incluye clausula de exencion de garantias y renuncia de responsabilidad; conviene revisar tambien las condiciones del modelo base Qwen/Qwen3.5-2B, no detalladas aqui.
- No hay cuantizaciones publicadas, lo que limita el despliegue en entornos con poca memoria sin trabajo adicional.
- Los tags indican soporte de `endpoints_compatible`, pero no se documentan requisitos de servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `675872dd`)
